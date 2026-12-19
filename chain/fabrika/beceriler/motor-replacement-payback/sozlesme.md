# motor-replacement-payback 0.1.0 sözleşmesi

Görev: her satırda mevcut bir motorun daha verimli bir motorla değiştirilmesi için yıllık enerji tasarrufunu (kWh), yıllık parasal tasarrufu ve basit geri ödeme süresini (yıl) hesaplar ve üç yeni sütun olarak en sona ekler. Diğer sütunlar ve satır sırası değişmez. Kaynak: genel elektrik makinesi verim tanımı (verim η = çıkış gücü / giriş gücü, dolayısıyla şebekeden çekilen güç = çıkış gücü / η); iki motorun aynı mil gücünü aynı yükte ve aynı sürede verdiği kabulüyle tasarruf iki giriş gücünün farkıdır; basit geri ödeme = yatırım / yıllık tasarruf. Belirli bir standarda ya da yayına dayanmaz. Kod alınmamıştır; yalnız tanım ve formül.

**Doğruluk sınırı:** sonuç yalnız verilen değerler kadar doğrudur. Beceri verimin yükle değişimini (verilen verim, verilen yük oranındaki verim kabul edilir), kayma farkı nedeniyle hız/yük değişimini, güç faktörünü, talep (kW) bedelini, tarife dilimlerini, faizi, enflasyonu, bakım giderini ya da hurda değerini modellemez; geri ödeme indirgenmemiş basit geri ödemedir.

Birimler: motor gücü kW (çıkış/mil gücü), yük %, çalışma saati h/yıl, verimler %, birim fiyat para birimi/kWh, yatırım aynı para birimi. Enerji tasarrufu kWh/yıl, parasal tasarruf para birimi/yıl, geri ödeme yıl. Birim ya da para birimi dönüşümü yoktur.

Zincirdeki yeri (uygulama 015-09): `csv-table-read` → `motor-replacement-payback` → `table-xlsx-write`.

Girdi: `{"table": ortak tablo, "power_column": ad, "load_column": ad, "hours_column": ad, "old_efficiency_column": ad, "new_efficiency_column": ad, "price": {"column": ad} | {"constant": ondalık metin}, "investment_column": ad, "energy_output": {"column": ad, "decimals": 0–8 tam sayı}, "money_output": {"column": ad, "decimals": 0–8 tam sayı}, "payback_output": {"column": ad, "decimals": 0–8 tam sayı}}`; on bir alanın hepsi zorunludur; başka alan yok. `price` nesnesinde tam olarak bir alan (`column` ya da `constant`); üç çıkış nesnesinde tam olarak `column` ve `decimals` alanları bulunur, başka alan yok. `null` hiçbir alanda geçerli değildir.

## Parametreler

- Bütün sütun adları boş olmayan JSON metinleridir. Girdi sütunları (`power_column`, `load_column`, `hours_column`, `old_efficiency_column`, `new_efficiency_column`, `investment_column` ve varsa `price.column`) birbirinden farklıdır ve tabloda vardır. Üç çıkış sütunu birbirinden farklıdır ve tabloda yoktur.
- `price.constant` JSON metnidir (JSON sayısı geçersiz), ondalık metin desenine uyar ve ≥ 0'dır; satır olmasa da doğrulanır.
- Üç `decimals` değeri JSON tam sayısıdır, 0 ≤ değer ≤ 8 (`2.0`, `"2"`, `true`, `9`, `-1` geçersiz); satır olmasa da doğrulanır.

## Geçerlilik kuralları (satır başına)

- P (motor çıkış gücü): ondalık metin, P > 0.
- Yük L: ondalık metin, 0 ≤ L ≤ 100 (aşırı yük, %100 üstü, kapsam dışıdır ve geçersizdir).
- Saat h: ondalık metin, 0 ≤ h ≤ 8784 (artık yıl 366 × 24).
- Eski verim η_eski ve yeni verim η_yeni: ondalık metin, 0 < η ≤ 100. η_yeni < η_eski geçerlidir (tasarruf eksi çıkar, aşağıya bakınız).
- Birim fiyat c (sütun ya da sabit): ondalık metin, c ≥ 0.
- Yatırım I: ondalık metin, I ≥ 0.

## Hesap

Kesin kesirle (Fraction ya da hiçbir ara adımı yuvarlamayan eşdeğeri; kayan nokta yok):

- Enerji tasarrufu kWh = P × L/100 × h × (100/η_eski − 100/η_yeni).
- Parasal tasarruf S = kWh × c (yuvarlanmamış kesin kWh'den).
- Geri ödeme = I / S (yuvarlanmamış kesin S'den), yalnız kesin S > 0 ise.
- **Tasarruf 0 ya da eksi ise:** kesin S ≤ 0 olduğunda (η_yeni = η_eski, η_yeni < η_eski, L = 0, h = 0 ya da c = 0) geri ödeme hücresine boş metin `""` yazılır (geri ödeme tanımsızdır; satır geçersiz sayılmaz). Enerji ve parasal tasarruf yine yazılır; eksi olabilirler (yeni motor daha çok tüketir). I = 0 ve S > 0 ise geri ödeme 0'dır.
- Her değer kendi `decimals` kesir basamağına `half_up` ile (tam yarıda sıfırdan uzağa: `3.5625`, 3 basamak → `3.563`; `-0.125`, 2 basamak → `-0.13`) birer kez yuvarlanır ve her zaman tam o sayıda kesir basamağıyla yazılır (basamak 0 ise nokta yazılmaz). Negatif sıfır yazılmaz: sıfıra yuvarlanan küçük eksi değer `0`, `0.00` yazılır; boş geri ödeme kararı yuvarlanmış değere değil kesin S'nin işaretine göre verilir.
- Yuvarlanmış üç değerden herhangi birinin tam kısmı 32 basamağı aşarsa bütün girdi geçersizdir (ör. S çok küçük artı olduğunda geri ödeme).
- Satırlar bağımsızdır; aynı motor kodu birden çok satırda gelirse her biri ayrı hesaplanır; anahtar ya da yinelenme denetimi yoktur.

## Çıkış

- Başarı: `{"ok":true,"result":{"table": çıkış tablosu}}`, çıkış 0.
- Sütunlar: girdi sütunları kendi sırasıyla ve hücreleri değiştirilmeden, ardından `energy_output.column`, `money_output.column`, `payback_output.column`. Satır sayısı ve sırası girdiyle aynıdır.
- Not (zincir): geri ödeme sütunundaki `""` hücreleri sayısal hücre bekleyen bir sonraki beceride (ör. `table-threshold-flag`) geçersiz sayılabilir; `table-xlsx-write` boş hücre olarak yazar.
- Satırsız tablo: yalnız üç yeni sütun adı eklenir, `rows` boş kalır (parametreler yine doğrulanır; adı geçen sütunlar tabloda olmalıdır).

## Ortak kurallar

- Ondalık metin deseni `^-?[0-9]{1,32}(\.[0-9]{1,8})?$` (nokta ayraç; `-0` sıfırdır ve çıkışta `-0` yazılmaz). Boş hücre (`""`), yalnız boşluklu ya da başı/sonu boşluklu hücre, `+75`, `.9`, `90.`, `90,5`, `9e1`, `95%` geçersizdir. Verimler ve yük yüzde sayısı olarak verilir (`95`; `0.95` geçerli ama %0.95 demektir).
- Ortak tablo: `{"columns": [ad, ...], "rows": [[metin, ...], ...]}`; en az bir sütun; sütun adları boş olmayan ve birbirinden farklı metinlerdir; her hücre JSON metnidir; her satır başlık genişliğindedir. Ad eşleşmesi birebir dizgi eşitliğidir: kırpma yok, harf duyarlı; yalnız boşluktan oluşan ad (`" "`) geçerli bir addır ve olduğu gibi eşlenir.
- Adı geçmeyen sütunların hücreleri denetlenmez (boş ya da sayı olmayan olabilir) ve aynen taşınır.
- Yinelenen JSON anahtarı §5.2 gereği `INVALID_JSON`'dur; yinelenen sütun adı geçersizdir.
- Adı geçen sütunlarda kurala uymayan tek bir hücre bütün girdiyi INVALID_INPUT yapar; kısmi sonuç yoktur.
- Hata: şemaya ya da bu koşullara uymayan girdi `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2.
- Belirlenimli: gömülü veri ve kayan nokta yoktur; aynı girdi her işletim sisteminde bayt bayt aynı çıktıyı verir.

## Elle hesaplanmış örnekler

Örnek 1 (fiyat sütundan; enerji 0, para 2, geri ödeme 3 kesir basamağı):

Girdi:
`{"table":{"columns":["motor","P","yuk","saat","eta_eski","eta_yeni","fiyat","yatirim"],"rows":[["M1","75","80","6000","90","95","0.12","9000"],["M2","15","75","4000","88.5","92.4","0.15","1500"],["M3","11","50","3000","91","89.5","0.12","800"]]},"power_column":"P","load_column":"yuk","hours_column":"saat","old_efficiency_column":"eta_eski","new_efficiency_column":"eta_yeni","price":{"column":"fiyat"},"investment_column":"yatirim","energy_output":{"column":"tasarruf_kWh","decimals":0},"money_output":{"column":"tasarruf_para","decimals":2},"payback_output":{"column":"geri_odeme_yil","decimals":3}}`

Hesap:
- M1: 75 × 0.8 × 6000 = 360000; 100/90 − 100/95 = 500/8550 = 10/171; kWh = 360000 × 10/171 = 400000/19 = 21052.6315… → `21053`. S = 400000/19 × 0.12 = 48000/19 = 2526.3157… → `2526.32`. Geri ödeme = 9000 / (48000/19) = 171000/48000 = 3.5625, tam yarı → `3.563` (yuvarlanmış 2526.32'den hesaplansaydı 3.56249… → `3.562` olurdu; bu yanlıştır).
- M2: 15 × 0.75 × 4000 = 45000; 100/88.5 − 100/92.4 = 1.1299435… − 1.0822510… = 0.0476924…; kWh = 9750000/4543 = 2146.1589… → `2146`. S = 2146.1589… × 0.15 = 321.9238… → `321.92`. Geri ödeme = 1500 / 321.9238… = 4543/975 = 4.6594871… → `4.659`.
- M3: η_yeni < η_eski: 11 × 0.5 × 3000 = 16500; 100/91 − 100/89.5 = −0.0184173…; kWh = −4950000/16289 = −303.886… → `-304`. S = −36.4663… → `-36.47`. S ≤ 0 → geri ödeme `""`.

Çıktı:
`{"ok":true,"result":{"table":{"columns":["motor","P","yuk","saat","eta_eski","eta_yeni","fiyat","yatirim","tasarruf_kWh","tasarruf_para","geri_odeme_yil"],"rows":[["M1","75","80","6000","90","95","0.12","9000","21053","2526.32","3.563"],["M2","15","75","4000","88.5","92.4","0.15","1500","2146","321.92","4.659"],["M3","11","50","3000","91","89.5","0.12","800","-304","-36.47",""]]}}}`, çıkış 0.

Örnek 2 (sabit fiyat 0.2; enerji 1, para 2, geri ödeme 1 kesir basamağı; eşit verim, sıfır yatırım, sıfıra yuvarlanan eksi tasarruf; denetlenmeyen boş hücre):

Girdi:
`{"table":{"columns":["kod","kW","L","h","e1","e2","I","not"],"rows":[["A","30","60","5000","93","93","2000",""],["B","5.5","70","2000","80","100","0","x"],["C","22","100","8000","90","94","1000",""],["D","1","1","1","90","89.99999999","50",""]]},"power_column":"kW","load_column":"L","hours_column":"h","old_efficiency_column":"e1","new_efficiency_column":"e2","price":{"constant":"0.2"},"investment_column":"I","energy_output":{"column":"kWh","decimals":1},"money_output":{"column":"para","decimals":2},"payback_output":{"column":"yil","decimals":1}}`

Hesap:
- A: η_eski = η_yeni → kWh = 0 → `0.0`; S = 0 → `0.00`; S ≤ 0 → `""`.
- B: 5.5 × 0.7 × 2000 × (100/80 − 100/100) = 7700 × 0.25 = 1925 → `1925.0`; S = 385 → `385.00`; I = 0, S > 0 → geri ödeme 0 → `0.0`.
- C: 22 × 1 × 8000 × (100/90 − 100/94) = 176000 × 400/8460 = 3520000/423 = 8321.5130… → `8321.5`; S = 1664.3026… → `1664.30`; geri ödeme = 1000/1664.3026… = 0.6008… → `0.6`.
- D: 0.01 × (100/90 − 100/89.99999999) = −1.2345679…×10⁻¹² → `0.0` (`-0.0` yazılmaz); S = −2.469…×10⁻¹³ → `0.00`; kesin S < 0 → `""`.

Çıktı:
`{"ok":true,"result":{"table":{"columns":["kod","kW","L","h","e1","e2","I","not","kWh","para","yil"],"rows":[["A","30","60","5000","93","93","2000","","0.0","0.00",""],["B","5.5","70","2000","80","100","0","x","1925.0","385.00","0.0"],["C","22","100","8000","90","94","1000","","8321.5","1664.30","0.6"],["D","1","1","1","90","89.99999999","50","","0.0","0.00",""]]}}}`, çıkış 0.

Örnek 3 (satırsız): Örnek 1'de `"rows":[]` → `{"ok":true,"result":{"table":{"columns":["motor","P","yuk","saat","eta_eski","eta_yeni","fiyat","yatirim","tasarruf_kWh","tasarruf_para","geri_odeme_yil"],"rows":[]}}}`, çıkış 0.

Örnek 4 (geçersiz; her biri `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2). Örnek 1'den tek değişiklikle:
- M1 satırında `P` `"0"`; `yuk` `"110"`; `saat` `"9000"`; `eta_eski` `"0"`; `eta_yeni` `"101"`; `fiyat` `"-0.1"`; `yatirim` `"-1"`; herhangi bir adı geçen hücre `""` ya da `"0,12"`.
- `"price":{"constant":0.12}` (JSON sayısı); `"price":{"column":"fiyat","constant":"0.12"}`; `"price":{"column":"yok"}`.
- `"money_output":{"column":"tasarruf_kWh","decimals":2}` (çıkış adları aynı); `"payback_output":{"column":"motor","decimals":3}` (tabloda var); `"energy_output":{"column":"tasarruf_kWh"}` (`decimals` yok); `"new_efficiency_column":"eta_eski"` (eski verim sütunuyla aynı).
