# fabric-requirement 0.1.0 sözleşmesi

Görev: her pastal satırında pastal boyu, kat sayısı, kumaş eni, gramaj ve fire oranından fireli kumaş ihtiyacını metre ve kilogram olarak hesaplar ve iki yeni sütun olarak en sona ekler. Kaynak: tanım gereği serim uzunluğu = pastal boyu × kat sayısı; kumaş kütlesi = uzunluk × en × birim alan kütlesi (gramaj, g/m²; birim alan kütlesi tanımı FED-STD-191A Yöntem 5041, ABD federal standardı, kamu malı). Kod alınmamıştır; yalnız tanım ve formül.

Girdi: `{"table": ortak tablo, "marker_length_column": ad, "plies_column": ad, "width_cm": {"column": ad} | {"constant": ondalık metin}, "gsm": {"column": ad} | {"constant": ondalık metin}, "waste_percent": {"column": ad} | {"constant": ondalık metin}}`; beş alanın hepsi zorunlu, başka alan yok; `width_cm`, `gsm`, `waste_percent` nesnelerinde tam olarak bir alan. Sütun olarak verilen bütün adlar (`marker_length_column`, `plies_column` ve `column` biçimindekiler) birbirinden farklıdır.

- Birimler sabittir, dönüşüm yoktur: pastal boyu metre (m), kat sayısı adet, en santimetre (cm), gramaj g/m², fire yüzde (`3` = %3). Pastal boyu bir katın boyudur; kat başı/sonu payı ayrıca modellenmez (pastal boyuna ya da fireye katılır).
- Değer kuralları: pastal boyu > 0; kat sayısı tam sayı değerli (`50.0` = 50, `50.5` geçersiz) ve ≥ 1; en > 0; gramaj > 0; fire 0 ≤ fire ≤ 100 (`0` ve `100` dahil). `-0` sıfırdır: fire için geçerli (0), diğerleri için geçersizdir.
- Hesap (satır başına, kesin kesir; kayan nokta yok, ara yuvarlama yok):
  - m = pastal boyu × kat sayısı × (1 + fire / 100)
  - kg = m × (en / 100) × gramaj / 1000 (kg, yuvarlanmamış kesin m'den hesaplanır, yazılan m'den değil)
- Yazım: `fabric_m` kesin m'den 2 kesir basamağına, `fabric_kg` kesin kg'den 3 kesir basamağına `half_up` (tam yarıda sıfırdan uzağa: `1.005`→`1.01`, `0.1005`→`0.101`) yuvarlanır ve her zaman tam o kadar kesir basamağıyla yazılır (`320`→`320.00`). Yuvarlanınca sıfır kalırsa `0.00` / `0.000` yazılır; `-0` yazılmaz.
- Çıkış: girdi sütunları kendi sırasıyla ve hücreleri değiştirilmeden (`6.40` yine `6.40`), ardından sabit adlı `fabric_m`, sonra `fabric_kg`. Satır sayısı ve sırası değişmez. `fabric_m` ya da `fabric_kg` adı girdi tablosunda varsa girdi geçersizdir.
- Satırlar bağımsızdır: aynı pastal kodu ya da birebir aynı satır birden çok kez gelirse her biri ayrı hesaplanır, birleştirme ya da toplama yapılmaz (toplam table-group-sum'ın işidir). Gruplama sütunu yoktur.
- Yuvarlanmış sonuçlardan birinin tam kısmı 32 basamağı aşarsa (yuvarlamayla 10^32'ye ulaşma dahil) girdi geçersizdir.
- Sabit (`constant`) değerler satır olmasa da desene ve değer kurallarına uymalıdır. Satırsız tablo: yalnız `fabric_m` ve `fabric_kg` sütun adları eklenir, `rows` boş kalır.
- Ondalık metin deseni `^-?[0-9]{1,32}(\.[0-9]{1,8})?$` (nokta ayraç; `-0` sıfırdır ve çıkışta `-0` yazılmaz). Adı geçen sütunlarda boş hücre (`""`), yalnız boşluklu ya da başı/sonu boşluklu hücre (`" 6.4"`), `+6`, `.5`, `6.`, `6,4`, `1e2` desene uymaz ve geçersizdir. Sabit değer JSON metni olmalıdır (`{"constant": 180}` geçersiz).
- Ortak tablo: `{"columns": [ad, ...], "rows": [[metin, ...], ...]}`; en az bir sütun; sütun adları boş olmayan ve birbirinden farklı metinlerdir; her hücre JSON metnidir; her satır başlık genişliğindedir. Ad eşleşmesi birebir dizgi eşitliğidir: kırpma yok, harf duyarlı (`Kat` ile `kat` farklı adlardır); yalnız boşluktan oluşan ad (`" "`) geçerli bir addır ve olduğu gibi eşlenir. Adı geçen sütunlar tabloda vardır.
- Adı geçmeyen sütunların hücreleri denetlenmez (boş ya da sayı olmayan olabilir) ve aynen taşınır.
- Yinelenen JSON anahtarı §5.2 gereği `INVALID_JSON`'dur; yinelenen sütun adı geçersizdir.
- Başarı: `{"ok":true,"result":{"table": çıkış tablosu}}`, çıkış 0.
- Adı geçen sütunlarda kurala uymayan tek bir hücre bütün girdiyi INVALID_INPUT yapar.
- Hata: şemaya ya da bu koşullara uymayan girdi `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2.

## Elle hesaplanmış örnekler

Örnek 1 (en, gramaj ve fire sabit):

Girdi: `{"table":{"columns":["pastal","boy_m","kat"],"rows":[["P1","6.40","50"]]},"marker_length_column":"boy_m","plies_column":"kat","width_cm":{"constant":"180"},"gsm":{"constant":"160"},"waste_percent":{"constant":"3"}}`

Hesap: 6.40 × 50 = 320 m; 320 × 1.03 = 329.6 → `329.60`. kg = 329.6 × 1.80 × 160 / 1000 = 94.9248 → `94.925`.

Çıktı: `{"ok":true,"result":{"table":{"columns":["pastal","boy_m","kat","fabric_m","fabric_kg"],"rows":[["P1","6.40","50","329.60","94.925"]]}}}`

Örnek 2 (hepsi sütundan; ikinci satırda tam yarı):

Girdi: `{"table":{"columns":["pastal","boy_m","kat","en","gr","fire"],"rows":[["P2","2.375","12","150","200","2.5"],["P3","1.005","1","100","100","0"]]},"marker_length_column":"boy_m","plies_column":"kat","width_cm":{"column":"en"},"gsm":{"column":"gr"},"waste_percent":{"column":"fire"}}`

Hesap: P2: 2.375 × 12 = 28.5; × 1.025 = 29.2125 → `29.21`; kg = 29.2125 × 1.50 × 200 / 1000 = 8.76375 → `8.764`. P3: 1.005 × 1 × 1 = 1.005 → `1.01` (tam yarı, sıfırdan uzağa); kg = 1.005 × 1.00 × 100 / 1000 = 0.1005 → `0.101`.

Çıktı: `{"ok":true,"result":{"table":{"columns":["pastal","boy_m","kat","en","gr","fire","fabric_m","fabric_kg"],"rows":[["P2","2.375","12","150","200","2.5","29.21","8.764"],["P3","1.005","1","100","100","0","1.01","0.101"]]}}}`

Örnek 3 (geçersiz): Örnek 1'de `kat` hücresi `"50.5"` ya da `""` ise, ya da `"waste_percent":{"constant":"100.01"}` ise çıktı `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2.
