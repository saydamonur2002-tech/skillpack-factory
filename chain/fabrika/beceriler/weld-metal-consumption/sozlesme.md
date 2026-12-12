# weld-metal-consumption 0.1.0 sözleşmesi

Görev: her satırda dikiş kesiti (köşe kaynağının a ölçüsünden ya da doğrudan kesit alanından), dikiş boyu, yoğunluk ve yığma verimliliğinden yığılan kaynak metali ağırlığını ve kaynak teli sarfiyatını kg olarak hesaplar ve iki yeni sütun olarak en sona ekler. Kaynak: köşe kaynağı boğaz kalınlığı (a) ve bacak tanımları TM 9-237, Welding Theory and Application (ABD Ordusu teknik el kitabı, kamu malı); eşit bacaklı düz köşe kaynağında bacak z = a·√2 olduğundan kesit (dik üçgen) alanı z²/2 = a²'dir (geometri). Yığılan metal kütlesi = kesit alanı × dikiş boyu × yoğunluk (tanım); yığma verimliliği = yığılan metal kütlesi / harcanan dolgu metali kütlesi (tanım), dolayısıyla tel sarfiyatı = yığılan metal / verim. Birim eşdeğerliği 1 g/cm³ = 1 kg/dm³ (NIST SP 811, kamu malı). Kod alınmamıştır; yalnız tanım ve formül.

Girdi: `{"table": ortak tablo, "weld_type_column": ad, "size_column": ad, "length_column": ad, "density": {"column": ad} | {"constant": ondalık metin}, "efficiency": {"column": ad} | {"constant": ondalık metin}, "decimals": 0–8 tam sayı}`; altı alanın hepsi zorunlu, başka alan yok; `density` ve `efficiency` nesnelerinde tam olarak bir alan. Sütun olarak verilen bütün adlar (`weld_type_column`, `size_column`, `length_column` ve `column` biçimindekiler) birbirinden farklıdır.

Kapsam: yalnız teorik kesitten yığılan metal ve tel sarfiyatı. Fazla dolgu (kep, kök taşması), aralık (kök açıklığı) payı, paso sayısı, ark süresi, gaz ve elektrot koçanı kaybı ayrıca modellenmez (kesit alanına ya da verime katılır); toplamlar table-group-sum'ın işidir.

## Dikiş tipleri

`weld_type_column` hücresi tam olarak aşağıdaki iki metinden biridir (birebir dizgi eşitliği: harf duyarlı, kırpma yok; `Fillet`, `" fillet"`, `""` geçersizdir). `size_column` hücresinin anlamı tipe bağlıdır:

| Tip | `size_column` değeri | Kesit alanı S (mm²) |
| --- | --- | --- |
| `fillet` (eşit bacaklı düz köşe kaynağı) | boğaz kalınlığı a, mm | a² |
| `area` (herhangi bir dikiş, kesit doğrudan) | kesit alanı, mm² | değerin kendisi |

- `fillet` için ölçü daima a (boğaz) ölçüsüdür; bacak boyu z verilmez ve beceri z'den a'ya dönüştürmez (z verilirse sonuç 2 kat çıkar; beceri bunu sezmez). Eşit olmayan bacaklı, içbükey ya da dışbükey köşe kaynağı ve alın kaynakları `area` ile verilir.

## Girdi değerleri ve birimler

- Ölçü (`size_column`): ondalık metin, > 0 (`fillet` için mm, `area` için mm²).
- Dikiş boyu (`length_column`): ondalık metin, > 0, milimetre (mm). Metre verilmez (sonuç 1000 kat küçük çıkar; beceri bunu sezmez).
- Yoğunluk: ondalık metin, > 0; birimi g/cm³'tür ve kg/dm³ ile sayısal olarak aynıdır (`7.85` iki birimde de aynı yazılır); birim alanı ya da dönüşüm yoktur.
- Verim (`efficiency`): yığma verimliliği, yüzde (`90` = %90); ondalık metin, 0 < verim ≤ 100 (`100` dahil, `0` ve `100.01` geçersiz).
- `-0` sıfırdır; > 0 koşulunu sağlamaz.
- `decimals`: JSON tam sayısı 0–8 (`2.0`, `"2"`, `true` geçersiz); satır olmasa da doğrulanır.
- Sabit (`constant`) değerler JSON metni olmalıdır (`{"constant": 90}` geçersiz) ve satır olmasa da desene ve değer kurallarına uyar.

## Hesap

- Yığılan metal (kg) = S (mm²) × boy (mm) × yoğunluk (g/cm³) / 1 000 000 (mm³ → cm³ için /1000, g → kg için /1000).
- Tel sarfiyatı (kg) = yığılan metal × 100 / verim; yığılan metalin yuvarlanmamış kesin değeri kullanılır (yazılan değerden değil).
- Bütün ara adımlar kesin kesirdir (Fraction ya da eşdeğer kesin ondalık; `/ verim` bölmesi kesin kesirde yapılır, sonlu ondalık bağlamına bölünmez); kayan nokta ve ara yuvarlama yoktur.
- Her iki sonuç kesin değerinden bir kez `decimals` kesir basamağına `half_up` ile yuvarlanır (tam yarıda sıfırdan uzağa; tam yarı yalnız kesin değer tam yarıysa olur: `0.2355` → `0.236`, `1.37375` → 4 basamakta `1.3738`) ve her zaman tam `decimals` kesir basamağıyla yazılır (`decimals` 0 ise nokta yazılmaz). Yuvarlanınca sıfır kalırsa `0`, `0.000` vb. yazılır; `-0` yazılmaz.
- Yuvarlanmış sonuçlardan birinin tam kısmı 32 basamağı aşarsa (yuvarlamayla 10^32'ye ulaşma dahil) girdi geçersizdir.

## Çıkış

- Başarı: `{"ok":true,"result":{"table": çıkış tablosu}}`, çıkış 0.
- Çıkış tablosu: girdi sütunları kendi sırasıyla ve hücreleri değiştirilmeden (`4.0` yine `4.0`), ardından sabit adlı `deposited_kg`, sonra `wire_kg`. Satır sayısı ve sırası değişmez. `deposited_kg` ya da `wire_kg` adı girdi tablosunda varsa girdi geçersizdir.
- Satırlar bağımsızdır: aynı dikiş kodu ya da birebir aynı satır birden çok kez gelirse her biri ayrı hesaplanır; birleştirme ya da toplama yoktur.
- Satırsız tablo: yalnız `deposited_kg` ve `wire_kg` sütun adları eklenir, `rows` boş kalır. Sabitler, adı geçen sütunların varlığı ve `decimals` yine denetlenir.

## Ortak kurallar ve geçersizlik

- Ondalık metin deseni `^-?[0-9]{1,32}(\.[0-9]{1,8})?$` (nokta ayraç; `-0` sıfırdır ve çıkışta `-0` yazılmaz). Adı geçen sayı sütunlarında boş hücre (`""`), yalnız boşluklu ya da başı/sonu boşluklu hücre (`" 4"`), `+4`, `.5`, `4.`, `4,5`, `1e2` desene uymaz ve geçersizdir.
- Ortak tablo: `{"columns": [ad, ...], "rows": [[metin, ...], ...]}`; en az bir sütun; sütun adları boş olmayan ve birbirinden farklı metinlerdir; her hücre JSON metnidir; her satır başlık genişliğindedir. Ad eşleşmesi birebir dizgi eşitliğidir: kırpma yok, harf duyarlı (`Boy` ile `boy` farklıdır); yalnız boşluktan oluşan ad (`" "`) geçerli bir addır ve olduğu gibi eşlenir. Adı geçen sütunlar tabloda vardır.
- Adı geçmeyen sütunların hücreleri denetlenmez (boş ya da sayı olmayan olabilir) ve aynen taşınır.
- Yinelenen JSON anahtarı §5.2 gereği `INVALID_JSON`'dur; yinelenen sütun adı geçersizdir.
- Adı geçen sütunlarda kurala uymayan tek bir hücre bütün girdiyi INVALID_INPUT yapar.
- Hata: şemaya ya da bu koşullara uymayan girdi `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2.
- Belirlenimli: kesin aritmetik; aynı girdi her işletim sisteminde bayt bayt aynı çıktıyı verir.

## Elle hesaplanmış örnekler

Örnek 1 (karışık tipler, yoğunluk sabit, verim sütundan, `decimals` 3):

Girdi: `{"table":{"columns":["dikis","tip","olcu","boy","verim"],"rows":[["K1","fillet","4","1000","90"],["K2","fillet","5","1200","95"],["K3","area","45.5","2500","65"]]},"weld_type_column":"tip","size_column":"olcu","length_column":"boy","density":{"constant":"7.85"},"efficiency":{"column":"verim"},"decimals":3}`

Hesap:
- K1: S = 4² = 16; yığılan = 16 × 1000 × 7.85 / 10^6 = 0.1256 → `0.126`; tel = 0.1256 × 100 / 90 = 0.139555… → `0.140`.
- K2: S = 5² = 25; yığılan = 25 × 1200 × 7.85 / 10^6 = 0.2355 → `0.236` (tam yarı, sıfırdan uzağa); tel = 0.2355 × 100 / 95 = 0.247894… → `0.248`.
- K3: S = 45.5; yığılan = 45.5 × 2500 × 7.85 / 10^6 = 0.8929375 → `0.893`; tel = 0.8929375 × 100 / 65 = 1.37375 → `1.374`.

Çıktı: `{"ok":true,"result":{"table":{"columns":["dikis","tip","olcu","boy","verim","deposited_kg","wire_kg"],"rows":[["K1","fillet","4","1000","90","0.126","0.140"],["K2","fillet","5","1200","95","0.236","0.248"],["K3","area","45.5","2500","65","0.893","1.374"]]}}}`

Örnek 2 (hepsi sütundan; `decimals` 4, tel sonucunda tam yarı):

Girdi: `{"table":{"columns":["no","t","S","L","rho","eta"],"rows":[["K3","area","45.5","2500","7.85","65"]]},"weld_type_column":"t","size_column":"S","length_column":"L","density":{"column":"rho"},"efficiency":{"column":"eta"},"decimals":4}`

Hesap: yığılan = 0.8929375 → `0.8929`; tel = 1.37375 → `1.3738` (tam yarı, sıfırdan uzağa).

Çıktı: `{"ok":true,"result":{"table":{"columns":["no","t","S","L","rho","eta","deposited_kg","wire_kg"],"rows":[["K3","area","45.5","2500","7.85","65","0.8929","1.3738"]]}}}`

Örnek 3 (geçersiz): Örnek 1'de K1'in tip hücresi `"Fillet"` ise; `olcu` hücresi `""` ya da `"-0"` ise; `verim` hücresi `"0"` ya da `"100.01"` ise; ya da tabloda `wire_kg` adlı bir sütun varsa çıktı `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2.
