# fifo-cost-layers 0.1.0 sözleşmesi

Görev: stok hareketleri tablosundan, her ürün için giriş katmanlarını FIFO (ilk giren ilk çıkar) ile tüketerek çıkışların maliyetini ve kalan stok miktarını ve değerini hesaplar. Kaynak: ABD IRS Publication 538 (Accounting Periods and Methods), "Inventories" bölümündeki FIFO tanımı (ABD hükümeti belgesi, kamu malı): ilk alınan kalemlerin ilk satıldığı varsayılır, dönem sonu stok en son alınan kalemlerin maliyetiyle eşleşir. Tanım kendi sözlerimizle yazılmıştır; telifli muhasebe standardı (IFRS/IAS) metni ya da ders kitabı tablosu kullanılmaz.

Girdi: `{"table": ortak tablo, "item_column": ad, "type_column": ad, "quantity_column": ad, "unit_cost_column": ad, "decimals": 0–8 tam sayı}`; hepsi zorunlu; başka alan yok; dört sütun adı birbirinden farklıdır.

- Ortak tablo `{"columns": [ad, ...], "rows": [[metin, ...], ...]}`: sütun adları boş olmayan, birbirinden farklı dizgilerdir; her hücre JSON dizgisidir; her satır başlık genişliğindedir. Adı geçen dört sütun tabloda vardır.
- Adlar birebir dizgi eşitliğiyle eşleşir: harf duyarlıdır, boşluk kırpılmaz; yalnız boşluktan oluşan ad (`" "`) geçerli bir addır ve birebir eşleşir; boş ad (`""`) geçersizdir.
- `decimals` JSON tam sayısıdır, 0 ≤ `decimals` ≤ 8 (`2.0`, `"2"`, `true` geçersiz); ad ve `decimals` kuralları satır olmasa da doğrulanır.
- Bir satır = bir hareket.
- Ürün hücresi: boş olmayan dizgi (`""` geçersiz). Ürünler birebir dizgi eşitliğiyle ayrılır: `A` ve `a` ayrı ürünlerdir, `"A "` ile `"A"` ayrı ürünlerdir, yalnız boşluklu ürün adı geçerli bir üründür. Aynı ürünün birden çok satırı olağandır (yinelenen ürün bir hata değil, aynı ürünün sonraki hareketidir).
- Tür hücresi: tam olarak `IN` ya da `OUT` (harf duyarlı; `in`, `Out`, `" IN"`, `""` geçersiz).
- Miktar hücresi: ondalık metin ve > 0. Sıfır (`0`, `0.0`, `-0`) ve negatif miktar geçersizdir.
- Birim maliyet hücresi: `IN` satırında ondalık metin ve ≥ 0 (sıfır maliyetli giriş geçerlidir; `-0` sıfırdır); `IN` satırında boş hücre geçersizdir. `OUT` satırında tam olarak boş dizgi `""` olmalıdır; `"0"` dahil başka her değer geçersizdir.
- Ondalık metin deseni `^-?[0-9]{1,32}(\.[0-9]{1,8})?$`: nokta ayraçtır; virgül, baştaki `+`, üs gösterimi, baş/son boşluk geçersizdir; baştaki sıfırlar geçerlidir.
- Adı geçmeyen sütunlar denetlenmez ve çıktıya taşınmaz.
- Kurala uymayan tek bir hücre ya da hareket bütün girdiyi INVALID_INPUT yapar.

Hesap (ara hesap kesin, `Fraction` ya da eşdeğer kesin kesir; kayan nokta yok):

- Hareketler tablodaki satır sırasıyla, her ürün için ayrı işlenir. Tarih sütunu yoktur; sıralama zincirde önceki adımın (ör. table-sort-rows) işidir.
- Her ürünün, en eskiden en yeniye sıralı bir katman kuyruğu vardır; başlangıçta boştur.
- `IN` (q, c): kuyruğun sonuna (q, c) katmanı eklenir. Aynı birim maliyetli ardışık girişler de ayrı katmandır (sonucu değiştirmez).
- `OUT` (q): q, kuyruğun başındaki (en eski) katmandan başlayarak tüketilir; bir katmandan alınan miktar min(kalan çıkış, katman miktarı)'dır ve maliyete miktar × katmanın birim maliyeti eklenir; biten katman kuyruktan çıkar. q o anda ürünün kalan toplam miktarından büyükse girdi geçersizdir; eşitse geçerlidir ve kalan 0 olur.
- Bu nedenle bir ürünün ilk hareketi `OUT` ise (yalnız `OUT`'u olan ürün dahil) girdi geçersizdir; sonradan gelecek bir `IN` önceki bir `OUT`'u karşılamaz.
- Ürün başına kesin değerler: `in_quantity` = Σ `IN` miktarı; `out_quantity` = Σ `OUT` miktarı; `out_cost` = çıkışlarda tüketilen katman miktarları × birim maliyetlerin toplamı (satılan malın maliyeti); `remaining_quantity` = kuyrukta kalan miktarların toplamı; `remaining_value` = kuyrukta kalan katmanların miktar × birim maliyet toplamı.
- Kesin değerlerde `remaining_quantity` = `in_quantity` − `out_quantity` ve `out_cost` + `remaining_value` = Σ(`IN` miktarı × birim maliyet) sağlanır; beş sütun her biri kendi kesin değerinden ayrı ayrı yuvarlandığından bu eşitlikler yuvarlanmış metinlerde tutmayabilir.
- Yuvarlama yalnız son adımda: beş değer kesin değerlerinden `decimals` kesir basamağına `half_up` (tam yarıda sıfırdan uzağa) ile yuvarlanır; ara adımlar (katman başına maliyet, her `OUT`'un maliyeti) yuvarlanmaz. Yazım her zaman tam `decimals` kesir basamağıyla (`decimals` 0 ise nokta yazılmaz); negatif sıfır yazılmaz (kalan yoksa `0.00`). Bütün değerler ≥ 0'dır.
- Yuvarlanmış herhangi bir değerin tam kısmı 32 basamağı aşarsa girdi INVALID_INPUT'tur.
- Kapsam dışı: ağırlıklı (hareketli) ortalama maliyet, LIFO, özel tanımlama, tarih ya da saate göre sıralama, iadeler ve negatif miktarlar, maliyet ya da piyasa değerinden düşük olanla değerleme, birim ve para birimi dönüşümü. FIFO'da sürekli ve dönemsel kayıt aynı sonucu verdiğinden ayrım yapılmaz.

Çıkış: `{"ok":true,"result":{"table":{"columns":[...],"rows":[...]}}}`; yeni tablodur, girdi sütunları taşınmaz.

- Sütunlar (sabit adlar, bu sırayla): `item`, `in_quantity`, `out_quantity`, `out_cost`, `remaining_quantity`, `remaining_value`. Sabit adların girdi tablosunda bulunması sorun değildir. `item` hücresine ürün değeri birebir yazılır.
- Ürün başına bir satır; ürünler tabloda ilk geçtikleri sıraya göre.
- Satırsız tablo: yalnız başlıklı satırsız çıktı `{"ok":true,"result":{"table":{"columns":["item","in_quantity","out_quantity","out_cost","remaining_quantity","remaining_value"],"rows":[]}}}`.
- Satır sayısı için ayrı bir üst sınır yoktur; sınırı 65.536 baytlık girdi sınırı belirler (aşan girdi INPUT_TOO_LARGE, çıkış 2). Katman sayısı `IN` satır sayısını aşamaz.
- Hata: şemaya ya da bu koşullara uymayan girdi `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2. Yinelenen JSON anahtarı INVALID_JSON'dur (standart §5.2).

Örnek 1 (elle hesaplı, `decimals` 2):

Girdi:
```json
{"table":{"columns":["sku","move","qty","cost","note"],"rows":[["A","IN","100","10","x"],["A","IN","50","12",""],["B","IN","20","5.5",""],["A","OUT","120","",""],["B","OUT","5","",""],["A","IN","30","11",""],["A","OUT","40","",""]]},"item_column":"sku","type_column":"move","quantity_column":"qty","unit_cost_column":"cost","decimals":2}
```

- A: katmanlar [100@10, 50@12]. OUT 120 = 100×10 + 20×12 = 1000 + 240 = 1240; kalan [30@12]. IN 30@11 → [30@12, 30@11]. OUT 40 = 30×12 + 10×11 = 360 + 110 = 470; kalan [20@11]. `in_quantity` 180, `out_quantity` 160, `out_cost` 1710, `remaining_quantity` 20, `remaining_value` 220 (denetim: 1000 + 600 + 330 = 1930 = 1710 + 220).
- B: [20@5.5]. OUT 5 = 27.5; kalan [15@5.5] = 82.5.
- `note` sütunu denetlenmez ve taşınmaz.

Çıktı:
```json
{"ok":true,"result":{"table":{"columns":["item","in_quantity","out_quantity","out_cost","remaining_quantity","remaining_value"],"rows":[["A","180.00","160.00","1710.00","20.00","220.00"],["B","20.00","5.00","27.50","15.00","82.50"]]}}}
```

Örnek 2 (elle hesaplı, `decimals` 2; yuvarlamanın yalnız son adımda yapıldığını gösterir):

Girdi:
```json
{"table":{"columns":["i","t","q","c"],"rows":[["D","IN","6","0.335"],["D","OUT","3",""],["D","OUT","3",""]]},"item_column":"i","type_column":"t","quantity_column":"q","unit_cost_column":"c","decimals":2}
```

- Her `OUT` kesin 3 × 0.335 = 1.005; `out_cost` kesin 2.01 → `2.01`. (Her çıkış ayrı yuvarlansaydı 1.01 + 1.01 = 2.02 olurdu; bu yanlıştır.) Kalan 0 → `0.00`.

Çıktı:
```json
{"ok":true,"result":{"table":{"columns":["item","in_quantity","out_quantity","out_cost","remaining_quantity","remaining_value"],"rows":[["D","6.00","6.00","2.01","0.00","0.00"]]}}}
```

Örnek 3 (geçersiz girdiler; her biri tek başına `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2): Örnek 2'de ilk satır `["D","OUT","1",""]` olarak eklenirse (stoktan önce çıkış); ikinci `OUT` miktarı `"3.00000001"` (kalandan fazla); `t` hücresi `"out"`; bir `OUT` satırında `c` `"0"`; `IN` satırında `c` `""`; `q` `"0"`; `i` hücresi `""`; `item_column` ile `type_column` aynı ad; `decimals` `-1`.
