# hs-code-validate 0.1.0 sözleşmesi

Görev: her satırda GTİP/HS kodu hücresinin hane biçimini, izinli hane uzunluğunu ve fasıl (ilk iki hane) ile istekte verilen bölüm-fasıl aralıklarını denetler ve sonucu beş yeni sütun olarak en sona ekler. Kaynak: Armonize Sistem tabanlı tarife kodlarının genel yapısı (ilk iki hane fasıl, ilk altı hane uluslararası ortak, sonraki haneler ulusal ayrıntı; fasıllar bölümler altında toplanır; bazı fasıl numaraları kullanılmaz); kamu malı karşılığı ABD Uluslararası Ticaret Komisyonu'nun (USITC) yayımladığı Harmonized Tariff Schedule of the United States genel notları ve fasıl düzeni (ör. ayrılmış/kullanılmayan fasıl kavramı). Gerçek bölüm-fasıl tablosu, kullanılmayan fasıllar ve izinli uzunluklar kodda yoktur, istekte verilir; WCO nomanklatürü, açıklama notları ve Gümrük Tarife Cetveli'nden metin ya da tablo alınmamıştır.

Girdi: `{"table": ortak tablo, "code_column": ad, "allowed_lengths": [tam sayı, ...], "sections": [{"section": metin, "from": "NN", "to": "NN"}, ...], "reserved_chapters": ["NN", ...], "digits_column": ad, "chapter_column": ad, "section_column": ad, "valid_column": ad, "reason_column": ad}`; bütün alanlar zorunludur (`reserved_chapters` boş dizi olabilir); başka alan yok.

Kapsam ve sınır:

- Beceri yalnız biçim ve verilen tabloya göre aralık denetimi yapar. Kodun tarife cetvelinde gerçekten bulunup bulunmadığı, sınıflandırmanın doğruluğu, eşya tanımı/açıklama metinleri ve vergi oranları kapsam dışıdır. Tarife sınıflandırma kararı, vergi ya da hukuki görüş vermez.
- Geçersiz kod satır hatası değildir (veri doğrulamasıdır): satır `valid` = `"false"` ve bir `reason` ile yazılır. INVALID_INPUT yalnız isteğin ya da tablonun bu sözleşmeye uymamasıdır.

İstek alanları:

- `allowed_lengths`: 1–6 öğe; her öğe JSON tam sayısı (`8.0`, `"8"`, `true` geçersiz), çift, 2 ≤ n ≤ 12; öğeler birbirinden farklı. Sıra önemsizdir (ör. `[6, 8, 10, 12]`).
- `sections`: 1–30 öğe; her öğe tam olarak `section`, `from`, `to` anahtarlı nesne. `section` boş olmayan ve yalnız boşluk karakterlerinden (Python `str.isspace()` anlamında) oluşmayan metindir, çıktıya birebir yazılır; aynı `section` metni birden çok aralıkta kullanılabilir. `from` ve `to` tam iki ASCII rakamlı metin, `"01"`–`"99"` (`"00"`, `"1"`, `"100"`, JSON sayısı geçersiz); `from` ≤ `to` (iki haneli metinde sayısal ve sözlük sırası aynıdır). Aralıklar iki uç dahil kapalıdır ve çakışmaz (hiçbir fasıl iki aralıkta birden bulunamaz; bitişik aralıklar, ör. `"01"`–`"05"` ve `"06"`–`"14"`, serbesttir). Liste sırası önemsizdir; aralıklar arasında boşluk bırakılabilir.
- `reserved_chapters`: 0–20 öğe; her öğe `"01"`–`"99"` iki ASCII rakamlı metin; öğeler birbirinden farklı. Kullanılmayan fasıl bir bölüm aralığının içinde olabilir.
- Bütün istek alanları satır olmasa da doğrulanır.

Sütun kuralları:

- Bir satır = bir kalem. Satır sayısı ve sırası değişmez; girdi sütunları ve hücreleri aynen korunur; yeni sütunlar `digits_column`, `chapter_column`, `section_column`, `valid_column`, `reason_column` bu sırayla en sona eklenir.
- Ortak tablo kuralı: sütun adları boş olmayan, birbirinden farklı metinlerdir; her satır başlık genişliğindedir; her hücre JSON metnidir (sayı, `null`, mantıksal değer, dizi ya da nesne hücre geçersizdir; bu tür kuralı bütün sütunlara uygulanır).
- İstekteki bütün sütun adı alanları JSON metnidir; boş ya da yalnız boşluk karakterlerinden oluşan ad geçersizdir. Adlar birebir, harf duyarlı karşılaştırılır, kırpılmaz.
- `code_column` tabloda vardır. Beş yeni sütun adı tabloda yoktur ve birbirinden farklıdır.
- `code_column` dışındaki sütunlar denetlenmez. Aynı kodun birden çok satırda bulunması serbesttir; her satır ayrı değerlendirilir.
- Satırsız tablo: beş sütun adı eklenir, `rows` boş kalır.

Hücre biçimi ve denetim (her satır için, sırayla; ilk tutan kural sonucu belirler):

1. Biçim: hücre `^[0-9]+([. ][0-9]+)*$` desenine tam uymalıdır: bir ya da daha çok ASCII rakamdan oluşan gruplar, gruplar arasında tek nokta (`.`) ya da tek boşluk (U+0020); bir hücrede nokta ve boşluk karışık kullanılabilir; grup uzunlukları serbesttir. Boş hücre, baştaki/sondaki ayıraç ya da boşluk, art arda iki ayıraç, sekme, satır sonu (sondaki tek `\n` dahil), tire, harf ve ASCII dışı rakamlar (ör. Arap-Hint ya da tam genişlikli rakamlar) biçim bozukluğudur → `reason` `"format"`.
2. Uzunluk: ayıraçlar atılınca kalan rakam dizisi (`digits`) uzunluğu `allowed_lengths` içinde değilse → `"length"`.
3. Kullanılmayan fasıl: fasıl (`digits`'in ilk iki hanesi) `reserved_chapters` içindeyse → `"reserved"` (fasıl hiçbir aralıkta olmasa da bu kural önce gelir).
4. Fasıl: fasıl hiçbir bölüm aralığında değilse (`"00"` dahil) → `"chapter"`.
5. Geçerli: `reason` `""`.

Yazılan değerler:

- `digits_column`: biçim geçerliyse ayıraçsız rakam dizisi (baştaki sıfırlar korunur, sayıya çevrilmez); biçim bozuksa `""`.
- `chapter_column`: biçim geçerli ve `digits` en az iki haneliyse ilk iki hane; değilse `""` (ör. tek haneli `"8"`).
- `section_column`: `chapter_column` boş değil ve bir aralığın içindeyse o aralığın `section` metni (gerekçe `"length"` ya da `"reserved"` olsa da yazılır); değilse `""`.
- `valid_column`: gerekçe `""` ise `"true"`, değilse `"false"` (küçük harf).
- `reason_column`: `""`, `"format"`, `"length"`, `"reserved"`, `"chapter"` değerlerinden biri (küçük harf).
- Hesap yalnız metin işlemidir; sayı dönüşümü ve kayan nokta yoktur. Sonuç her işletim sisteminde bayt bayt aynıdır.

Çıkış: `{"ok":true,"result":{"table":{"columns":[girdi sütunları..., digits_column, chapter_column, section_column, valid_column, reason_column],"rows":[...]}}}`; satırlar girdi sırasıyla.

Hata: şemaya ya da bu koşullara uymayan girdi `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2.

## Elle hesaplanmış örnekler

Örneklerdeki bölüm adları ve aralıklar uydurmadır; gerçek tarife tablosu değildir.

Ortak istek alanları (iki örnekte aynı): `"allowed_lengths":[6,8,10,12]`, `"sections":[{"section":"Grup-1","from":"01","to":"24"},{"section":"Grup-2","from":"25","to":"83"},{"section":"Grup-3","from":"84","to":"89"}]`, `"reserved_chapters":["77"]`, `"digits_column":"hane"`, `"chapter_column":"fasil"`, `"section_column":"bolum"`, `"valid_column":"gecerli"`, `"reason_column":"neden"`.

Örnek 1 (geçerli kodlar, ayıraç biçimleri):

Girdi: `{"table":{"columns":["kalem","gtip"],"rows":[["1","8471.30.00.00"],["2","847130"],["3","8471 30 00"],["4","0101.21"]]},"code_column":"gtip","allowed_lengths":[6,8,10,12],"sections":[{"section":"Grup-1","from":"01","to":"24"},{"section":"Grup-2","from":"25","to":"83"},{"section":"Grup-3","from":"84","to":"89"}],"reserved_chapters":["77"],"digits_column":"hane","chapter_column":"fasil","section_column":"bolum","valid_column":"gecerli","reason_column":"neden"}`

- `8471.30.00.00` → rakamlar `8471300000` (10 hane, izinli); fasıl `84`, kullanılmayan değil, 84–89 aralığında → `Grup-3`, geçerli.
- `847130` → 6 hane; fasıl `84` → `Grup-3`, geçerli.
- `8471 30 00` → `84713000` (8 hane); `Grup-3`, geçerli.
- `0101.21` → `010121` (6 hane, baştaki sıfır korunur); fasıl `01`, 01–24 → `Grup-1`, geçerli.

Çıktı: `{"ok":true,"result":{"table":{"columns":["kalem","gtip","hane","fasil","bolum","gecerli","neden"],"rows":[["1","8471.30.00.00","8471300000","84","Grup-3","true",""],["2","847130","847130","84","Grup-3","true",""],["3","8471 30 00","84713000","84","Grup-3","true",""],["4","0101.21","010121","01","Grup-1","true",""]]}}}`

Örnek 2 (her gerekçe):

Girdi: `{"table":{"columns":["kalem","gtip"],"rows":[["5","8471..30"],["6"," 847130"],["7","84713"],["8","8"],["9","7701.10"],["10","9503.00"],["11",""]]},"code_column":"gtip","allowed_lengths":[6,8,10,12],"sections":[{"section":"Grup-1","from":"01","to":"24"},{"section":"Grup-2","from":"25","to":"83"},{"section":"Grup-3","from":"84","to":"89"}],"reserved_chapters":["77"],"digits_column":"hane","chapter_column":"fasil","section_column":"bolum","valid_column":"gecerli","reason_column":"neden"}`

- `8471..30` → art arda iki nokta → `format`; hane, fasıl, bölüm `""`.
- ` 847130` (baştaki boşluk) → `format`.
- `84713` → 5 hane izinli değil → `length`; fasıl `84`, bölüm `Grup-3` yazılır.
- `8` → 1 hane → `length`; fasıl `""` (iki haneden kısa), bölüm `""`.
- `7701.10` → `770110` (6 hane); fasıl `77` kullanılmayan → `reserved`; 77, 25–83 içinde olduğundan bölüm `Grup-2` yazılır.
- `9503.00` → `950300`; fasıl `95` hiçbir aralıkta değil → `chapter`, bölüm `""`.
- `""` → `format`.

Çıktı: `{"ok":true,"result":{"table":{"columns":["kalem","gtip","hane","fasil","bolum","gecerli","neden"],"rows":[["5","8471..30","","","","false","format"],["6"," 847130","","","","false","format"],["7","84713","84713","84","Grup-3","false","length"],["8","8","8","","","false","length"],["9","7701.10","770110","77","Grup-2","false","reserved"],["10","9503.00","950300","95","","false","chapter"],["11","","","","","false","format"]]}}}`

Örnek 3 (satırsız tablo; aynı istek alanları, `"table":{"columns":["kalem","gtip"],"rows":[]}`):

Çıktı: `{"ok":true,"result":{"table":{"columns":["kalem","gtip","hane","fasil","bolum","gecerli","neden"],"rows":[]}}}`

Geçersiz örnekler (hepsi INVALID_INPUT, çıkış 2): `allowed_lengths` `[]`, `[7]`, `[14]`, `[0]`, `[6,6]`, `[8.0]` ya da yedi öğe; `sections` `[]`, 31 öğe, `from` `"00"`, `"1"` ya da JSON sayısı `1`, `from` `"10"` > `to` `"05"`, çakışan `"01"`–`"10"` ile `"10"`–`"20"`, `section` `""` ya da `" "`, fazladan anahtar (ör. `"title"`); `reserved_chapters` `["77","77"]`, `["7"]`, `["00"]` ya da 21 öğe; `code_column` tabloda yok; yeni sütun adı tabloda var ya da iki yeni ad aynı; `reserved_chapters` alanı eksik; satırın bir hücresi JSON sayısı (adı geçmeyen sütunda bile).
