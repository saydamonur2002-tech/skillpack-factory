# F9 — API ve servis bağlantıları (PAT-16)

Standarda kural eklenmedi, plan şeması değişmedi. Bu fazda gerçek bir üçüncü taraf servise istek atılmadı,
hesap açılmadı, anahtar kullanılmadı, ücretli hizmet kullanılmadı. Bütün sınamalar makine içindeki sahte
servisle (`tests/sahte_servis.py`, yalnız 127.0.0.1) yapıldı. Hiçbir sunucu ağa açılmadı.

## Nerede çalışır

Standart v3.0.0 §6 beceri işçisine ağ, dış veri ve kimlik bilgisi vermez. Bu yüzden servis bağlantısı
becerinin içinde değil, **yürütücü katmanındadır** (`skillchain/servis.py`):

```
servis ucu ──(adaptör: izin listesi, anahtar, kota, tavan, süre)──▶ açık başlangıç girdisi ──▶ zincir (ağsız kafes)
```

Servisten gelen veri, plana dosyadan verilen veriyle aynı yoldan, açık başlangıç girdisi olarak girer
(§6: "İş için gereken değer açık girdiden … gelir"). İşçi yine F8 kafesinde, ağsız çalışır. Plan önce
doğrulanır; bozuk planda servise hiç istek gitmez. Servis verisi alınamazsa hiçbir adım çalışmaz,
koşu `service_failed` olur.

```
$PY -m skillchain.execute plans/satis-aylik-xlsx.plan.json --out runs/ornek --worker-python $PY \
    --servisler /guvenli/servisler.json --servis-girdisi csv_text=satis-sahte/aylik-satis
```

## Yeni biçimler (standart alanı değil, yalnız yürütücünün)

- Servis yapılandırması `skillchain-servis/0.1` (örnek: `servisler.ornek.json`).
- Kota ve harcama defteri `skillchain-servis-defter/0.1` (servis başına kalıcı JSON, dosya kilidi, izin 0600).
- Koşu kaydında `service` bölümü (girdiler, çağrı denemeleri, kota ve harcama durumu) ve yeni koşu durumu
  `service_failed` ile hata sınıfı `servis`.
- CLI: `--servisler`, `--servis-girdisi AD=SERVIS/UÇ`.
- Yapılandırmada servis alanı `vekil` (`"ortam"` ya da geri döngü `http://` adresi; yalnız yerel olmayan
  serviste) ve uç alanı `kabul` (`Accept` başlığı). Çağrı kaydında `vekil`, `servis_kota_siniri`,
  `servis_kalan_kota` (servisin `X-RateLimit-*` başlıklarından).

## Servis seçimi ve izin kapsamı (PAT-49)

Sınama için makine içi sahte satış servisi; gerçek servis olarak kullanıcının isteğiyle GitHub REST API
(`servisler.github.json`, aşağıda ayrı bölüm).

| Konu | Sahte servis | Adaptörün kuralı |
| --- | --- | --- |
| Uç | `GET /v1/satis.csv` (CSV metni) | Yalnız yapılandırmada adı geçen servis ve uç çağrılır. Bu sürümde yalnız `GET`. |
| İzin | Anahtar başına kapsam; uç `satis:oku` ister | Uç tek kapsam bildirir; anahtar yalnız o kapsamla verilmeli. Kapsam dışı anahtar `403` → `YETKI_REDDI`, yeniden denenmez. |
| Adres | 127.0.0.1, rastgele port | Ana makine izin listesinde olmalı. `yalniz_yerel` yalnız geri döngü IP'si. Yerel olmayan servis yalnız HTTPS ve yalnız genel IP (özel, yerel, bağlantı-yerel adres reddedilir; çözülen IP'ye sabitlenir). Yönlendirme izlenmez. Kimlik bilgisi, sorgu, çerez yok. |
| Kota | Programlanabilir 429 + `Retry-After` | Pencere başına istek sınırı yerel defterde; dolunca istek ağa çıkmaz. |
| Veri saklama | Servis saklamaz | Koşu kaydında gövde, başlık, adres sorgusu, anahtar yok; yalnız uç adı, HTTP durumu, süre, bayt ve özet. Gizli işaretli girdide özet de yazılmaz. |
| Ücret | Yok (sınamada `birim` 0.01 USD varsayıldı) | `ucretli: true` serviste kota ve harcama tavanı yoksa yapılandırma yüklenmez (kabul kapısı). |
| Hata koşulları | 401/403/404/429/5xx, yavaş, büyük, bozuk, yönlendirme | Aşağıdaki tablo. |

### Gerçek servis için gerekenler (öneri, yapılmadı)

1. Kullanıcının seçtiği servis ve onun **sandbox/test hesabı**; yalnız okuma kapsamlı, süreli bir anahtar.
2. Servisin kendi kota ve ücret tablosu → `kota`, `ucret.birim`, `ucret.tavan`, `ucret.donem` buna göre.
   Birim ücret bilinmiyorsa servis `ucretli: true` ve tavan düşük yazılır.
3. Servis tarafında da bütçe/harcama uyarısı açılmalı (yereldeki tavan yalnız bizim gönderdiğimizi sayar).
4. `izinli_hostlar` yalnız o servisin API ana makinesi; `yalniz_yerel: false`, `https://`.
5. Servisin veri saklama ve kişisel veri koşulları okunup bu tabloya eklenmeli.

## Gerçek servis: GitHub REST API

- Yalnız `GET`, yalnız `https://api.github.com`, yalnız kullanıcının kendi deposu
  `saydamonur2002-tech/skillpack-factory`. Hesap açılmadı, yazan istek yok.
- Uçlar: `satis-csv` (depodaki `chain/fixture/sales.csv`, `Accept: application/vnd.github.raw`),
  `kota-durumu` (`/rate_limit`, GitHub kotasından düşmez), `olmayan-dosya` (404 sınaması).
- Adaptör anahtar taşımaz (`kimlik: null`). Bu ortamda dış HTTPS bir yerel vekil (`HTTPS_PROXY`,
  127.0.0.1) üzerinden çıkar; vekil TLS'i kendi sertifikasıyla yeniden kurar (doğrulama ortamın CA
  dosyasına karşı) ve api.github.com isteklerine oturumun mevcut GitHub yetkisini kendisi ekler. Bu yüzden
  servis kota sınırı 15000 görünür ve özel depo okunabilir. Ortamın vekili olmadan anahtarsız erişim
  özel depoda mümkün değildir; depo açık olsaydı anahtarsız kota saatte 60'tır.
- Vekil yalnız geri döngü adresinde kabul edilir; ortam değişkeni başka adres gösterirse istek gitmez.
- Kanıt: `runs/f9-github/github.json` ve `runs/f9-github-zincir/` (yeniden üretmek için
  `tests/f9_github.py`, yaklaşık 8 istek atar).

| Sınama | Sonuç |
| --- | --- |
| Satış CSV'si | 200, içerik depodaki fikstürle aynı (sha256 2c7a63b1…) |
| Servis kotası | `X-RateLimit-Limit/Remaining` kayda geçti; `/rate_limit` ile tutarlı |
| Olmayan dosya | 404 → `ISTEK_REDDI`, yeniden deneme yok |
| Gerçek süre sınırı (1 ms) | `ZAMAN_ASIMI`, istek gitmeden kesildi |
| Yerel kota 2 çağrı | 3. çağrı `KOTA_DOLDU`, ağa çıkmadı (2 istek gitti) |
| Zincir | GitHub CSV'si → XLSX, F6 tam koşusuyla bayt bayt aynı (bc9bdcf2…) |
| Sızıntı taraması | Yetki başlığı veya token biçimi çıktılarda yok |

Gerçek 429 tetiklenmedi: GitHub'ı kasıtlı yormak gerekirdi. GitHub kota dolunca 429 ya da
`X-RateLimit-Remaining: 0` ile 403 döner; ikisi de `SERVIS_KISITLADI` sayılır, bekleme `Retry-After`
ya da `X-RateLimit-Reset`'ten hesaplanır, tavanı aşarsa beklenmez. Bu eşleme sahte serviste sınandı.

### Açık depodan anahtarsız okuma

`servisler.github-acik.json`: kullanıcının açık deposu `saydamonur2002-tech/skillpack`, sabit commit
`b79d67a5`, `https://raw.githubusercontent.com` üzerinden yalnız `GET`. Bu yolda ortamın vekili yetki
eklemez: aynı yoldan özel depodaki dosya 404 döner. Kanıt `runs/f9-github-acik/` ve
`runs/f9-github-acik-zincir/` (`tests/f9_github_acik.py`, yaklaşık 9 istek).

| Sınama | Sonuç |
| --- | --- |
| README, paket künyesi (JSON), ağırlık CSV'si | 200, üçü de depodaki dosyayla bayt bayt aynı |
| Özel depodaki dosya aynı yoldan | 404 → `ISTEK_REDDI` (anahtar gönderilmiyor) |
| Olmayan dosya | 404 → `ISTEK_REDDI`, yeniden deneme yok |
| Süre sınırı 1 ms | `ZAMAN_ASIMI`, istek gitmeden kesildi |
| Yerel kota 1 çağrı | 2. çağrı `KOTA_DOLDU`, ağa çıkmadı |
| Zincir | Servis başarılı; ağırlık CSV'si satış biçiminde olmadığı için ilk beceri `INVALID_INPUT` (girdi) ile durdu, hata servise değil beceriye yazıldı |

raw.githubusercontent.com `X-RateLimit-*` başlığı vermez; bu yolda servis kotası kayda geçmez, yalnız
yerel kota sayılır. Açık depoda satış biçiminde CSV yok; zinciri bu depodan tam koşmak için oraya
`tarih,tutar` biçiminde bir dosya eklemek gerekir.

## Gerçek servis: TCMB EVDS

`servisler.evds.json`: yalnız `GET`, yalnız `https://evds3.tcmb.gov.tr` (evds2 buraya 302 ile yönlendirir;
yönlendirme izlenmediği için doğrudan evds3 yazılır). Ücretsiz servis; yerel kota 100 çağrı/saat.

EVDS iki noktada GitHub'dan ayrılır; adaptör bunlar için genişletildi:

- **Parametre yolun içinde.** Adres `/igmevdsms-dis/series=X&startDate=GG-AA-YYYY&endDate=…&type=json`
  biçimindedir; `?series=…` 404 döner. Uç yolu artık `=` ve `&` içerebilir (RFC 3986'da yol bölümünde geçerli
  alt ayraçlar). `?`, `#`, `%`, boşluk ve `..` yine reddedilir; yol yine yalnız yapılandırmadan gelir.
- **Anahtar `key` başlığında, öneksiz.** `kimlik` nesnesi isteğe bağlı `baslik` ve `onek` alır:
  `{"kaynak": "env", "ad": "EVDS_API_KEY", "baslik": "key"}` → `key: <anahtar>`. `baslik` yoksa eski davranış
  (`Authorization: Bearer`). `baslik` verilip `onek` verilmezse önek yoktur. Bağlantı, gövde, vekil ve çerez
  başlıkları (`Host`, `Content-Length`, `Cookie`, `Proxy-Authorization` …) kimlik başlığı olamaz.

Ortam değişkeni adı yalnız ASCII büyük harf, rakam ve `_` olabilir. Türkçe noktalı `İ` içeren
`EVDS_APİ_KEY`, `EVDS_API_KEY` ile aynı ad değildir; yapılandırma bunu reddeder, çağrıda `KIMLIK_YOK` döner ve
istek ağa çıkmaz.

Bu bulut ortamında anahtar ağ sırrı olarak kayıtlıdır: yerel vekil evds3 isteklerine `key` başlığını kendisi
ekler. `tests/f9_evds.py` `EVDS_API_KEY` yoksa `kimlik: null` ile çalışır (`kimlik_yolu: "ortam-vekili"`);
anahtar bu süreçte hiç bulunmaz. Kanıt: `runs/f9-evds/evds.json` (yaklaşık 7 istek).

| Sınama | Sonuç |
| --- | --- |
| `TP.DK.USD.A.YTL`, 01–10.12.2026 | 200; 10 kayıt, 50.7195 → 50.9776, hafta sonu 2 gün `null` |
| USD + EUR çoklu seri | 200; 10.12.2026 USD 50.9776, EUR 55.3863 |
| Aylık ortalama (`frequency=5&aggregationTypes=avg`) | 200; 2026-9 48.5187, 2026-10 49.3112, 2026-11 50.2238 |
| CSV (`type=csv`) | 200; `Accept: text/csv` 406 döndürür, uçta `text/plain` kullanılır |
| Olmayan seri kodu | 400 → `ISTEK_REDDI`, yeniden deneme yok |
| Süre sınırı 1 ms | `ZAMAN_ASIMI`, istek gitmeden kesildi |
| Yerel kota 1 çağrı | 2. çağrı `KOTA_DOLDU`, ağa çıkmadı |
| Sızıntı taraması | Anahtar ve yetki başlığı çıktıda yok |

### Kimlik başlığının gerçek EVDS'te sınanması

Ortamın vekili evds3 isteklerindeki `key` başlığının üzerine kayıtlı anahtarı yazar (yanlış anahtar da 200
alır). Bu yüzden vekil üzerinden runner'ın başlığı sınanamaz. `tests/f9_evds_baslik.py` adaptörü **vekilsiz**
(IP sabitli doğrudan HTTPS) çağırır ve EVDS'in kendi yanıtlarını karşılaştırır. Kanıt: `runs/f9-evds-baslik/`.

| Runner'ın gönderdiği | EVDS yanıtı | Adaptör kodu |
| --- | --- | --- |
| `key: <yanlış anahtar>` (öneksiz) | 401 "Invalid API Key": anahtar `key` başlığında tanındı | `YETKI_REDDI` |
| Anahtarsız | 403 "Required request header 'key' is not present" | `YETKI_REDDI` |
| `Authorization: Bearer <anahtar>` (eski varsayılan) | Gövdesiz 200 (seri yanlış olsa da) | `YANIT_BOZUK` (json); anahtar EVDS'e ulaşmaz |
| `key: <gerçek anahtar>` (öneksiz, vekilsiz) | 200; 10 kayıt, 10.12.2026 USD 50.9776 (959 bayt) | `TAMAM` |

Son satır, başarılı okumayı vekilin değil runner'ın kendi gönderdiği `key` başlığının sağladığını gösterir.
`EVDS_API_KEY` süreçte yoksa betik bu satırı `atlandi` yazar; anahtar uydurulmaz.

Bulunan ve düzeltilen hata: EVDS kimlik hatalarında `X-RateLimit-Limit/Remaining/Reset: 0` gönderir. GitHub için
yazılmış "403 + Remaining 0 = kota" kuralı bunu `SERVIS_KISITLADI` sayıp yeniden deniyordu. Artık sınır
açıkça `0` ise 403 yetki reddidir (yeniden denenmez); sınırın pozitif olduğu ya da hiç verilmediği durum
eskisi gibi kotadır.

Dikkat: EVDS, `Authorization` başlığı taşıyan isteğe gövdesiz 200 döner. `tur: metin` olan bir uçta yanlış
başlık yapılandırması hatasız boş veri üretir; EVDS ucunda kimlik her zaman `"baslik": "key"` olmalıdır.

## Sır yönetimi (PAT-50)

- Anahtar ya ortam değişkeninden (`{"kaynak": "env", "ad": "SATIS_API_ANAHTARI"}`) ya da dosyadan
  (`{"kaynak": "dosya", "yol": "/guvenli/x.anahtar"}`) okunur. Yapılandırmada anahtarın kendisi yoktur.
- Dosya: sahibi çalışan kullanıcı, izin 0600, sembolik bağlantı değil, depo dışında; değilse istek gitmez
  (`KIMLIK_IZNI`, `KIMLIK_DEPODA`). CR/LF veya boşluk içeren anahtar reddedilir (başlık enjeksiyonu yok).
- Anahtar yalnız istek anında okunur, yalnız kimlik başlığına konur (varsayılan `Authorization: Bearer`, ya da `baslik`/`onek`). `repr` çıktısı `Sir(***)`;
  hata metinleri sabittir. Koşu kaydı diske yazılmadan önce anahtara ve özetine karşı taranır.
- Anahtar işçiye hiç geçmez (işçi ayrı ad alanında, ortam devralmaz).
- Kanıt: `runs/f9-sinirlar/ozet.json` → `sizinti` bütün dosyalarda boş; testler anahtarın kayıt, özet,
  hata metni ve çıktı dosyalarında görünmediğini denetler (servis anahtarı gövdede geri yansıtsa bile).

### Rotasyon yönergesi

1. Servisin panelinden **yeni** anahtarı aynı (yalnız okuma) kapsamla oluştur; eskisini henüz silme.
2. Yeni anahtarı depo dışında yeni dosyaya yaz: `install -m 600 /dev/null /guvenli/x.anahtar.yeni`, sonra içeriği
   yapıştır (kabuk geçmişine düşmeyen yolla).
3. Dosyayı yerine taşı: `mv /guvenli/x.anahtar.yeni /guvenli/x.anahtar` (aynı dosya sisteminde atomik).
   Adaptör anahtarı her istekte yeniden okur; süreç yeniden başlatılmaz.
4. Bir deneme koşusu yap; `run-log.json` → `service.cagrilar[].kod` `TAMAM` olmalı.
5. Eski anahtarı servis panelinden iptal et. Ortam değişkeni kullanılıyorsa değişkeni değiştirip süreci yeniden başlat.
6. Anahtar sızdığından şüphelenilirse 1–5'i hemen uygula ve servis tarafındaki kullanım kaydını incele.

## Adaptör ve kota davranışı (PAT-51)

| Durum | Davranış | Kod |
| --- | --- | --- |
| Başarı (200) | Gövde boyut sınırı içinde okunur, türüne göre (metin/json/bayt) çözülür | `TAMAM` |
| Zaman aşımı | Bağlantı + okuma için toplam süre; aşılırsa soket kapatılır, yeniden denenir | `ZAMAN_ASIMI` |
| 429 | `Retry-After` (saniye veya HTTP tarihi) okunur; tavanı aşmıyorsa beklenir, aşıyorsa beklemeden durulur | `SERVIS_KISITLADI` |
| 5xx | Doğrusal bekleme (`bekleme_ms × deneme`), 503'te `Retry-After`; en çok 3 deneme | `SERVIS_HATASI` |
| 401/403 | Yeniden denenmez | `YETKI_REDDI` |
| Diğer 4xx | Yeniden denenmez | `ISTEK_REDDI` |
| 3xx | İzlenmez | `YONLENDIRME_REDDI` |
| Yerel kota dolu | İstek gönderilmez | `KOTA_DOLDU` |
| Harcama tavanı aşılacak | İstek gönderilmez | `HARCAMA_TAVANI` |
| Yanıt sınırı aşıldı | Okuma kesilir (Content-Length'e bakılmaksızın) | `YANIT_BUYUK` |
| İptal (Ctrl-C/SIGTERM) | Beklemede ve istek sırasında; soket kapatılır | `IPTAL` |

Sayım: her **gönderilmeye çalışılan** istek (yeniden denemeler dahil) bir kota hakkı ve bir birim ücret sayar;
adres veya anahtar denetiminde duran istek saymaz. Bu bilerek tutucudur: servisin 429'u faturalamadığı
durumda yerel harcama gerçekten biraz yüksek görünür. Defter dosya kilidiyle güncellenir; eşzamanlı 12
çağrıda kota 5 iken tam 5 istek gitti (test). Dönemler: `kosu`, `gun`, `ay` (UTC).

Kanıt: `runs/f9-sinirlar/sinirlar.json` her satır için sonuç, deneme kodları, servise giden istek sayısı,
süre, kota ve harcama durumunu tutar. `runs/f9-servis-zincir/`: 429 + Retry-After sonrası servisten gelen CSV
ile tam zincir; XLSX F6 tam koşusuyla bayt bayt aynı (`bc9bdcf2…`). `runs/f9-servis-hatasi/`: 403'te hiçbir
adım çalışmadı, 0 işçi.

```
SKILLCHAIN_WORKER_PYTHON=$PY $PY tests/test_f9.py      # 33 test
SKILLCHAIN_WORKER_PYTHON=$PY $PY tests/f9_kanit.py runs # runs/f9-* kanıtlarını yeniden üretir
```

## Bilinen sınırlar

- Yalnız okuma (`GET`) uçları. Yazan uç (POST) bu sürümde tanımlanamaz.
- HTTPS yolu birim testle değil gerçek GitHub çağrısıyla sınandı. Vekilsiz yolda IP sabitlenir; vekilli
  yolda adı vekil çözer (vekil yalnız geri döngüde olabilir).
- Gerçek serviste 429 tetiklenmedi (yukarıda).
- F8 sunucusu (`sunucu.py`) bu fazda servis girdisini kullanmıyor; yalnız CLI yürütücüsü kullanıyor.
- Yerel tavan yalnız bu makineden gönderilen istekleri sayar; servisin kendi bütçe sınırının yerine geçmez.
