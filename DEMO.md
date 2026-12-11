# Beceri Fabrikası demo (F11, ilk uçtan uca prototip)

Bu demo, katalogdaki küçük ve belirlenimli becerileri (skillpack) bir plan dosyasıyla zincirler ve
gerçek bir iş çıktısı üretir: satış ya da fatura dökümünden aylık toplam tablosu ve Excel dosyası.
Model, eğitim ya da ağ yoktur; aynı girdi her seferinde bayt bayt aynı dosyayı verir. Her beceri
ağsız, yetkisiz bir kafeste çalışır.

Bu yönerge yeni bir makinede baştan izlenerek denendi (11 Aralık 2026, kanıt `chain/runs/f11-temiz-kurulum/`).

## Senaryolar

| Ad | İş | Ağ / anahtar | Beklenen sonuç |
| --- | --- | --- | --- |
| `aylik-satis` | Satış CSV'si (tarih, tutar) → aylık TRY toplamı → XLSX | yok | 4 ay, toplam 1 004 100,30; XLSX özeti `bc9bdcf2…` |
| `erp-disa-aktarim` | Noktalı virgüllü, 7 sütunlu fatura dökümü (iadeler dahil) → tarih ve tutar seçimi → aylık toplam → XLSX | yok | 3 ay: 11 295,42 / 16 885,54 / 10 633,96; XLSX özeti `9fbba4fc…` |
| `virgullu-ondalik` | Aynı döküm, bir tutar `7.800,00` biçiminde | yok | Zincir okuma adımında `INVALID_INPUT` ile durur; toplama ve yazma çalışmaz, Excel yazılmaz |
| `github-satis` (isteğe bağlı) | Satış CSV'sini GitHub REST API'den çekip `aylik-satis` zinciri | ağ + `GITHUB_TOKEN` | `aylik-satis` ile aynı XLSX |

Veriler sentetiktir (`chain/fixture/`, `chain/demo/veri/`). Senaryo tanımları ve kesin kabul
ölçütleri `chain/demo/senaryolar.json` içinde.

## Ne gerekir

- Linux x86_64 ve kök kullanıcı. Kafes Linux ad alanları, seccomp ve cgroup (`pids`, `memory`) kullanır;
  **cgroup v1 ve v2** ikisi de çalışır (v2: Ubuntu 22.04 ve sonrası, güncel dağıtımların çoğu). macOS,
  Windows ve rootless konteyner bu sürümde desteklenmez (macOS ve Windows sonraki iş).
- `git`, `unshare` (util-linux), Python 3.12 (`python3.12`) ve [uv](https://docs.astral.sh/uv/).
- Kurulum sırasında PyPI'ye erişim (8 sabit sürümlü paket, özetleriyle). Demo koşusu ağ istemez.
- Deponun okuma izni (depo özeldir).

## Kurulum

Bütün komutlar kök kullanıcıyla. Yollar örnektir; Python ortamı `/home` altında olmalıdır (aşağıda neden).

**1. Depoyu alın**

```
cd /home
git clone https://github.com/saydamonur2002-tech/skillpack-factory
cd skillpack-factory
cd chain
```

**2. İşçi Python ortamını kurun**

```
uv venv --python python3.12 /home/py312
uv pip install --python /home/py312/bin/python --require-hashes --no-deps -r requirements-runtime.txt
export PY=/home/py312/bin/python
```

`--require-hashes` her paketin özetini `requirements-runtime.txt` ile karşılaştırır; farklı bir dosya
inerse kurulum durur. Ortam `/tmp` altında olursa kafes onu göremez, `/opt` altında olursa bir test düşer.

Makinede `python3.12` yoksa uv'nin kendi Python'unu `/home` altına kurun (kafesteki `nobody` okuyabilsin
diye; uv'nin varsayılan yeri `/root` altıdır ve oradan çalışmaz):

```
UV_PYTHON_INSTALL_DIR=/home/uv-python uv python install 3.12
UV_PYTHON_INSTALL_DIR=/home/uv-python uv venv --python 3.12 --managed-python /home/py312
```

**3. Ortamı denetleyin**

```
$PY demo/demo.py doktor
```

Her satır `[TAMAM]` olmalı ve son satır `Ortam hazır.` demeli. Son denetim kafeste gerçek bir beceri
çağrısı yapar. `[SORUN]` satırının altında ne yapılacağı yazar (Hata giderme bölümüne de bakın).

## İlk senaryo

```
$PY demo/demo.py calistir aylik-satis
```

Beklenen çıktı (süreler değişir):

```
ESLESTI   aylik-satis: durum completed, 3 işçi, 950 ms
          rapor: /home/skillpack-factory/chain/demo-cikti/<zaman>/aylik-satis/rapor.html

1/1 senaryo beklenenle eşleşti, 0 atlandı. Çıktılar: …
```

`ESLESTI`, koşunun kesin kabul ölçütünü geçtiği anlamına gelir: durum, aylık toplamlar, Excel
dosyasının içeriği ve bayt özeti, çalışan işçi sayısı. Koşu dizininde şunlar olur:

- `aylik-satis.xlsx`: Excel dosyası (tek sayfa "Aylık satış").
- `aylik_toplamlar.json`: aynı toplamlar, makinece okunur.
- `rapor.html`: rapor ekranı (adımlar, toplamlar, beklenenden sapma, desteklenen sınırlar). Tarayıcıda açın.
- `rapor.txt`, `run-log.json`, `sonuc.json`: düz metin rapor, koşu kaydı, kabul sonucu.

## Bütün senaryolar

```
$PY demo/demo.py liste               # senaryolar ve sınırlar
$PY demo/demo.py calistir --hepsi    # ağsız üç senaryo; github-satis atlanır
```

Beklenen: `3/3 senaryo beklenenle eşleşti, 1 atlandı.` `virgullu-ondalik` bir hata gösterimidir; zincirin
yanlış biçimli tutarı tahmin etmeden reddettiği beklenen sonuçtur, bu yüzden `ESLESTI` yazar.

## Kendi dosyanızla

```
$PY -m skillchain.execute plans/erp-aylik-xlsx.plan.json \
    --input csv_text=@/yol/faturalar.csv --out /home/ciktilar/ocak --worker-python $PY
$PY -m skillchain.report /home/ciktilar/ocak/run-log.json
```

Dosya koşulları: UTF-8; `aylik-satis` planı için virgül, `erp-aylik-xlsx` planı için noktalı virgül
ayraç; başlıkta `tarih` (YYYY-MM-DD) ve `tutar` (nokta ondalıklı, ör. `1250.75`) sütunları; bütün
satırlar TRY; dosya 64 KB'tan küçük (daha büyüğü ilk adımda `INPUT_TOO_LARGE` ile durur).

## İsteğe bağlı: GitHub'dan veri

Yalnız okuma izni olan bir GitHub anahtarı (fine-grained token, bu depoda `Contents: Read`) gerekir.
Anahtar yalnız yürütücüde kullanılır; beceriler yine ağsız çalışır, kayda anahtar yazılmaz.

```
export GITHUB_TOKEN=…            # anahtarı depoya ya da dosyaya yazmayın
$PY demo/demo.py calistir github-satis --ag
```

Kota defteri `/var/lib/skillchain/github-demo-defteri.json` (saatte en çok 60 istek). Bu senaryo
11 Aralık'ta bu bulut makinesinde ortamın GitHub yetkisiyle gerçek API'ye karşı koştu: HTTP 200, 3 işçi,
`aylik-satis` ile aynı XLSX; kayıtlarda anahtar yok (`chain/runs/f11-github/`). Kişisel bir fine-grained
anahtarla ayrıca denenmedi.

## Hata giderme

| Belirti | Neden | Ne yapmalı |
| --- | --- | --- |
| `doktor`: `kok_kullanici` SORUN | Kafes ad alanı ve cgroup kurar | `sudo -i` ile kök olun |
| `calistir`: "Kök kullanıcı gerekli" | Kök olmayan kullanıcıyla çalıştırıldı; hiçbir senaryo koşmaz | `sudo -i` ile kök olun. Kurulum (klon, `uv venv`, `uv pip install`) kök olmadan da çalışır |
| `doktor`: `cgroup` SORUN | `pids` ya da `memory` denetleyicisi yok (v1'de bağlı değil, v2'de etkin değil) | v2'de `cat /sys/fs/cgroup/cgroup.controllers` ikisini de göstermeli; konteyner içindeyseniz konteynerin cgroup'u yazılabilir olmalı |
| `doktor`: `ortam_izinleri` SORUN, `geçilemeyen dizin: /root` | uv, `/root` altındaki kendi Python'unu seçti | Adım 2'deki `UV_PYTHON_INSTALL_DIR=/home/uv-python` yolunu izleyin ya da `uv venv --python /usr/bin/python3.12 /home/py312` |
| `doktor`: `bagimliliklar` SORUN | Eksik ya da farklı paket sürümü | Adım 2'deki `uv pip install` komutunu yeniden çalıştırın |
| `doktor`: `ortam_yeri` ya da `ortam_izinleri` SORUN | Ortam `/tmp`/`/opt` altında ya da `nobody` okuyamıyor | Ortamı `/home/py312`'ye kurun |
| `doktor`: `kafesli_cagri` SORUN, yanıtta `RUNNER_UNAVAILABLE` | Kafes ölçümü geçmedi (yetkisiz konteyner, seccomp yok) | Ayrıntı: `chain/sunucu/README.md`, `chain/sunucu/TEHDIT_MODELI.md` |
| `İşçi Python bulunamadı` | `PY` boş ya da yanlış | `export PY=/home/py312/bin/python` |
| `… zaten var; başka bir --cikti verin.` | Çıktı dizini dolu | Yeni bir `--cikti` verin; eski dizin silinmez |
| `status: stopped`, kod `INVALID_INPUT` | Tarih ya da tutar biçimi yanlış, sütun adı eksik | `rapor.txt` durduğu adımı yazar; dosyayı yukarıdaki koşullara getirin |
| `status: stopped`, ilk adımda `INPUT_TOO_LARGE` | Dosya bir beceri çağrısına sığmıyor (yaklaşık 64 KB üstü); işçi hiç başlamaz | Dosyayı aylara bölün |
| `cli_rejected`, `INPUT_NOT_UTF8` | Dosya UTF-8 değil | Dosyayı UTF-8 olarak kaydedin |
| `PACKAGE_NOT_FOUND` | Plan, katalogda olmayan bir arşiv özeti istiyor | Planı değiştirmeyin; `git status` ile katalogu denetleyin |
| `github-satis` ATLANDI | `--ag` verilmedi ya da `GITHUB_TOKEN` tanımlı değil | İkisini de verin |

## Desteklenen sınırlar

`$PY demo/demo.py liste` aynı listeyi yazar; her `rapor.html` de gösterir.

- Yalnız Linux x86_64; kök kullanıcı, cgroup v1 ya da v2 (`pids` ve `memory`) ve `unshare` gerekir.
- İşçi Python 3.12 ve `requirements-runtime.txt`'teki sabit sürümler. Künye 3.12.14 ister; runner yalnız ana.alt sürümü denetler.
- Katalogda 4 iş becerisi var: `csv-select-columns`, `sales-csv-read`, `sales-monthly-total`, `sales-xlsx-write` (0.1.1). Künyelerde `usta_onayi` standarda göre `pending`; Sydm 11 Aralık'ta sohbette onayladı, §9.2 dış usta kaydı ayrıca tutulmalı.
- Tarih yalnız YYYY-MM-DD; tutar nokta ondalıklı (en çok 24 tam, 8 kesir basamak). `7.800,00` reddedilir.
- Para birimi planda sabit TRY; dosyadaki para birimi sütunu okunmaz, karışık para birimini ayırmaz.
- Bir beceri çağrısı en çok 65 536 bayt JSON alır; daha büyük dosyalar bölünmelidir.
- Excel hücreleri metin yazılır (`"2000.60"`); Excel'de TOPLA için sayıya çevirmek gerekir.
- Kurulum kök olmayan kullanıcıyla da tamamlanır, ama senaryolar yalnız kökle koşar (`chain/runs/f11-rootsuz/`).
- cgroup v2 GitHub'ın temiz Ubuntu 26.04 makinesinde uv'nin Python 3.12.13'üyle denendi (`chain/runs/f0-github-linux/`).
- macOS ve Windows sonraya ertelendi; kafes denemesi ayrı dalda (`platform-macos-windows`), bitmedi.
- Google Sheets'e aktarım demoda yok (11 Aralık'ta sohbetteki Google bağlayıcısıyla ayrıca yapıldı).

## Sürüm ve bağımlılıklar

```
$PY demo/demo.py surum
```

Commit, işçi Python sürümü, 8 bağımlılık, katalogdaki her arşivin SHA-256 özeti ve senaryo planlarının
özetleri JSON olarak yazılır. Temiz kurulumda alınan liste `chain/runs/f11-temiz-kurulum/surum.json`.

## Testler

```
SKILLCHAIN_WORKER_PYTHON=$PY $PY tests/test_f11.py -v              # demo testleri
$PY kalite/regresyon.py --python $PY --cikti runs/<ad>              # bütün takımlar + lisans/güvenlik kapısı
```
