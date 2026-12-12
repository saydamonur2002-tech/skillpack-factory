# dye-recipe-owf 0.1.0 sözleşmesi

Görev: her reçete satırında kumaş ağırlığı, flotte oranı ve dozdan (% owf ya da g/L) tartılacak boyar madde ya da kimyasal miktarını gram olarak hesaplar ve tek yeni sütun olarak en sona ekler. Kaynak: owf (on weight of fabric/fiber) ve flotte oranı (liquor ratio, banyo : mal) tanımları; ABD EPA, "Best Management Practices for Pollution Prevention in the Textile Industry", EPA/625/R-96/004 (1996), ABD hükümeti belgesi, kamu malı. Kod alınmamıştır; yalnız tanım ve formül.

Girdi: `{"table": ortak tablo, "fabric_kg": {"column": ad} | {"constant": ondalık metin}, "liquor_ratio": {"column": ad} | {"constant": ondalık metin}, "dose_column": ad, "unit_column": ad, "output_column": ad, "decimals": 0–8 tam sayı}`; altı alanın hepsi zorunlu, başka alan yok; `fabric_kg` ve `liquor_ratio` nesnelerinde tam olarak bir alan. Sütun olarak verilen bütün adlar (`dose_column`, `unit_column` ve `column` biçimindekiler) birbirinden farklıdır.

- Bir satır = bir partide bir reçete kalemi. Birimler sabittir: kumaş ağırlığı W kilogram; flotte oranı L, 1 : L yazımındaki L sayısıdır (kg mal başına litre banyo; 1 kg su = 1 L kabul edilir); sonuç gram.
- Birim hücresi tam olarak `%` (owf yüzdesi) ya da `g/L` metnidir (birebir, harf duyarlı; `g/l`, `G/L`, `owf`, `% `, `""` geçersiz).
- Değer kuralları (her satırda, birimden bağımsız): W > 0; L > 0; doz ≥ 0 (`0` ve `-0` geçerli, sonuç 0). Birim `%` ise ayrıca doz ≤ 100. `g/L` dozunun desen dışında üst sınırı yoktur. L, yalnız `%` kalemleri olsa da her satırda doğrulanır.
- Hesap (satır başına, kesin kesir; kayan nokta yok, ara yuvarlama yok):
  - `%`: gram = W × 1000 × doz / 100 = W × doz × 10
  - `g/L`: banyo hacmi V = W × L litre; gram = doz × V = doz × W × L
- Yazım: sonuç `decimals` kesir basamağına `half_up` (tam yarıda sıfırdan uzağa: `3.125`→`3.13`) yuvarlanır ve her zaman tam `decimals` kesir basamağıyla yazılır (`decimals` 0 ise nokta yazılmaz). Yuvarlanınca sıfır kalırsa `0` / `0.00` vb. yazılır; `-0` yazılmaz.
- `decimals` JSON tam sayısıdır, 0 ≤ decimals ≤ 8 (`2.0`, `"2"`, `true`, `9`, `-1` geçersiz) ve satır olmasa da doğrulanır. Sabit (`constant`) değerler de satır olmasa da desene ve değer kurallarına uymalıdır.
- Banyo hacmi, toplam reçete, stok solüsyonu seyreltmesi, pick-up/emdirme ve kg'a çevirme bu becerinin işi değildir; yalnız tek sütun eklenir.
- Çıkış: girdi sütunları kendi sırasıyla ve hücreleri değiştirilmeden, ardından `output_column`. Satır sayısı ve sırası değişmez. `output_column` girdi tablosunda varsa girdi geçersizdir.
- Satırlar bağımsızdır: aynı kalem aynı partide birden çok kez gelirse her biri ayrı hesaplanır, birleştirme ya da toplama yapılmaz.
- Yuvarlanmış sonucun tam kısmı 32 basamağı aşarsa (yuvarlamayla 10^32'ye ulaşma dahil) girdi geçersizdir.
- Satırsız tablo: yalnız `output_column` adı eklenir, `rows` boş kalır.
- Ondalık metin deseni `^-?[0-9]{1,32}(\.[0-9]{1,8})?$` (nokta ayraç; `-0` sıfırdır ve çıkışta `-0` yazılmaz). Adı geçen sayısal sütunlarda boş hücre (`""`), yalnız boşluklu ya da başı/sonu boşluklu hücre, `+2`, `.5`, `2.`, `2,5`, `1e2`, `2.5%` desene uymaz ve geçersizdir. Sabit değer JSON metni olmalıdır (`{"constant": 8}` geçersiz).
- Ortak tablo: `{"columns": [ad, ...], "rows": [[metin, ...], ...]}`; en az bir sütun; sütun adları boş olmayan ve birbirinden farklı metinlerdir; her hücre JSON metnidir; her satır başlık genişliğindedir. Ad eşleşmesi birebir dizgi eşitliğidir: kırpma yok, harf duyarlı; yalnız boşluktan oluşan ad (`" "`) geçerli bir addır ve olduğu gibi eşlenir (`output_column` dahil). Adı geçen sütunlar tabloda vardır.
- Adı geçmeyen sütunların hücreleri (ör. kalem adı) denetlenmez (boş olabilir) ve aynen taşınır.
- Yinelenen JSON anahtarı §5.2 gereği `INVALID_JSON`'dur; yinelenen sütun adı geçersizdir.
- Başarı: `{"ok":true,"result":{"table": çıkış tablosu}}`, çıkış 0.
- Adı geçen sütunlarda kurala uymayan tek bir hücre bütün girdiyi INVALID_INPUT yapar.
- Hata: şemaya ya da bu koşullara uymayan girdi `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2.

## Elle hesaplanmış örnekler

Örnek 1 (tek parti, ağırlık ve flotte sabit: 120 kg, 1:8):

Girdi: `{"table":{"columns":["kalem","doz","birim"],"rows":[["Reaktif Sarı","2.5","%"],["Reaktif Kırmızı","0.035","%"],["Tuz","60","g/L"],["Soda","20","g/L"]]},"fabric_kg":{"constant":"120"},"liquor_ratio":{"constant":"8"},"dose_column":"doz","unit_column":"birim","output_column":"miktar_g","decimals":2}`

Hesap: Sarı: 120 × 2.5 × 10 = 3000 → `3000.00`. Kırmızı: 120 × 0.035 × 10 = 42 → `42.00`. V = 120 × 8 = 960 L. Tuz: 60 × 960 = 57600 → `57600.00`. Soda: 20 × 960 = 19200 → `19200.00`.

Çıktı: `{"ok":true,"result":{"table":{"columns":["kalem","doz","birim","miktar_g"],"rows":[["Reaktif Sarı","2.5","%","3000.00"],["Reaktif Kırmızı","0.035","%","42.00"],["Tuz","60","g/L","57600.00"],["Soda","20","g/L","19200.00"]]}}}`

Örnek 2 (laboratuvar, ağırlık ve flotte sütundan; tam yarı):

Girdi: `{"table":{"columns":["parti","kg","flotte","doz","birim"],"rows":[["L1","0.25","10","1.25","%"],["L1","0.25","10","2.5","g/L"],["L2","0.333","12","0.0125","%"]]},"fabric_kg":{"column":"kg"},"liquor_ratio":{"column":"flotte"},"dose_column":"doz","unit_column":"birim","output_column":"miktar_g","decimals":2}`

Hesap: L1 `%`: 0.25 × 1.25 × 10 = 3.125 → `3.13` (tam yarı, sıfırdan uzağa). L1 `g/L`: 2.5 × 0.25 × 10 = 6.25 → `6.25`. L2 `%`: 0.333 × 0.0125 × 10 = 0.041625 → `0.04`.

Çıktı: `{"ok":true,"result":{"table":{"columns":["parti","kg","flotte","doz","birim","miktar_g"],"rows":[["L1","0.25","10","1.25","%","3.13"],["L1","0.25","10","2.5","g/L","6.25"],["L2","0.333","12","0.0125","%","0.04"]]}}}`

Örnek 3 (geçersiz): Örnek 1'de bir birim hücresi `"g/l"`, ya da bir `%` dozu `"100.5"`, ya da `"liquor_ratio":{"constant":"0"}` ise çıktı `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2.
