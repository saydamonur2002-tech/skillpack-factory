# batch-yield-reconciliation 0.1.0 sözleşmesi

Görev: her parti satırında teorik girdi, gerçek çıktı, fire ve kayıplardan teorik verim yüzdesini, hesaba katılan miktar yüzdesini ve açıklanamayan uzlaştırma farkını hesaplar ve üç sabit adlı yeni sütun olarak en sona ekler. Kaynak: ABD Federal Düzenlemeler Kodu, 21 CFR 210.3(b)(17) teorik verim, (b)(18) gerçek verim, (b)(19) teorik verimin yüzdesi tanımları ve 21 CFR 211.103 (verim hesabı) ile kütle denkliği (girdi = çıktı + kayıplar + fark); ABD hükümeti metni, kamu malı. Kod alınmamıştır; yalnız tanım ve formül.

Girdi: `{"table": ortak tablo, "input_column": ad, "output_column": ad, "loss_columns": [ad, ...], "decimals": 0–8 tam sayı}`; dört alanın hepsi zorunlu, başka alan yok. `loss_columns` 0 ya da daha çok ad içerir (boş liste geçerlidir: kayıp yok). `input_column`, `output_column` ve `loss_columns` öğelerinin hepsi birbirinden farklıdır.

## Anlam ve kapsam

- Bir satır = bir parti (ya da bir üretim evresi). Bütün miktarlar aynı birimdedir; beceri birim dönüştürmez.
- Girdi I: o evrede kayıp ve hata olmasaydı elde edilecek teorik miktar (21 CFR 210.3(b)(17)). Fiziksel karıştırma/dolumda yüklenen toplam malzemedir; tepkimeli üretimde stokiyometrik teorik miktar kullanıcı tarafından verilir (beceri stokiyometri hesaplamaz).
- Çıktı O: gerçek verim, yani evrede gerçekten elde edilen ürün (210.3(b)(18)).
- Kayıplar L1…Lk: kayıt altına alınmış, I ile aynı temelde ifade edilmiş miktarlar (fire, numune, döküntü, hat içi kalıntı vb.).
- Kapsam dışı: kabul sınırı ve sapma işareti (sonraki adım `table-threshold-flag`, ör. `accounted_pct` için alt 98, üst 102), partilerin toplanması (`table-group-sum`), nem/saflık düzeltmesi, ambalaj malzemesi uzlaştırması (211.125), sapma soruşturması (211.192).

## Girdi değerleri

- I ondalık metin ve > 0 (`0`, `-0` geçersiz). O ≥ 0. Her kayıp ≥ 0. O'nun I'yı aşması geçerlidir (ölçüm hatası; verim %100'ü aşar). Toplamın I'yı aşması geçerlidir (fark negatif olur).
- `loss_columns` JSON dizisidir; öğeleri JSON metni ve birbirinden farklıdır; her biri tabloda vardır.
- `decimals` JSON tam sayısıdır, 0 ≤ decimals ≤ 8 (`2.0`, `"2"`, `true`, `9`, `-1` geçersiz) ve satır olmasa da doğrulanır.

## Hesap (satır başına, kesin kesir; kayan nokta yok, ara yuvarlama yok)

- A = O + L1 + … + Lk (hesaba katılan miktar; k = 0 ise A = O).
- `yield_pct` = O / I × 100.
- `accounted_pct` = A / I × 100.
- `unaccounted` = I − A (pozitif: açıklanamayan kayıp; negatif: fazla ölçüm).
- Yazım: `yield_pct` ve `accounted_pct` `decimals` kesir basamağına `half_up` (tam yarıda sıfırdan uzağa: `89.0625`, `decimals` 3 → `89.063`) yuvarlanır ve her zaman tam `decimals` kesir basamağıyla yazılır (`decimals` 0 ise nokta yazılmaz). `unaccounted` yuvarlanmaz: kesin değer en kısa biçimde yazılır (sondaki kesir sıfırları ve boş kalan nokta atılır: `15.0`→`15`, `0.0875` aynen; üs yok); `-0` hiçbir sütunda yazılmaz (sıfır `0`, `0.00` vb.).
- Yuvarlanmış yüzdelerden ya da `unaccounted`'dan birinin tam kısmı 32 basamağı aşarsa (yuvarlamayla 10^32'ye ulaşma dahil) girdi geçersizdir.

## Çıkış

- Başarı: `{"ok":true,"result":{"table": çıkış tablosu}}`, çıkış 0.
- Çıkış: girdi sütunları kendi sırasıyla ve hücreleri değiştirilmeden, ardından `yield_pct`, `accounted_pct`, `unaccounted`. Satır sayısı ve sırası değişmez. Satırlar bağımsızdır: aynı parti numarası iki kez gelirse ikisi ayrı hesaplanır, birleştirme yok, yinelenme geçersizlik değildir.
- Üç sabit addan biri girdi tablosunda zaten varsa girdi geçersizdir.
- Satırsız tablo: yalnız üç sütun adı eklenir, `rows` boş kalır.

## Ortak kurallar

- Ortak tablo: `{"columns": [ad, ...], "rows": [[metin, ...], ...]}`; en az bir sütun; sütun adları boş olmayan ve birbirinden farklı metinlerdir; her hücre JSON metnidir; her satır başlık genişliğindedir. Ad eşleşmesi birebir dizgi eşitliğidir: kırpma yok, harf duyarlı (`Fire` ile `fire` ayrı addır); yalnız boşluktan oluşan ad (`" "`) geçerlidir ve olduğu gibi eşlenir. Adı geçen sütunlar tabloda vardır.
- Ondalık metin deseni `^-?[0-9]{1,32}(\.[0-9]{1,8})?$` (nokta ayraç; `-0` sıfırdır ve çıkışta `-0` yazılmaz). Adı geçen sayısal sütunlarda boş hücre (`""`, kayıp sütunlarında da; kayıp yoksa `0` yazılır), yalnız boşluklu ya da başı/sonu boşluklu hücre, `+2`, `.5`, `2.`, `2,5`, `1e2` desene uymaz ve geçersizdir.
- Adı geçmeyen sütunların hücreleri (ör. parti no, tarih) denetlenmez (boş olabilir) ve aynen taşınır.
- Yinelenen JSON anahtarı §5.2 gereği `INVALID_JSON`'dur; yinelenen sütun adı geçersizdir.
- Adı geçen sütunlarda kurala uymayan tek bir hücre bütün girdiyi INVALID_INPUT yapar.
- Hata: şemaya ya da bu koşullara uymayan girdi `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2.

## Elle hesaplanmış örnekler

Örnek 1 (iki kayıp sütunu, `decimals` 2):

Girdi: `{"table":{"columns":["parti","girdi_kg","urun_kg","fire_kg","numune_kg"],"rows":[["P-101","1000","952.5","30","2.5"],["P-102","800","790","12.4","0"],["P-103","500","0","0","0"]]},"input_column":"girdi_kg","output_column":"urun_kg","loss_columns":["fire_kg","numune_kg"],"decimals":2}`

Hesap: P-101: A = 952.5 + 30 + 2.5 = 985; verim 952.5/1000 × 100 = 95.25 → `95.25`; 985/1000 × 100 = 98.5 → `98.50`; fark 1000 − 985 = 15 → `15`. P-102: A = 802.4; 790/800 × 100 = 98.75 → `98.75`; 802.4/800 × 100 = 100.3 → `100.30`; fark 800 − 802.4 = −2.4 → `-2.4`. P-103: verim 0 → `0.00`; A = 0 → `0.00`; fark `500`.

Çıktı: `{"ok":true,"result":{"table":{"columns":["parti","girdi_kg","urun_kg","fire_kg","numune_kg","yield_pct","accounted_pct","unaccounted"],"rows":[["P-101","1000","952.5","30","2.5","95.25","98.50","15"],["P-102","800","790","12.4","0","98.75","100.30","-2.4"],["P-103","500","0","0","0","0.00","0.00","500"]]}}}`

Örnek 2 (tek kayıp sütunu, `decimals` 3; devirli ve tam yarı):

Girdi: `{"table":{"columns":["parti","teorik","gercek","kayip"],"rows":[["B1","3","2","0"],["B2","0.8","0.7","0.0125"]]},"input_column":"teorik","output_column":"gercek","loss_columns":["kayip"],"decimals":3}`

Hesap: B1: 2/3 × 100 = 66.666… → `66.667`; A = 2 → `66.667`; fark 3 − 2 = 1 → `1`. B2: 0.7/0.8 × 100 = 87.5 → `87.500`; A = 0.7125; 0.7125/0.8 × 100 = 89.0625 → `89.063` (tam yarı, sıfırdan uzağa); fark 0.8 − 0.7125 = 0.0875 → `0.0875`.

Çıktı: `{"ok":true,"result":{"table":{"columns":["parti","teorik","gercek","kayip","yield_pct","accounted_pct","unaccounted"],"rows":[["B1","3","2","0","66.667","66.667","1"],["B2","0.8","0.7","0.0125","87.500","89.063","0.0875"]]}}}`

Örnek 3 (kayıp listesi boş, `decimals` 0, verim %100 üstü):

Girdi: `{"table":{"columns":["I","O"],"rows":[["7","7.5"]]},"input_column":"I","output_column":"O","loss_columns":[],"decimals":0}`

Hesap: 7.5/7 × 100 = 107.142857… → `107`; A = O → `107`; fark 7 − 7.5 = −0.5 → `-0.5`.

Çıktı: `{"ok":true,"result":{"table":{"columns":["I","O","yield_pct","accounted_pct","unaccounted"],"rows":[["7","7.5","107","107","-0.5"]]}}}`

Örnek 4 (geçersiz): Örnek 1'de bir `girdi_kg` hücresi `"0"`, ya da bir `fire_kg` hücresi `""` ya da `"-1"`, ya da `"loss_columns":["fire_kg","fire_kg"]`, ya da tabloda `yield_pct` adlı sütun varsa çıktı `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2.
