---
name: kok-ilke-skillpack
description: Kök becerisi boş olan ve yalnızca hafızaya bağlı skillpack. Parçalar (X şeması programları ve ilke 0/1 öğrenme sistemi) değişmeden hafızada ve arşivde durur, yan yana ve ayrı girişle çalışır; bağlayıcı paket.json. Ayrık durum makinesi tarzı: durum hafızadır, aynı girdi ve aynı durum her zaman aynı çıktıyı verir. Model ve sinir ağı yok; işlemcide çalışan C programları, belirlenimli. Kök-ilke paketi, birleşik skillpack, ortak hafıza, 0/1 dönüt sorulduğunda kullan.
---

# Kök-ilke skillpack

**Kök beceri boştur:** tanımında hiçbir parça yoktur, yalnızca `hafiza/`'ya bağlıdır. Parçalar sabittir ve
hafızada durur: **X şeması** (`kok/`: sual → kayıt → kural → benzerlik → bilmiyorum; algoritmalarının yeri
`hafiza/algoritma_arsivi/kok_algoritmalari.txt`) ve **ilke** (0/1 kayıtlardan en basit parçanın yönüne giden
öğrenme). İkisi de değiştirilmeden alındı. Yan yana çalışırlar, ayrı girişleri vardır: cümle X şemasına,
bit dizisi ilkeye gider. Aralarında mesaj yoktur.

Ayrık durum makinesi tarzıdır. Sistemin durumu `hafiza/` klasörünün içeriğidir. Her adımda girdi ile
durum birlikte tek bir çıktıyı belirler (kökte `K`/`Z`/`B`, ilkede `0`/`1`). Durum yalnızca bir satır
eklenerek değişir: kökte usta ekler, ilkede yalnızca ret (0) dönütü ekler; onaylanan doğruyu kural zaten üretir.

## Bağlayıcı: `paket.json`

Kökün boş olduğu ve hafızaya bağlandığı, hangi parça var, hangi program ve hangi hafıza kimin, hafızaya kim yazar, hangi giriş
kime gider: `paket.json`'da yazar. Çalışan sistemde JSON okuyucu yoktur; `calistir.sh` aynı yolları
kullanır.

## Parçalar

| Klasör / dosya | İş |
|---|---|
| `kok/` | X şeması parçası (eski kök beceri), mühürlü haliyle (`SKILL.md`, `src/`, `ONAY.md`, `ONAY.sha256`, `muhur.sh`, `test/`, `calistir.sh`). |
| `kok/src/sor_leibniz.c` + `hafiza/leibniz/` | **Leibniz okuyucu** (2026-12-19, onay bekliyor). Her dilde suali okur: her kavram bir asal sayı, sualin sayısı L = bulunan kavramların çarpımı; iş, etiketi L'yi bölerse tutar (eşleştiricinin kuralı). Cevabı mühürlü `kok_beceri.h` değişmeden üretir ve doğrular. Sözlük `hafiza/leibniz/sozluk.txt` (50 dil, yalnızca usta yazar), ilke `hafiza/leibniz/ilke_aritmetik.txt` (yalnızca `leibniz-donut` yazar: 0 yanlış +10, 1 doğru +11, doğru > yanlış ise ilkeden silinir). Sözlük onay bekledikçe ve sualde bilinmeyen sözcük varken cevap `Z` çıkar. Katmanlar (19 Ara, Claude'un yorumu): her dil ayrı küme; yapı = dil oyunu (`ornek.txt`: tümce kalıbı, iş, parça ve sayı rolleri onaylı örnekten); içerik = anlam (kümenin sözcükleri, `alan.txt`) + işlev (oyun); özne-nesne = istenen nesne (`iliski.txt`) ve komutun yansıması (`yansima=`); öznel = `oznel.txt` (iş zincirine girmez, sabit genel öneri; tanı, ilaç, doz yok). noktalama = `noktalama.txt` (ünlem, fazla soru işareti, üç nokta, ?! sayılır; sabit olgusal öneri; cevabı değiştirmez, duygu yükleyen işaretler ve sondaki tek işaret kalıp eşleşmesinde sayılmaz). Eski ek listesi `hafiza/leibniz/yedek/`. |
| `kok/src/sor_leibniz.py` | **Derlemesiz Leibniz okuyucu** (2026-12-22). `sor_leibniz.c`'nin satır satır Python karşılığı (yalnız standart kitaplık); `calistir.sh leibniz*` girişleri artık bunu çalıştırır, `derle` Leibniz okuyucuyu derlemez. Kurallar, hafıza dosyaları, komut satırı ve çıktı aynı. Kök çekirdeğinin (`kok_beceri.h`) üret → doğrula → kapı kuralı ve `sual.h`'deki `duzle` bu dosyaya aktarıldı; mühürlü `.h` dosyaları değişmedi ama Leibniz okuyucu artık onları derleyip içine almıyor. `sor_leibniz.c` yalnız karşılaştırma için duruyor: `sh calistir.sh leibniz-kiyas` onu derler, iki okuyucuyu aynı girdilerle koşar, çıktıları bayt bayt karşılaştırır. Ek giriş `kumeler`: tek yorumlayıcı, küme dosyası başına ayrı süreç (`dil-skillpack/bag/leibniz-kimlik.sh` kullanır). |
| `ilke/` | İlke beceri (`SKILL.md`, `bayt.c`, `veri/`). |
| `baglanti/ilke_sor.c` | Yapıştırıcı: ilke'ye tek soru girişi. `bayt.c`'yi olduğu gibi içeri alır, değiştirmez. Tek seçimi: görevdeki girdiler 2^bit girdinin hepsidir. |
| `baglanti/ilke_test.sh` | Yapıştırıcı: kalıcı test. Görevin tablosundaki her girdiyi `ilke` ile sorar, cevabı tabloyla karşılaştırıp `donut` kuralını kendisi uygular (aynıysa 1, değilse 0). Yalnızca retler `hafiza/ilke/<görev>.txt` sonuna eklenir ve kalır. Ustaya her ret için bir `usta:` satırı, sonda özet basar. Yeni kural yok. |
| `hafiza/kok/` | Kökün hafızası, kökün kendi biçimiyle (`kayit`, `engel`, `soz`, `anahtar`). Yalnızca usta yazar. |
| `hafiza/ilke/` | İlke'nin kayıtları, ilke'nin kendi biçimiyle (`010110 1`). Ret dönütü (`donut` ve `ilke-test`) buraya yazar. |
| `hafiza/algoritma_arsivi/` | Algoritma arşivi: ilke'nin tam öğrenilmiş 3 bitlik kuralları (`xor3`, `cogunluk3`, `buyuk1`, `secici3`; ilke biçimi, 8 kayıt, taşımaya aday olarak verilebilir) ve kökün doğrulanmış algoritmalarının `kok/src` içindeki yerleri (`kok_algoritmalari.txt`). |
| `hafiza/test_sonuclari_arsivi/` | Test sonuçları arşivi: koşuların ham çıktıları, olduğu gibi (`ilke_genis/`, `paket_dogrulama/`). |
| `sanal-transistor/` | Sanal transistör paketi (0.3), kendi `paket.json`'u ve `calistir.sh`'i ile: `baglanti/` (tek kalıbın tel tablosu + kopya sayısı, tablo hücreleri, `bag.c`) ve `transistor/` (0/1 hücreler, 2 telli ya da tablolu, tur tur oturma, `sanal.c`). Hafızası yok, öteki parçalara mesaj göndermez. |
| `calistir.sh` | Çalıştırıcı. |
| `paket.json` | Bağlayıcı. |

## Kullanım

```bash
CIKTI=/tmp/kok-ilke sh calistir.sh derle
echo "84'ü 12'ye böl" | sh calistir.sh tr                  # kök, Türkçe, hafiza/kok/hafiza.txt ile
echo "is 97 prime" | sh calistir.sh en                     # kök, İngilizce (mühürlü)
echo "84を12で割る" | sh calistir.sh leibniz               # Leibniz okuyucu, her dil
echo "divide 84 by 12" | sh calistir.sh leibniz-donut 0    # 0/1 dönüt: 0 yanlış koordinatı ilkeye yazar
sh calistir.sh leibniz-sozluk                              # sözlük özeti
sh calistir.sh leibniz-test hafiza/test_sonuclari_arsivi/leibniz/sohbet_440/sohbet_440.tsv   # oturum hafızasıyla test, dönütü beklenenle verir
sh calistir.sh ilke mux6 110001 1                          # ilke: hafiza/ilke/mux6.txt ile tek soru
sh calistir.sh donut mux6 110001 0 0                       # 0/1 dönüt: 1 onay (kayıt yok), 0 ret (kayda geçer)
sh calistir.sh ilke-test mux6_deneme ilke/veri/mux6.txt  # kalıcı test: dönütü kendisi verir, ret kayıtları kalır
sh calistir.sh ilke-olc ilke/veri/mux6.txt 50 20 1         # ilke'nin kendi ölçüm programı
sh calistir.sh kok-test                                    # kök'ün kendi bütün testleri
sh calistir.sh muhur                                       # kök'ün mühür denetimi
sh calistir.sh transistor calis <devre.bin> <girdi.bin> [beklenen.bin] [-c 4]   # sanal-transistor'un kendi calistir.sh'ine gider
sh calistir.sh transistor-olc                              # mux6 (64 satır) ve 10.000.137 sanal transistör, 4 çekirdek
sh calistir.sh hepsi                                       # paket.json tek_giris: bütün komutlar aynı anda, çıktılar CIKTI/hepsi/
```

`CIKTI` derlenen programların klasörüdür; her komutta aynı verilmelidir. Dönüt yalnızca 0 ve 1'dir.

## Tutulan sonuç

2026-12-12, paket `/tmp` kopyasından kendi çalıştırıcısıyla.

- ilke (20 koşu, denge açık): corral %100 / %95,5 / %74,1; parity5 %100 / %100 / %99,0;
  mux6 %100 / %75,0 / %57,5. Tekrarlı A %75,3 → %100, B %74,7 → %97,5. Taşıma %82,5,
  seçici 20 koşunun 20'sinde. İlke `SKILL.md` tablosuyla aynı.
- kök: hakemle 0 fark; 6 milyon işte 0 antinomi; boş hafıza 7.652 / 0 / 748 / 2.400 / 18.400;
  düzeltilmiş hafıza 10.052 / 0 / 748 / 0 / 18.400; çelişen kayıt 2 × `B antinomi`; özet
  `294fc778691269ca`; İngilizce 23.100 soru, 0 yanlış, özet `346088d8929d6530`. Mühür sağlam.
- `ilke-test mux6_deneme ilke/veri/mux6.txt` art arda 3 kez (0.4, yalnızca ret kaydı): tur 1 62/64 doğru, 2 ret,
  kayıt 41 → 43; tur 2 64/64, 43 → 43; tur 3 64/64, 43 → 43. Ham çıktı `hafiza/test_sonuclari_arsivi/paket_dogrulama/ilke_test_3tur_0.4.txt`
  (0.3'ün her cevabı yazan turları `ilke_test_3tur.txt`'de kalır).

## Sınırlar

- İki beceri yan yana durur; biri diğerinin cevabını kullanmaz. `gonderir` boştur.
- `kok/hafiza/` ile `hafiza/kok/` iki ayrı kopyadır: kökün kendi testi `kok/hafiza/`'yı, paketin `tr`
  girişi `hafiza/kok/`'u okur. Usta birine eklerse öteki değişmez.
- `paket.json` çalışma anında okunmaz; yolları değişirse `calistir.sh` elle uyarlanmalıdır.
- İlke 8 bitle sınırlıdır (`ilke/genis/` bu pakette yok).
- Proje klasöründe derlenen program çalışmayabilir; `CIKTI` klasörü dışarıda olmalıdır. `kok-test`
  kökün kendi `cikti/` klasörüne yazar, bu yüzden paketin bir kopyasından çalıştırılır.
- `ilke-test` yalnızca retleri kayda geçirir. Kökün hafızasına yazmaz; orada yalnızca usta yazar.
- Usta onayı: kökün İngilizce okuyucusu ve çekirdeği mühürlü. Paketin kendisi `onay bekliyor`.
