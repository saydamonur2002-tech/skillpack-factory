# factorial-design 0.1.0 sözleşmesi

Görev: her satırı bir (faktör, seviye) çifti olan uzun biçimli ortak tablodan, bütün seviye birleşimlerini standart (Yates) sırada sıralayan tam faktöriyel deney planını yeni bir ortak tablo olarak üretir. Kaynak: tam faktöriyel tasarım ve standart sıra tanımı; kamu malı eşdeğer olarak ABD hükümeti eseri NIST/SEMATECH e-Handbook of Statistical Methods, süreç iyileştirme bölümündeki tam faktöriyel tasarımlar ve 2^k tasarımlar için standart sıra tablosu (atıf bellekten, bölüm numarası doğrulanmadı). Yalnız tanım kullanılır; kitap tablosu, yazılım belgesi ya da kod kopyalanmaz.

Katalogdan sapma: katalog satırı (100-04) iki bağımsız iş sayar: planı üretmek ve ana etkileri hesaplamak. Standart §3 bir becerinin tek cümlelik tek görev yapmasını ister ve kip alanıyla bağımsız işler arasında seçim yapmayı yasaklar. Ayrıca deney sonuçları plan üretildiği anda yoktur; plan ve analiz zincirde farklı zamanlarda çalışır. Bu yüzden bu beceri YALNIZ planı üretir; ana etki hesabı kapsam dışıdır. Sonuçlar geldiğinde mevcut `table-column-stats`, sonuç sütunu faktör sütununa göre gruplanarak seviye ortalamalarını verebilir; ana etki o ortalamalardan ayrı adımla bulunur.

Girdi: `{"table": ortak tablo, "factor_column": ad, "level_column": ad, "run_column": ad}`; dört alanın hepsi zorunludur; başka alan yok (`mode`, `action`, `randomize`, `seed` gibi alan yoktur). Alan değerleri JSON metnidir. Başarı yanıtı `{"ok":true,"result":{"table":{"columns":[...],"rows":[...]}}}`, çıkış 0.

- Zincir yeri: 100-04'te `csv-table-read` → bu beceri → `table-xlsx-write`. Tek adım: ana etki ve etkileşim hesabı, kesirli faktöriyel, tekrar (replikasyon), bloklama, merkez noktası, rastgele sıralama, seviyeleri −1/+1 gibi kodlara çevirme ve sonuç toplama kapsam dışıdır.
- Kapsam notu (Ar-Ge): hiçbir çıktı istatistik danışmanlığı, onaylı deney protokolü, teşvik başvurusu, resmî rapor ya da patent görüşü değildir. Planın deney amacına, güvenliğe ve kaynaklara uygunluğu kullanıcının sorumluluğundadır.

## Tablo ve hücreler

- Ortak tablo `{"columns": [...], "rows": [[...], ...]}`, yalnız bu iki alan; `columns` en az bir öğeli; sütun adları boş olmayan ve birebir dizgi eşitliğiyle birbirinden farklı JSON metinleri (yinelenen başlık geçersiz); her satır başlık genişliğinde; her hücre JSON metnidir (sayı, `null`, mantıksal değer, dizi ya da nesne olan hücre, hangi sütunda olursa olsun, geçersizdir).
- `factor_column` ve `level_column` boş olmayan metinlerdir, tabloda bulunur ve birbirinden farklıdır. Sütun adları birebir eşleşir: harf duyarlı (`Faktor` ≠ `faktor`), kırpma yok, Unicode normalleştirmesi yok; yalnız boşluktan oluşan sütun adı (`" "`) boş sayılmaz, geçerli bir addır.
- Adı geçmeyen sütunlar denetlenmez (hücreleri boş olabilir) ve çıktıya kopyalanmaz.
- Bir satır = bir (faktör, seviye) çifti. Faktör hücresi faktör adı, seviye hücresi o faktörün bir seviyesidir. İkisi de boş olmayan metindir; boş hücre (`""`) geçersizdir.
- Ad ve seviye eşitliği birebir dizgi eşitliğidir: harf duyarlı (`Sicaklik` ile `sicaklik` iki ayrı faktördür), kırpma yok (`"S1 "` ile `"S1"` ayrı seviyelerdir), Unicode normalleştirmesi yok. Yalnız boşluktan oluşan hücre (`" "`) boş sayılmaz, geçerli bir ad ya da seviyedir. Seviyeler etikettir, sayı olarak okunmaz ve ondalık metin olarak denetlenmez: `10` ile `10.0` iki ayrı seviyedir; `+1`, `-1`, `1e3` de olduğu gibi etiket sayılır.
- Uzunluk sınırı: her faktör adı ve her seviye en çok 32 Unicode kod noktasıdır (33 kod noktası geçersiz). Gerekçe: çıktı en çok 4096 satır taşıdığından, hücre uzunluğu sınırsız olsaydı geçerli bir girdi ilan edilen yanıt sınırını aşıp altyapı hatasına düşebilirdi; sınır bunu girdi kuralına bağlar.
- Yinelenen çift: aynı faktörde aynı seviye ikinci kez geçerse (birebir eşitlik) girdi geçersizdir. Sessizce tekilleştirilmez, çünkü yinelenen satır çoğunlukla yazım hatasıdır ve tekrar (replikasyon) bu becerinin işi değildir. Farklı faktörlerde aynı seviye metni geçebilir (`F1`'de `S1` ve `F2`'de `S1` geçerlidir).
- Tek seviyeli faktör geçersizdir: tam faktöriyelde her faktör en az iki seviyede değiştirilir. Sabit tutulan bir koşul plana faktör olarak girmez; kullanıcı onu sonradan ayrı sütun olarak ekleyebilir.
- Satırsız tablo geçersizdir: faktör yoktur, plan tanımsızdır. En az bir faktör gerekir; tek faktörlü (en az iki seviyeli) plan geçerlidir.
- Satırlar karışık sırada olabilir; farklı faktörlerin satırları iç içe geçebilir.
- Kurala uymayan tek bir hücre bütün girdiyi INVALID_INPUT yapar; kısmi sonuç yazılmaz.

## Sıra kuralları

- Faktör sırası: faktörler tabloda ilk görüldükleri satır sırasıyla F1, F2, …, Fk olarak alınır.
- Seviye sırası: her faktörün seviyeleri, o faktörün satırlarında ilk görüldükleri sırayla 0, 1, …, nj − 1 sıra numarası alır.
- Deney sayısı N = n1 · n2 · … · nk (kesin tam sayı çarpımı). Üst sınır: N ≤ 4096. N > 4096 ise girdi geçersizdir; N = 4096 geçerlidir. Her faktör en az iki seviyeli olduğundan k en çok 12'dir.
- Satır sırası standart (Yates) sıradır: İLK faktör en hızlı değişir, son faktör en yavaş. 1'den başlayan deney numarası r için faktör j'nin seviye sıra numarası ⌊(r − 1) / Pj⌋ mod nj'dir; P1 = 1, Pj = n1 · … · n(j−1). Bu, ilk faktörün en düşük basamak olduğu karışık tabanlı sayaçtır.
- Gerekçe: kaynakta 2^k tasarımlar için verilen standart sırada ilk faktör her deneyde, ikinci faktör iki deneyde bir, üçüncü dört deneyde bir değişir; seçilen kural bunun karışık seviye sayılarına doğal genellemesidir ve 2^k tasarımlarda kaynaktaki tabloyla aynı sırayı verir.
- Rastgele sıralama yoktur (belirlenimlilik). Kullanıcı başka bir sıra isterse planı sonradan ayrı adımla (ör. `table-sort-rows`) sıralar.

## Çıkış

- Çıkış yeni tablodur. Sütunlar sırasıyla: `run_column`, sonra F1, …, Fk (sütun adı faktör adının kendisi, birebir).
- `run_column` boş olmayan metindir; herhangi bir faktör adına birebir eşitse girdi geçersizdir (çıkış sütun adları birbirinden farklı olmalıdır). Girdi tablosunda aynı adlı bir sütun bulunması (`factor_column`, `level_column` ya da başka bir sütunla aynı olması) sorun değildir, çünkü çıkış yeni tablodur. Faktör adları birebir eşitlikle zaten birbirinden farklıdır; yalnız harfi farklı adlar ayrı sütunlardır.
- Deney numarası hücresi 1'den N'ye ondalıksız tam sayı metnidir, başında sıfır yoktur (`1`, `2`, …, `4096`). Faktör hücreleri, seviyenin girdideki metninin birebir kopyasıdır.
- Satır sayısı tam N'dir; her seviye birleşimi tam bir kez geçer.
- Sayısal hesap yalnız tam sayı çarpımı, bölme tam kısmı ve kalandır; kayan nokta, ondalık yuvarlama ve rastgelelik yoktur. Yazılan tek sayı deney numarasıdır (≤ 4096), bu yüzden ortak 32 tam basamak sınırı aşılamaz; seviye metinleri sayı olarak işlenmediğinden o sınıra tabi değildir.
- Belirlenimlilik: çıktı yalnız girdi tablosundaki satır sırasına ve hücre metinlerine bağlıdır; aynı girdi her işletim sisteminde bayt bayt aynı çıktıyı verir.
- Yinelenen JSON anahtarı bu sözleşmenin konusu değildir: standart §5.2 gereği ortak çağrı katmanında `INVALID_JSON` olarak reddedilir.
- Hata: şemaya ya da bu koşullara uymayan girdi `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2.

## Elle hesaplanmış örnekler

Örnek 1 (2×2; adı geçmeyen `not` sütunu denetlenmez, boş hücresi geçerlidir, çıktıya girmez). F1 = `sicaklik` (150, 180), F2 = `basinc` (2, 3); N = 2·2 = 4; P1 = 1, P2 = 2. r = 1: (0, 0); r = 2: (1, 0); r = 3: (0, 1); r = 4: (1, 1).

```json
{"table":{"columns":["faktor","seviye","not"],"rows":[["sicaklik","150","C"],["sicaklik","180",""],["basinc","2","bar"],["basinc","3",""]]},"factor_column":"faktor","level_column":"seviye","run_column":"deney"}
```
```json
{"ok":true,"result":{"table":{"columns":["deney","sicaklik","basinc"],"rows":[["1","150","2"],["2","180","2"],["3","150","3"],["4","180","3"]]}}}
```

Örnek 2 (2×3, farklı seviye sayıları, iç içe geçmiş satırlar). İlk görülme: `hiz` (dusuk, yuksek), sonra `katki` (K1, K2, K3). N = 2·3 = 6; P1 = 1, P2 = 2. r = 1…6 için `hiz` sıra no ⌊(r − 1)/1⌋ mod 2 = 0,1,0,1,0,1; `katki` sıra no ⌊(r − 1)/2⌋ mod 3 = 0,0,1,1,2,2.

```json
{"table":{"columns":["ad","deger"],"rows":[["hiz","dusuk"],["katki","K1"],["katki","K2"],["hiz","yuksek"],["katki","K3"]]},"factor_column":"ad","level_column":"deger","run_column":"deney"}
```
```json
{"ok":true,"result":{"table":{"columns":["deney","hiz","katki"],"rows":[["1","dusuk","K1"],["2","yuksek","K1"],["3","dusuk","K2"],["4","yuksek","K2"],["5","dusuk","K3"],["6","yuksek","K3"]]}}}
```

Örnek 3 (2×2×2, kaynaktaki 2^3 standart sırası; `-1` ve `+1` etikettir). N = 8; P1 = 1, P2 = 2, P3 = 4. F1 her deneyde, F2 iki deneyde bir, F3 dört deneyde bir değişir.

```json
{"table":{"columns":["faktor","seviye"],"rows":[["F1","-1"],["F1","+1"],["F2","-1"],["F2","+1"],["F3","-1"],["F3","+1"]]},"factor_column":"faktor","level_column":"seviye","run_column":"no"}
```
```json
{"ok":true,"result":{"table":{"columns":["no","F1","F2","F3"],"rows":[["1","-1","-1","-1"],["2","+1","-1","-1"],["3","-1","+1","-1"],["4","+1","+1","-1"],["5","-1","-1","+1"],["6","+1","-1","+1"],["7","-1","+1","+1"],["8","+1","+1","+1"]]}}}
```

Örnek 4 (harf büyüklüğü farklı iki faktör adı; `10` ile `10.0` ayrı seviyelerdir; `run_column` girdi sütunu `faktor` ile aynı ad olabilir). `Sicaklik` (S1, S2) ve `sicaklik` (10, 10.0) iki ayrı faktördür; N = 4.

```json
{"table":{"columns":["faktor","seviye"],"rows":[["Sicaklik","S1"],["sicaklik","10"],["Sicaklik","S2"],["sicaklik","10.0"]]},"factor_column":"faktor","level_column":"seviye","run_column":"faktor"}
```
```json
{"ok":true,"result":{"table":{"columns":["faktor","Sicaklik","sicaklik"],"rows":[["1","S1","10"],["2","S2","10"],["3","S1","10.0"],["4","S2","10.0"]]}}}
```

Örnek 5 (geçersiz, yinelenen seviye). `sicaklik` faktöründe `150` iki kez geçer.

```json
{"table":{"columns":["faktor","seviye"],"rows":[["sicaklik","150"],["sicaklik","150"],["basinc","2"],["basinc","3"]]},"factor_column":"faktor","level_column":"seviye","run_column":"deney"}
```
```json
{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}
```
çıkış 2.

Örnek 6 (geçersiz, üst sınırı aşan plan). Faktör sütunu `faktor`, seviye sütunu `seviye`; faktörler `F1`, `F2`, …, `F13` sırayla, her biri için önce `S1` sonra `S2` satırı (26 satır). N = 2^13 = 8192 > 4096 → `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2. Karışık seviyeli eşdeğeri: üç faktör 16, 16 ve 17 seviyeli → N = 4352 > 4096, geçersiz.

Sınır notu (geçerli, N = 4096): aynı kurulum `F1`…`F12` ile N = 2^12 = 4096 satır verir; sütunlar `deney`, `F1`, …, `F12`; satır 1 `["1","S1",…,"S1"]`, satır 2 `["2","S2","S1",…,"S1"]`, satır 4096 `["4096","S2",…,"S2"]`. İki faktör 64 ve 64 seviyeli de N = 4096 ile geçerlidir.

Diğer geçersiz örnekler: satırsız tablo; tek seviyeli faktör (ör. Örnek 1'de `basinc` yalnız `2` ile); boş faktör ya da seviye hücresi (`""`); 33 kod noktalı seviye; `run_column` bir faktör adına eşit (Örnek 1'de `"sicaklik"`); `factor_column` ile `level_column` aynı; tabloda olmayan `factor_column`; JSON sayısı ya da `null` hücre (adı geçmeyen sütunda bile); boş `run_column` (`""`); eksik alan; fazladan bir alan (ör. `"mode"`).
