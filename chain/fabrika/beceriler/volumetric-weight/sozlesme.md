# volumetric-weight 0.1.0 sözleşmesi

Görev: her satırda koli ölçüleri (cm), adet ve hacim böleninden satırın toplam hacimsel ağırlığını kg olarak hesaplar; gerçek ağırlık sütunu verilmişse ikisinden büyük olanı faturalanan ağırlık olarak ekler. Kaynak: taşıyıcıların (hava kargo ve ekspres kurye) kamuya açık olarak yayımladığı hacimsel (boyutsal) ağırlık tanımı, formül olarak: hacimsel ağırlık (kg) = boy × en × yükseklik (cm³) / bölen (cm³/kg); faturalanan ağırlık = max(gerçek ağırlık, hacimsel ağırlık). Aynı tanımın inç/lb biçimi ABD Posta Servisi'nin kamuya açık Domestic Mail Manual'ında boyutsal ağırlık olarak yer alır. Tanım metni ve taşıyıcıya özgü tablolar kopyalanmamıştır; kod alınmamıştır; yalnız formül.

Girdi: `{"table": ortak tablo, "length_column": ad, "width_column": ad, "height_column": ad, "quantity": {"column": ad} | {"constant": ondalık metin}, "divisor": {"column": ad} | {"constant": ondalık metin}, "actual_weight_column": ad, "decimals": 0–8 tam sayı}`; `actual_weight_column` isteğe bağlıdır, diğer bütün alanlar zorunludur; başka alan yok; `quantity` ve `divisor` nesnelerinde tam olarak bir alan. Sütun olarak verilen bütün adlar (`length_column`, `width_column`, `height_column`, varsa `actual_weight_column` ve `column` biçimindekiler) birbirinden farklıdır.

Kapsam: yalnız satır başına hacimsel ve faturalanan ağırlık. Sevkiyat başına toplama table-group-sum'ın işidir. Taşıyıcıya özgü yuvarlamalar (ölçüyü bir üst tam cm'ye, ağırlığı bir üst 0.5 kg ya da 1 kg adıma yükseltme), asgari ücretli ağırlık, birim dönüşümü (inç, lb) ve bölenin taşıyıcıya göre seçimi modellenmez; ölçüler ve bölen olduğu gibi kullanılır.

## Girdi değerleri ve birimler

- Boy, en, yükseklik: ondalık metin, > 0, santimetre. Sıra koşulu yoktur (çarpım değişmez). `-0` geçersizdir.
- Adet (`quantity`): aynı ölçüdeki koli sayısı; tam sayı değerli (`3.0` = 3, `2.5` geçersiz) ve ≥ 1. `-0` geçersizdir.
- Bölen (`divisor`): ondalık metin, > 0, birimi cm³/kg (ör. `5000`, `6000`; tam sayı olması gerekmez). `-0` ve `0` geçersizdir.
- Gerçek ağırlık (`actual_weight_column`, verilmişse): bir kolinin tartılan ağırlığı; ondalık metin, > 0, kilogram. `-0` ve `0` geçersizdir.
- `decimals`: JSON tam sayısı 0–8 (`2.0`, `"2"`, `true` geçersiz); satır olmasa da doğrulanır.
- Sabit (`constant`) değerler JSON metni olmalıdır (`{"constant": 5000}` geçersiz) ve satır olmasa da desene ve değer kurallarına uyar.

## Hesap

- V (kg) = adet × boy × en × yükseklik / bölen (satırdaki bütün kolilerin toplam hacimsel ağırlığı).
- Gerçek ağırlık verilmişse G (kg) = adet × gerçek ağırlık; faturalanan C = max(V, G) (eşitse ikisi de aynı değerdir). Adet ortak çarpan olduğundan bu, koli başına büyük olanın adetle çarpımıyla aynıdır.
- Bütün adımlar kesin kesirdir (Fraction ya da eşdeğer kesin ondalık); kayan nokta ve ara yuvarlama yoktur. Karşılaştırma yuvarlanmamış kesin V ve G ile yapılır.
- Her sonuç kesin değerden bir kez `decimals` kesir basamağına `half_up` ile yuvarlanır (tam yarıda sıfırdan uzağa: `1.005`, `decimals` 2 → `1.01`; `0.5`, `decimals` 0 → `1`) ve her zaman tam `decimals` kesir basamağıyla yazılır (`decimals` 0 ise nokta yazılmaz; `19.2`, `decimals` 2 → `19.20`). Yuvarlanınca sıfır kalırsa `0`, `0.00` vb. yazılır; `-0` yazılmaz.
- Yuvarlanmış sonuçlardan birinin tam kısmı 32 basamağı aşarsa (yuvarlamayla 10^32'ye ulaşma dahil) girdi geçersizdir.

## Çıkış

- Başarı: `{"ok":true,"result":{"table": çıkış tablosu}}`, çıkış 0.
- Çıkış tablosu: girdi sütunları kendi sırasıyla ve hücreleri değiştirilmeden (`60.0` yine `60.0`), ardından sabit adlı `volumetric_kg`; `actual_weight_column` verilmişse onun ardından `chargeable_kg`. Satır sayısı ve sırası değişmez. Gerçek ağırlık toplamı (G) ayrı sütun olarak yazılmaz.
- `volumetric_kg` adı (ve `actual_weight_column` verilmişse `chargeable_kg` adı) girdi tablosunda zaten varsa girdi geçersizdir. `actual_weight_column` verilmemişse tabloda `chargeable_kg` adlı bir sütunun bulunması sorun değildir; o sütun adı geçmeyen sütundur ve aynen taşınır.
- Satırlar bağımsızdır: aynı koli kodu ya da birebir aynı satır birden çok kez gelirse her biri ayrı hesaplanır; birleştirme ya da toplama yoktur. Gruplama sütunu yoktur.
- Satırsız tablo: yalnız `volumetric_kg` (ve verilmişse `chargeable_kg`) sütun adları eklenir, `rows` boş kalır. Adı geçen sütunların tabloda bulunması, sabitler ve `decimals` yine denetlenir.

## Ortak kurallar ve geçersizlik

- Ondalık metin deseni `^-?[0-9]{1,32}(\.[0-9]{1,8})?$` (nokta ayraç; `-0` sıfırdır ve çıkışta `-0` yazılmaz). Adı geçen sütunlarda boş hücre (`""`), yalnız boşluklu ya da başı/sonu boşluklu hücre (`" 60"`), `+5`, `.5`, `5.`, `5,5`, `1e2` desene uymaz ve geçersizdir. Gerçek ağırlık sütunu verilmişse onun hücreleri de boş olamaz; gerçek ağırlığı bilinmeyen koliler bu sütun verilmeden ayrı çağrıyla hesaplanır.
- Ortak tablo: `{"columns": [ad, ...], "rows": [[metin, ...], ...]}`; en az bir sütun; sütun adları boş olmayan ve birbirinden farklı metinlerdir; her hücre JSON metnidir; her satır başlık genişliğindedir. Ad eşleşmesi birebir dizgi eşitliğidir: kırpma yok, harf duyarlı (`Boy` ile `boy` farklı adlardır); yalnız boşluktan oluşan ad (`" "`) geçerli bir addır ve olduğu gibi eşlenir. Adı geçen sütunlar tabloda vardır.
- Adı geçmeyen sütunların hücreleri denetlenmez (boş ya da sayı olmayan olabilir) ve aynen taşınır.
- Yinelenen JSON anahtarı §5.2 gereği `INVALID_JSON`'dur; yinelenen sütun adı geçersizdir.
- Adı geçen sütunlarda kurala uymayan tek bir hücre bütün girdiyi INVALID_INPUT yapar.
- Hata: şemaya ya da bu koşullara uymayan girdi `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2.
- Belirlenimli: kesin aritmetik; aynı girdi her işletim sisteminde bayt bayt aynı çıktıyı verir.

## Elle hesaplanmış örnekler

Örnek 1 (bölen sabit 5000, adet ve gerçek ağırlık sütundan, `decimals` 2):

Girdi: `{"table":{"columns":["koli","sevk","boy","en","yuk","adet","kg"],"rows":[["K1","S1","60","40","40","1","12.5"],["K2","S1","30","20","10","3","2.5"],["K3","S2","50.25","10","10","1","1"]]},"length_column":"boy","width_column":"en","height_column":"yuk","quantity":{"column":"adet"},"divisor":{"constant":"5000"},"actual_weight_column":"kg","decimals":2}`

Hesap: K1: V = 1 × 60 × 40 × 40 / 5000 = 96 000 / 5000 = 19.2 → `19.20`; G = 12.5; C = 19.2 → `19.20`. K2: V = 3 × 6000 / 5000 = 3.6 → `3.60`; G = 3 × 2.5 = 7.5; C = 7.5 → `7.50`. K3: V = 5025 / 5000 = 1.005 → `1.01` (tam yarı, sıfırdan uzağa); G = 1; C = 1.005 → `1.01`.

Çıktı: `{"ok":true,"result":{"table":{"columns":["koli","sevk","boy","en","yuk","adet","kg","volumetric_kg","chargeable_kg"],"rows":[["K1","S1","60","40","40","1","12.5","19.20","19.20"],["K2","S1","30","20","10","3","2.5","3.60","7.50"],["K3","S2","50.25","10","10","1","1","1.01","1.01"]]}}}`

Örnek 2 (gerçek ağırlık yok, bölen sütundan, adet sabit, `decimals` 0):

Girdi: `{"table":{"columns":["koli","L","W","H","bolen"],"rows":[["P1","120","80","100","6000"],["P2","45.5","30","20","5000"],["P3","25","20","5","5000"]]},"length_column":"L","width_column":"W","height_column":"H","quantity":{"constant":"1"},"divisor":{"column":"bolen"},"decimals":0}`

Hesap: P1: 960 000 / 6000 = 160 → `160`. P2: 27 300 / 5000 = 5.46 → `5`. P3: 2500 / 5000 = 0.5 → `1` (tam yarı, sıfırdan uzağa).

Çıktı: `{"ok":true,"result":{"table":{"columns":["koli","L","W","H","bolen","volumetric_kg"],"rows":[["P1","120","80","100","6000","160"],["P2","45.5","30","20","5000","5"],["P3","25","20","5","5000","1"]]}}}`

Örnek 3 (geçersiz): Örnek 1'de K2'nin `kg` hücresi `""` ya da `"0"` ise; ya da K1'in `adet` hücresi `"1.5"` ise; ya da `"divisor":{"constant":"0"}` ya da `{"constant":5000}` ise; ya da tabloda `volumetric_kg` adlı sütun varsa çıktı `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2.
