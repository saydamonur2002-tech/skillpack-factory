# tiered-rate-apply 0.1.0 sözleşmesi

Görev: her satırda tüketim miktarına istekte verilen kademe tablosunu uygulayıp kademeli tutarı (her kademeye düşen miktar × o kademenin birim fiyatı, kademeler üzerinden toplam) hesaplar ve tek yeni sütun olarak en sona ekler. Diğer sütunlar ve satır sırası değişmez. Kaynak: kamuya açık blok (kademeli, artan blok) tarife tanımı: tüketim ardışık bloklara bölünür ve her bloğa düşen miktar yalnız o bloğun birim fiyatıyla ücretlendirilir (ABD Enerji Bilgi İdaresi EIA yayınlarında "block rate" yapısı olarak geçen genel tanım; ABD hükümeti, kamu malı). Hiçbir tarife değeri, tablo ya da kod alınmamıştır; tarife tamamen kullanıcıdan gelir, gömülü tarife yoktur.

Zincirdeki yeri (uygulama 016-01): `csv-table-read` → `tiered-rate-apply` → `table-column-round` → `table-xlsx-write`.

Girdi: `{"table": ortak tablo, "quantity_column": ad, "tiers": [{"up_to": ondalık metin | null, "price": ondalık metin}, ...], "output_column": ad, "decimals": 0–8 tam sayı}`; beş alanın beşi de zorunlu, başka alan yok. Her kademe nesnesinde tam olarak iki alan (`up_to` ve `price`) bulunur, başka alan yok.

## Anlam ve kapsam

- Bir satır = bir tüketim (ör. bir abonenin bir dönemlik kWh'i). Miktar `quantity_column` hücresidir.
- Tek işlev: yalnız kademe tablosunun miktara uygulanması. Kapsam dışı: sabit (abonelik) bedeli, vergi, fon ve pay, gün oranlaması (dönem kısa ya da uzunsa sınırları ölçekleme), sezon/saat dilimi tarifesi, kademe tablosunu abone grubuna göre seçme, ters yönlü (şebekeye verilen) enerji, para birimi ve birim dönüşümü. Bunlar zincirde başka becerilerle (ör. `table-column-multiply`, `table-join`) yapılır.
- Birim: miktar hangi birimdeyse (kWh, m³ …) `up_to` aynı birimdedir ve `price` o birim başına fiyattır; beceri birimi bilmez ve denetleyemez. Sonuç fiyatın para birimindedir.

## Kademe tablosu (`tiers`)

- `tiers` en az 1 öğeli JSON dizisidir; üst öğe sayısı sınırı yoktur (yalnız standart §5'teki 65.536 bayt istek sınırı).
- `up_to`, kademenin **birikimli** üst sınırıdır (kademe genişliği değildir): `[{"up_to":"100",…},{"up_to":"300",…},{"up_to":null,…}]` → 1. kademe 0–100, 2. kademe 100–300, 3. kademe 300'ün üstü.
- Son öğenin `up_to` değeri JSON `null`'dır (sınırsız kademe). Son öğe dışındaki her öğenin `up_to` değeri ondalık metindir (JSON sayısı geçersiz), > 0'dır ve bir öncekinden sayısal değerce kesin büyüktür (`100` ile `100.0` eşittir → artan değil → geçersiz). Son öğeden önce gelen bir `null` ya da son öğede bir sayı metni geçersizdir. Tek öğeli tablo (`[{"up_to":null,"price":…}]`) geçerlidir ve düz fiyattır.
- `price` ondalık metindir (JSON sayısı geçersiz) ve ≥ 0'dır; `0` geçerlidir (ücretsiz kademe), eksi fiyat geçersizdir. Fiyatların artan olması gerekmez (azalan blok tarife de geçerlidir).
- `tiers` ve `decimals` satır olmasa da doğrulanır.

## Kademe sınırı ve satır kuralları

- Miktar q ondalık metindir ve q ≥ 0'dır. Eksi miktar (ör. `-5`) geçersizdir: tek bir eksi hücre bütün girdiyi INVALID_INPUT yapar. `-0` sıfırdır ve geçerlidir.
- Sınırlar b0 = 0 < b1 < … < b(k−1), bk = ∞ olsun. Kademe i (1 ≤ i ≤ k) (b(i−1), bi] aralığını kapsar: **alt sınır hariç, üst sınır dahil.** Tam sınır değerindeki miktar alttaki kademeye aittir: `up_to` `"100"` iken q = 100'ün tamamı 1. kademededir ve 2. kademeye 0 düşer; q = 100.00000001 ise 0.00000001 birim 2. kademeye düşer.
- Kademe i'ye düşen miktar: mi = max(0, min(q, bi) − b(i−1)). Tutar = Σ mi × pi. Bu formülde tutar q'ya göre süreklidir; sınırın hangi kademeye ait olduğu tutarı değiştirmez, ama kural yukarıdaki gibi bağlıdır.
- q = 0 → tutar 0.

## Hesap (kesin; kayan nokta yok)

- Tutar kesin kesirle (Fraction ya da yeterli duyarlıkta Decimal; ara yuvarlama yok) hesaplanır, en sonda bir kez `decimals` kesir basamağına `half_up` ile yuvarlanır (tam yarıda sıfırdan uzağa: `0.125`→`0.13`, `0.005`→`0.01`; yarımda çift kuralı `0.12` verirdi, bu yanlıştır).
- Yazım: her zaman tam `decimals` kesir basamağıyla (`decimals` 0 ise nokta yazılmaz: `170.00`, `8`). Tutar ≥ 0'dır; `-0` yazılmaz (`0.00`). Üs gösterimi, binlik ayırıcı ve para birimi yazılmaz.
- `decimals` JSON tam sayısıdır, 0 ≤ `decimals` ≤ 8 (`2.0`, `"2"`, `true`, `9`, `-1` geçersiz).
- 32 tam basamak sınırı: yuvarlanmış tutarın tam kısmı 32 basamağı aşarsa (≥ 10^32; yuvarlamayla 10^32'ye ulaşma dahil) bütün girdi geçersizdir.
- Zincir notu: tutarı faturada istenen basamakta almak için `decimals` doğrudan o değerle verilmelidir. Burada 8 basamağa yuvarlayıp sonra `table-column-round` ile 2 basamağa yuvarlamak iki kez yuvarlama demektir ve tek seferlik yuvarlamadan farklı sonuç verebilir; bu becerinin sorumluluğu değildir.

## Çıkış

- Başarı: `{"ok":true,"result":{"table": çıkış tablosu}}`, çıkış 0.
- Sütunlar: girdi sütunları kendi sırasıyla ve hücreleri değiştirilmeden, ardından `output_column`. Satır sayısı ve sırası girdiyle aynıdır.
- Satırlar bağımsızdır; anahtar sütunu yoktur: aynı abone/ad birden çok satırda geçerse her satır ayrı ayrı ücretlendirilir, toplanmaz ve tekilleştirilmez (kademe tablosu satır başına baştan uygulanır).
- Satırsız tablo: yalnız `output_column` adı eklenir, `rows` boş kalır (`tiers`, `decimals`, `quantity_column`'un tabloda olması ve `output_column`'un tabloda olmaması yine doğrulanır).

## Ortak kurallar

- Ortak tablo: `{"columns": [ad, ...], "rows": [[metin, ...], ...]}`; en az bir sütun; sütun adları boş olmayan ve birbirinden farklı metinlerdir; her hücre JSON metnidir; her satır başlık genişliğindedir. Ad eşleşmesi birebir dizgi eşitliğidir: kırpma yok, harf duyarlı (`kWh` ile `kwh` farklıdır); yalnız boşluktan oluşan ad (`" "`) geçerlidir ve olduğu gibi eşlenir (`output_column` dahil). `quantity_column` ve `output_column` boş olmayan JSON metinleridir; `quantity_column` tabloda vardır, `output_column` tabloda yoktur.
- Ondalık metin deseni `^-?[0-9]{1,32}(\.[0-9]{1,8})?$` (nokta ayraç; `-0` sıfırdır ve çıkışta `-0` yazılmaz). Miktar hücreleri, `up_to` ve `price` buna uyar. Boş hücre (`""`), yalnız boşluklu ya da başı/sonu boşluklu hücre, `+5`, `.5`, `5.`, `1,5`, `1e3`, `100kWh` geçersizdir.
- Adı geçmeyen sütunların hücreleri denetlenmez (boş ya da sayı olmayan olabilir) ve aynen taşınır.
- Yinelenen JSON anahtarı standart §5.2 gereği `INVALID_JSON`'dur; yinelenen sütun adı geçersizdir.
- Adı geçen sütunda kurala uymayan tek bir hücre bütün girdiyi INVALID_INPUT yapar; kısmi sonuç verilmez.
- Hata: şemaya ya da bu koşullara uymayan girdi `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2.
- Belirlenimli: gömülü veri ve kayan nokta yoktur; aynı girdi her işletim sisteminde bayt bayt aynı çıktıyı verir.

## Elle hesaplanmış örnekler

Örnek 1 (üç kademe, sınırda tam eşitlik, `decimals` 2):

Girdi: `{"table":{"columns":["abone","kwh"],"rows":[["A","0"],["B","100"],["C","100.5"],["D","250"],["E","300"],["F","450.25"]]},"quantity_column":"kwh","tiers":[{"up_to":"100","price":"0.5"},{"up_to":"300","price":"0.8"},{"up_to":null,"price":"1.2"}],"output_column":"tutar","decimals":2}`

Hesap (1. kademe 0–100 × 0.5, 2. kademe 100–300 × 0.8, 3. kademe 300 üstü × 1.2):
- A: 0 → `0.00`.
- B: q = 100 sınırda; tamamı 1. kademe: 100 × 0.5 = 50 → `50.00`.
- C: 100 × 0.5 + 0.5 × 0.8 = 50 + 0.4 = 50.4 → `50.40`.
- D: 50 + 150 × 0.8 = 50 + 120 = 170 → `170.00`.
- E: q = 300 sınırda; 50 + 200 × 0.8 = 210, 3. kademeye 0 → `210.00`.
- F: 50 + 160 + 150.25 × 1.2 = 210 + 180.3 = 390.3 → `390.30`.

Çıktı: `{"ok":true,"result":{"table":{"columns":["abone","kwh","tutar"],"rows":[["A","0","0.00"],["B","100","50.00"],["C","100.5","50.40"],["D","250","170.00"],["E","300","210.00"],["F","450.25","390.30"]]}}}`, çıkış 0.

Örnek 2 (iki kademe, tam yarı `half_up`, adı geçmeyen sütunda boş hücre):

Girdi: `{"table":{"columns":["m3","not"],"rows":[["1",""],["50","x"],["51",""],["0.04",""],["120",""]]},"quantity_column":"m3","tiers":[{"up_to":"50","price":"0.125"},{"up_to":null,"price":"0.3333"}],"output_column":"bedel","decimals":2}`

Hesap:
- 1 × 0.125 = 0.125, tam yarı → `0.13`.
- 50 × 0.125 = 6.25 → `6.25`.
- 6.25 + 1 × 0.3333 = 6.5833 → `6.58`.
- 0.04 × 0.125 = 0.005, tam yarı → `0.01`.
- 6.25 + 70 × 0.3333 = 6.25 + 23.331 = 29.581 → `29.58`.

Çıktı: `{"ok":true,"result":{"table":{"columns":["m3","not","bedel"],"rows":[["1","","0.13"],["50","x","6.25"],["51","","6.58"],["0.04","","0.01"],["120","","29.58"]]}}}`, çıkış 0.

Örnek 3 (tek sınırsız kademe = düz fiyat, `decimals` 0, aynı ad iki satırda):

Girdi: `{"table":{"columns":["ad","q"],"rows":[["K","1"],["K","3"],["L","0.2"],["M","-0"]]},"quantity_column":"q","tiers":[{"up_to":null,"price":"2.5"}],"output_column":"t","decimals":0}`

Hesap: 2.5 → `3`; 7.5 → `8`; 0.5 → `1` (hepsi tam yarı, sıfırdan uzağa); `-0` = 0 → `0`. İki `K` satırı ayrı ayrı ücretlendirilir.

Çıktı: `{"ok":true,"result":{"table":{"columns":["ad","q","t"],"rows":[["K","1","3"],["K","3","8"],["L","0.2","1"],["M","-0","0"]]}}}`, çıkış 0.

Örnek 4 (satırsız): Örnek 1'de `"rows":[]` → `{"ok":true,"result":{"table":{"columns":["abone","kwh","tutar"],"rows":[]}}}`, çıkış 0.

Örnek 5 (geçersiz; her biri `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2). Örnek 1'den tek değişiklikle:
- Bir `kwh` hücresi `"-5"`, `""`, `" 100"`, `"1,5"` ya da `"abc"`.
- `tiers` `[]`; son kademe `{"up_to":"500","price":"1.2"}` (sınırsız değil); ortadaki kademe `{"up_to":null,"price":"0.8"}`; `up_to` sırası `"300"`, `"100"` ya da `"100"`, `"100.0"` (kesin artan değil); ilk `up_to` `"0"` ya da `"-10"`; `{"up_to":100,"price":"0.5"}` (JSON sayısı); `{"price":"0.5"}` (alan eksik) ya da `{"up_to":"100","price":"0.5","unit":"kWh"}` (fazla alan); `"price":"-0.5"`.
- `"output_column":"kwh"` (tabloda var); `"quantity_column":"KWH"` (tabloda yok, harf duyarlı); `"decimals":9`, `"decimals":2.0`; `decimals` alanı yok; fazladan `"mode"` alanı.
- Tutarın tam kısmı 32 basamağı aşarsa (ör. q `99999999999999999999999999999999` ve tek kademe fiyatı `"10"`).
