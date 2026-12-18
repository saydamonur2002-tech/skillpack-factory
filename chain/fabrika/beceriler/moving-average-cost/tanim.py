from fabrika.sema import SUTUN_ADI, TABLO, TABLO_SONUC

AD = "moving-average-cost"
SURUM = "0.1.0"
GOMULU = ["tablo.py"]
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Track per-item moving weighted average unit cost, remaining quantity and realized profit over an ordered "
            "in/out movements table, exactly, and append them as three new columns of the shared table.")
GOVDE = (
    "Satır sırası zaman olan giriş-çıkış hareketlerinden, kalem başına hareketli ağırlıklı ortalama birim maliyeti, "
    "kalan miktarı ve çıkış satırlarında gerçekleşen kârı hesaplar ve üç yeni sütun olarak en sona ekler. Kaynak: "
    "genel maliyet muhasebesi aritmetiği; FASAB SFFAS 3 \"Accounting for Inventory and Related Property\" (ABD "
    "hükümeti eseri, kamu malı) hareketli ortalamayı kabul edilen yöntemler arasında sayar. Tanımlar kendi "
    "sözlerimizle yazılmıştır.\n\n"
    "Girdi: `table`, `item_column`, `side_column`, `in_label`, `out_label`, `quantity_column`, `price_column`, "
    "`avg_cost_column`, `balance_qty_column`, `realized_pnl_column` ve `decimals` (0–8 JSON tam sayısı; `2.0`, "
    "`\"2\"`, `true`, `-1`, `9` geçersiz); on bir alan da zorunludur, başka alan yok. Adlar ve etiketler birebir "
    "dizgi eşitliğiyle karşılaştırılır (harf duyarlı, kırpma yok; yalnız boşluktan oluşan ad sıradan bir addır).\n\n"
    "- Bir satır = bir hareket; satır sırası zaman sırasıdır, sıralama yapılmaz. Kalemler birbirinden bağımsız "
    "izlenir; aynı kalemin satırları ardışık olmak zorunda değildir.\n"
    "- Kalem hücresi boş olmayan metindir (`\"\"` geçersiz; `\" \"` ayrı ve geçerli bir kalemdir); biçimi "
    "denetlenmez.\n"
    "- `in_label` ve `out_label` boş olmayan, birbirinden farklı metinlerdir (satır olmasa da). Tür hücresi "
    "bunlardan birine birebir eşit olmalıdır.\n"
    "- Miktar ondalık metin ve > 0 (`0`, `-0`, negatif geçersiz); fiyat ondalık metin ve ≥ 0 (`-0` sıfırdır). "
    "Ondalık metin deseni `^-?[0-9]{1,32}(\\.[0-9]{1,8})?$` (nokta ayraç; baştaki sıfırlar kabul edilir).\n"
    "- Kalemin ilk satırından önce Q = 0, C = 0. Giriş (q, p): C ← (Q × C + q × p) / (Q + q), Q ← Q + q, kâr 0. "
    "Çıkış (q, p): q ≤ Q olmalıdır, değilse bütün girdi geçersizdir (açığa satış yok); kâr = (p − C) × q, Q ← Q − "
    "q; C değişmez, yalnız yeni Q = 0 ise C ← 0. Kâr negatif olabilir.\n"
    "- Q, C ve kâr kesin kesirle satırdan satıra zincirlenir; yalnız yazılan değerler `decimals` basamağına "
    "`half_up` (tam yarıda sıfırdan uzağa) ile yuvarlanır ve tam `decimals` kesir basamağıyla yazılır (`decimals` 0 "
    "ise nokta yok; `-0` yazılmaz). Yazılan bir değerin tam kısmı 32 basamağı aşarsa girdi geçersizdir; ara kesin "
    "değerlerde sınır yoktur.\n"
    "- Çıkış: girdi sütunları aynı sırayla, sonra `avg_cost_column`, `balance_qty_column`, `realized_pnl_column` "
    "(hareketten sonraki C, Q ve satırın kârı); girdi hücreleri değişmeden kopyalanır. Satırsız tablo: yalnız üç "
    "sütun adı eklenir.\n\n"
    "Önkoşullar: dört girdi sütunu birbirinden farklıdır ve tabloda vardır; üç yeni sütun adı tabloda yoktur ve "
    "birbirinden farklıdır; her satır başlık genişliğindedir. Adı geçmeyen sütunlar denetlenmez. Kurala uymayan tek "
    "bir hücre ya da tek bir açığa satış bütün girdiyi INVALID_INPUT yapar. Kapsam dışı: FIFO/LIFO, komisyon, vergi, "
    "kur farkı, dönem kapanışı.")
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False,
    "required": ["table", "item_column", "side_column", "in_label", "out_label", "quantity_column", "price_column",
                 "avg_cost_column", "balance_qty_column", "realized_pnl_column", "decimals"],
    "description": ("Hareket tablosu; kalem, tür, miktar ve fiyat sütunlarının adları; giriş ve çıkış etiketleri; "
                    "üç yeni sütunun adları ve kesir basamağı."),
    "properties": {
        "table": TABLO, "item_column": SUTUN_ADI, "side_column": SUTUN_ADI,
        "in_label": {"type": "string", "minLength": 1}, "out_label": {"type": "string", "minLength": 1},
        "quantity_column": SUTUN_ADI, "price_column": SUTUN_ADI, "avg_cost_column": SUTUN_ADI,
        "balance_qty_column": SUTUN_ADI, "realized_pnl_column": SUTUN_ADI,
        "decimals": {"type": "integer", "minimum": 0, "maximum": 8},
    },
}
SONUC_SEMASI = TABLO_SONUC
BOLUMLER = ["in-only", "interleaved-items", "single-item-mixed"]
SINIRLAR = ["decimals-range", "fraction-digits-max", "integer-digits-max", "no-rows", "positive-quantity",
            "stock-limit", "zero-price"]
UCLAR = ["column-name-forms", "deferred-rounding", "duplicate-rows", "equal-decimal-forms", "exact-item-equality",
         "exact-label-equality", "half-up-tie", "negative-zero", "restart-after-empty", "unnamed-columns-copied"]
KAPSAM = {
    "interleaved-items": "Sözleşme örneği 1: USD ve EUR hareketleri araya karışık; EUR kârı kesin ortalamayla 23.00.",
    "single-item-mixed": "Tek kalem, giriş-çıkış karışık, 4 kesir basamağı; zararlı ve kârlı çıkış, devirli "
                         "kesirli ortalamalar.",
    "in-only": "Yalnız girişler, iki kalem: kâr hep 0, ortalama ağırlıklı.",
    "decimals-range": "`decimals` 0 (noktasız yazım) ve 8 geçerli; 9 (satırsız tabloda), -1 ve `\"2\"` "
                      "INVALID_INPUT.",
    "fraction-digits-max": "8 kesir basamaklı miktar ve fiyat geçerli; 9 kesir basamaklı fiyat INVALID_INPUT.",
    "integer-digits-max": "32 basamaklı yazılı ortalama, kalan ve ± kâr geçerli (ara çarpım 64 basamak olsa da); "
                          "toplamla kalan 10^32, kârda -2N ve yuvarlamayla ortalama 10^32 INVALID_INPUT.",
    "no-rows": "Satırsız tablo: yalnız üç sütun adı eklenir; aynı etiketler ya da tabloda var olan yeni sütun adı "
               "satırsızken de INVALID_INPUT.",
    "positive-quantity": "En küçük miktar `0.00000001` geçerli; `0` ve `-0` INVALID_INPUT.",
    "stock-limit": "Kalana eşit çıkış geçerli (kalan 0, ortalama 0); yazılı kalanı `0.00` olan ama kesin kalanı 0 "
                   "olmayan kalem ortalamasını korur; `0.00000001` fazla çıkış ve tablonun ilk satırının çıkış olması "
                   "INVALID_INPUT.",
    "zero-price": "Fiyat `0` ve `-0` girişte ve çıkışta geçerli; `-0.00000001` INVALID_INPUT.",
    "deferred-rounding": "Ortalama kesin kesirle zincirlenir: yuvarlanmış ortalamayla zincirlense 4. satır 1.02 "
                         "olurdu, kesin hesapta 1.01.",
    "restart-after-empty": "Sözleşme örneği 2: kalan 0 olunca ortalama 0; sonraki giriş eski ortalamayı taşımaz.",
    "half-up-tie": "Ortalamada, kalanda ve ± kârda tam yarı sıfırdan uzağa (2.125 → 2.13, -0.005 → -0.01); yarıya "
                   "yakın 2.12499999 → 2.12.",
    "negative-zero": "Sıfıra yuvarlanan negatif kâr ve `-0` fiyat `0.00` yazılır, `-0.00` değil.",
    "exact-item-equality": "`USD`, `usd`, `\" USD\"` ve `\" \"` ayrı kalemlerdir; birinin stoku öbürünün çıkışını "
                           "karşılamaz.",
    "exact-label-equality": "`al` ve `AL` birbirinden farklı geçerli etiketlerdir; `\"al \"` hücresi hiçbir etikete "
                            "eşit değildir.",
    "duplicate-rows": "Aynı iki giriş ve aynı iki çıkış ayrı hareketlerdir, sırayla uygulanır.",
    "equal-decimal-forms": "`007`, `03.0`, `010.50`, `00.000`, `-0.0` sayısal değerleriyle hesaplanır; hücreler "
                           "olduğu gibi kalır.",
    "unnamed-columns-copied": "Adı geçmeyen sütunlardaki `\"\"`, `1e5`, `abc`, `1,5` denetlenmez ve olduğu gibi "
                              "kopyalanır; sütun sırası korunur.",
    "column-name-forms": "Yalnız boşluktan oluşan sütun adı, yalnız harf büyüklüğüyle ayrılan `Q`/`q` ve sondaki "
                         "boşlukla ayrılan `Q ` adları.",
}
ORNEK_GECERLI = "interleaved-items"
ORNEK_GECERSIZ = "stock-over"
OGRETI = ("Her kalemin kalan miktarı ve ortalama birim maliyeti ayrı izlenir: giriş, ortalamayı eski ve yeni değerin "
          "miktarla ağırlıklı ortalamasına taşır; çıkış ortalamayı değiştirmez, kârı (satış fiyatı − ortalama) × "
          "miktar olarak yazar ve stok sıfırlanınca ortalama 0 olur. Hesap kesin kesirle zincirlenir, yalnız yazılan "
          "değerler yuvarlanır. Stoktan büyük tek bir çıkış bütün girdiyi geçersiz kılar.")
KAYNAK = ("Hareketli ortalama tanımı: FASAB SFFAS 3 \"Accounting for Inventory and Related Property\" (ABD hükümeti "
          "eseri, kamu malı), tarihî maliyet yöntemleri arasında hareketli ortalama. Beklenen sonuçlar beceri "
          "koşusundan önce elle, satır satır hesaplandı; yalnız aritmetik denetimi için ayrıca `fractions.Fraction` "
          "ile kesin ortalama, kalan ve kâr karşılaştırıldı (beceri kodu değil). Ortak `fabrika/tablo.py` gömülü.")

N = "9" * 32

BEKLENEN_MD = """# Önceden belirlenmiş beklenen sonuçlar

Elle hesaplandı: her kalem için Q (kalan) ve C (ortalama) satır satır kesin kesirle yürütüldü. Giriş q@p:
C ← (Q·C + q·p)/(Q + q), Q ← Q + q, kâr 0. Çıkış q@p: kâr = (p − C)·q, Q ← Q − q, Q = 0 ise C ← 0. Her satırın
yeni üç hücresi (C, Q, kâr) `decimals` basamağına yarımda sıfırdan uzağa yuvarlandı. Gösterim: satır → C, Q, kâr.
N = 32 tane 9.

Notlar:
- `decimals` için JSON `2.0` geçersizdir (sözleşme), ama vectors.json JCS ile yazıldığından `2.0` değeri `2`
  olur ve girdi geçerli hâle gelir; bu yüzden bu durum için vektör yoktur. Metin `"2"` vektörü vardır.
- Yinelenen JSON anahtarı (`INVALID_JSON`) vektörle sınanamaz: vektör girdisi JSON nesnesidir, yinelenen anahtar
  taşıyamaz.
- Sözleşmenin sessiz olduğu noktalar için vektör yazılmadı: birden çok hata varken hangisinin önce bulunduğu (hepsi
  aynı INVALID_INPUT), Unicode normalleştirme (birleşik/ayrışık harf) karşısında kalem kimliği ve etiketler,
  yeni sütun adlarının etiket metinleriyle aynı olması.
- 32 basamak sınırında eksi işaret basamak sayılmaz ("tam kısmı 32 basamak"): `-N` geçerlidir.

## interleaved-items
Sözleşme örneği 1, decimals 2, etiketler al/sat, yeniden hesaplandı.
USD 100@32 → C 32, Q 100. USD 50@33.5 → (3200 + 1675)/150 = 4875/150 = 32.5, Q 150. USD sat 60@34 → kâr
1.5·60 = 90, Q 90, C 32.5. EUR 40@35.2 → 35.2, 40. EUR 20@35.3 → (1408 + 706)/60 = 2114/60 = 35.2333… → 35.23,
Q 60. EUR sat 30@36 → kâr (2160 − 2114)/60 · 30 = 46/2 = 23 → 23.00 (yuvarlanmış 35.23 ile 23.10 çıkardı), Q 30.
USD 30@32.9 → (2925 + 987)/120 = 3912/120 = 32.6, Q 120. USD sat 120@32 → kâr −0.6·120 = −72, Q 0 → C 0.

## single-item-mixed
decimals 4, etiketler IN/OUT, kalem P-7; tarih sütunu kopyalanır.
1. IN 3@10 → 10, 3 → 10.0000, 3.0000, 0.0000.
2. IN 4@11 → (30 + 44)/7 = 74/7 = 10.571428… → 10.5714; Q 7.
3. OUT 2@9.5 → kâr (9.5 − 74/7)·2 = (66.5 − 74)/7·2 = −15/7 = −2.142857… → −2.1429; Q 5; C 10.5714.
4. IN 1@12.25 → (5·74/7 + 12.25)/6 = (370/7 + 85.75/7)/6 = 455.75/42 = 10.8511904… → 10.8512; Q 6.
5. OUT 6@11 → kâr (462/42 − 455.75/42)·6 = 6.25/7 = 0.8928571… → 0.8929; Q 0 → C 0.0000.

## in-only
decimals 3. A 2@1.5 → 1.500, 2.000. B 0.5@100 → 100.000, 0.500. A 1@2 → (3 + 2)/3 = 1.6666… → 1.667, 3.000.
B 0.25@40 → (50 + 10)/0.75 = 80 → 80.000, 0.750. A 3@1 → (5 + 3)/6 = 1.3333… → 1.333, 6.000. Kâr hep 0.000.

## decimals-range
decimals 0, kalem X. X 3@10 → 10, 3, 0. X 4@12 → 78/7 = 11.142… → 11, 7, 0. X sat 2@15 → kâr (105 − 78)/7·2 =
54/7 = 7.714… → 8; Q 5 → 11, 5, 8. X sat 1@5 → kâr (35 − 78)/7 = −43/7 = −6.142… → −6; Q 4 → 11, 4, −6.
decimals 8, kalem Z. Z 3@1 → 1.00000000, 3.00000000, 0.00000000. Z 4@2 → 11/7 = 1.57142857|14… → 1.57142857,
7.00000000. Z sat 1@2 → kâr 2 − 11/7 = 3/7 = 0.42857142|857… → 0.42857143; Q 6 → 1.57142857, 6.00000000.
decimals 9 (satırsız tabloda) ve −1 → INVALID_INPUT; `"2"` → INVALID_INPUT.

## fraction-digits-max
decimals 8, kalem F. F 0.00000003@0.00000001 → 0.00000001, 0.00000003. F 0.00000001@0.00000005 →
(3·10^-16 + 5·10^-16)/(4·10^-8) = 2·10^-8 → 0.00000002, 0.00000004. F sat 0.00000004@12.34567891 → kâr
(12.34567891 − 0.00000002)·4·10^-8 = 12.34567889·4·10^-8 = 0.0000004938271556 → 0.00000049|38 → 0.00000049;
Q 0 → C 0. Fiyat 1.123456789 (9 kesir basamağı) → INVALID_INPUT.

## integer-digits-max
decimals 0. B1 N@N → C N, Q N (ara Q·C + q·p = N² 64 basamak; ara değerde sınır yok). B1 sat N@N → kâr 0, Q 0,
C 0. B2 1@N → N, 1, 0. B2 sat 1@0 → kâr −N (32 basamak, geçerli), Q 0, C 0. B3 1@0 → 0, 1, 0. B3 sat 1@N → kâr
N, Q 0, C 0.
Geçersizler: N@1 ardından 1@1 → Q = N + 1 = 10^32 (33 basamak). 2@N ardından sat 2@0 → kâr −2N (33 basamak).
1@N.5 decimals 0 → C N.5 → yarıda yukarı 10^32 (33 basamak).

## no-rows
columns [kalem, tur, miktar, fiyat], rows [] → columns + [ort, kalan, kar], rows []. Satırsızken in_label =
out_label = al → INVALID_INPUT; tabloda `ort` sütunu varken avg_cost_column `ort` → INVALID_INPUT.

## positive-quantity
decimals 8. S 0.00000001@3 → 3.00000000, 0.00000001, 0.00000000. S sat 0.00000001@4 → kâr 1·10^-8 →
0.00000001; Q 0 → C 0. Miktar `0` ve `-0` → INVALID_INPUT.

## stock-limit
decimals 2. K 2.5@4 → 4.00, 2.50, 0.00. K sat 1@5 → kâr 1 → 4.00, 1.50, 1.00. K sat 1.5@3 (kalanın tamamı) →
kâr −1.5 → 0.00, 0.00, −1.50. S2 1@4 → 4.00, 1.00, 0.00. S2 sat 0.999@4 → kâr 0; kesin Q 0.001 ≠ 0 olduğundan C
4 kalır → 4.00, 0.00 (yazılı), 0.00. S2 sat 0.001@5 → kâr 0.001 → 0.00; Q 0 → C 0 → 0.00, 0.00, 0.00.
Geçersizler: 2.5 stokta sat 2.50000001; tablonun ilk satırı çıkış (sonraki giriş önceki çıkışı karşılamaz).

## zero-price
decimals 2, kalem K. K 4@0 → 0.00, 4.00. K 4@10 → 40/8 = 5 → 5.00, 8.00. K sat 2@0 → kâr −10 → 5.00, 6.00,
−10.00. K 2@-0 → (30 + 0)/8 = 3.75 → 3.75, 8.00. K sat 8@-0 → kâr −3.75·8 = −30; Q 0 → 0.00, 0.00, −30.00.
Fiyat −0.00000001 → INVALID_INPUT.

## deferred-rounding
decimals 2, kalem D. D 1@1 → 1.00, 1.00. D 2@1.01 → 3.02/3 = 1.00666… → 1.01, 3.00. D sat 1.5@2 → kâr
3 − 1.5·3.02/3 = 3 − 1.51 = 1.49; Q 1.5; C 1.01. D 1.5@1.02 → (1.51 + 1.53)/3 = 3.04/3 = 1.01333… → 1.01 (yuvarlanmış
1.01 ile zincirlense (1.515 + 1.53)/3 = 1.015 → 1.02 olurdu), Q 3.00. D sat 3@2 → kâr 6 − 3.04 = 2.96; Q 0 → C 0.
Denetim: gelir 3 + 6 = 9, maliyet 1 + 2.02 + 1.53 = 4.55, kâr toplamı 1.49 + 2.96 = 4.45 = 9 − 4.55.

## restart-after-empty
Sözleşme örneği 2, decimals 0, sütunlar tur, kalem, fiyat, miktar. GBP giris 3@41.5 → 41.5 → 42, 3, 0. GBP cikis
3@40 → kâr −1.5·3 = −4.5 → −5; Q 0 → C 0 → 0, 0, −5. GBP giris 2@40.20 → (0 + 80.4)/2 = 40.2 → 40, 2, 0
(eski 41.5 taşınsaydı 40.86 → 41 olurdu).

## half-up-tie
decimals 2. H 1@2.125 → 2.125 → 2.13, 1.00. H 1@2.135 → (2.125 + 2.135)/2 = 2.13 → 2.13, 2.00. H sat 1@2.125 →
kâr −0.005 → −0.01; Q 1. H sat 1@2.135 → kâr 0.005 → 0.01; Q 0 → C 0. H2 0.125@8 → 8.00, 0.125 → 0.13.
H2 sat 0.125@4 → kâr −0.5 → −0.50; Q 0 → 0.00. H3 1@2.12499999 → 2.12, 1.00.

## negative-zero
decimals 2. N1 1@1.004 → 1.00, 1.00. N1 sat 1@1 → kâr −0.004 → `0.00` (−0.00 değil); Q 0 → C 0. N2 3@-0 → 0.00,
3.00. N2 sat 1@-0 → kâr 0 → 0.00; Q 2 → 0.00, 2.00, 0.00. N3 2@0.003 → 0.00, 2.00. N3 sat 1@0 → kâr −0.003 →
`0.00`; Q 1 → 0.00, 1.00, 0.00.

## exact-item-equality
decimals 0. USD 10@30 → 30, 10. usd 5@40 → 40, 5. " USD" 2@50 → 50, 2. " " 1@7 → 7, 1. USD sat 4@31 → kâr 4,
Q 6 → 30, 6, 4. usd sat 5@41 → kâr 5, Q 0 → 0, 0, 5. " USD" 2@60 → (100 + 120)/4 = 55 → 55, 4. " " sat 1@7 → kâr
0, Q 0 → 0, 0, 0. Geçersiz: USD 10 stokta `usd` sat 1 → usd'nin stoku yok.

## exact-label-equality
decimals 1, in_label `al`, out_label `AL` (birebir farklı, geçerli). E al 2@3 → 3.0, 2.0, 0.0. E AL 1@4 → kâr 1,
Q 1 → 3.0, 1.0, 1.0. E al 1@4 → (3 + 4)/2 = 3.5 → 3.5, 2.0, 0.0. Geçersiz: in_label `al` iken hücre `al `.

## duplicate-rows
decimals 2. R 2@5 iki kez → 5.00, 2.00 sonra 5.00, 4.00. R sat 1@6 iki kez → kâr 1 her biri; Q 3 sonra 2 →
5.00, 3.00, 1.00 ve 5.00, 2.00, 1.00.

## equal-decimal-forms
decimals 2; sütunlar not, fiyat, kalem, miktar, tur, ek. K al 007@010.50 → 10.50, 7.00. K sat 03.0@2.50 → kâr
(2.5 − 10.5)·3 = −24 → 10.50, 4.00, −24.00. K al 4.000@00.000 → (42 + 0)/8 = 5.25 → 5.25, 8.00. K sat 0008@-0.0
→ kâr −5.25·8 = −42; Q 0 → 0.00, 0.00, −42.00. not ve ek hücreleri (`""`, `1e5`, `abc`, `" "`, `x`, `-`, `1,5`)
olduğu gibi.

## column-name-forms
decimals 1; kalem sütunu `" "`, miktar `Q`, fiyat `q`; yeni sütunlar `C`, `Q ` ve `"  "`. A in 2@3 → 3.0, 2.0,
0.0. A out 1@3.5 → kâr 0.5 → 3.0, 1.0, 0.5.
"""

T = lambda sutunlar, satirlar: {"columns": sutunlar, "rows": satirlar}  # noqa: E731
K4 = ["kalem", "tur", "miktar", "fiyat"]
K7 = K4 + ["ort", "kalan", "kar"]


def M(tablo, ondalik, kalem="kalem", tur="tur", giris="al", cikis="sat", miktar="miktar", fiyat="fiyat",
      ort="ort", kalan="kalan", kar="kar"):
    return {"table": tablo, "item_column": kalem, "side_column": tur, "in_label": giris, "out_label": cikis,
            "quantity_column": miktar, "price_column": fiyat, "avg_cost_column": ort, "balance_qty_column": kalan,
            "realized_pnl_column": kar, "decimals": ondalik}


def SONUC(sutunlar, satirlar):
    return {"table": T(sutunlar, satirlar)}


def EK(satirlar, yeni):
    return [s + list(y) for s, y in zip(satirlar, yeni)]


ORNEK1 = [["USD", "al", "100", "32.00"], ["USD", "al", "50", "33.50"], ["USD", "sat", "60", "34.00"],
          ["EUR", "al", "40", "35.20"], ["EUR", "al", "20", "35.30"], ["EUR", "sat", "30", "36.00"],
          ["USD", "al", "30", "32.90"], ["USD", "sat", "120", "32.00"]]
TEK = [["12-01", "P-7", "IN", "3", "10"], ["12-02", "P-7", "IN", "4", "11"], ["12-03", "P-7", "OUT", "2", "9.5"],
       ["12-04", "P-7", "IN", "1", "12.25"], ["12-05", "P-7", "OUT", "6", "11"]]
GIRIS = [["A", "al", "2", "1.5"], ["B", "al", "0.5", "100"], ["A", "al", "1", "2"], ["B", "al", "0.25", "40"],
         ["A", "al", "3", "1"]]
D0 = [["X", "al", "3", "10"], ["X", "al", "4", "12"], ["X", "sat", "2", "15"], ["X", "sat", "1", "5"]]
D8 = [["Z", "al", "3", "1"], ["Z", "al", "4", "2"], ["Z", "sat", "1", "2"]]
KESIR = [["F", "al", "0.00000003", "0.00000001"], ["F", "al", "0.00000001", "0.00000005"],
         ["F", "sat", "0.00000004", "12.34567891"]]
BUYUK = [["B1", "al", N, N], ["B1", "sat", N, N], ["B2", "al", "1", N], ["B2", "sat", "1", "0"],
         ["B3", "al", "1", "0"], ["B3", "sat", "1", N]]
STOK = [["K", "al", "2.5", "4"], ["K", "sat", "1", "5"], ["K", "sat", "1.5", "3"], ["S2", "al", "1", "4"],
        ["S2", "sat", "0.999", "4"], ["S2", "sat", "0.001", "5"]]
SIFIRF = [["K", "al", "4", "0"], ["K", "al", "4", "10"], ["K", "sat", "2", "0"], ["K", "al", "2", "-0"],
          ["K", "sat", "8", "-0"]]
ERTELE = [["D", "al", "1", "1"], ["D", "al", "2", "1.01"], ["D", "sat", "1.5", "2"], ["D", "al", "1.5", "1.02"],
          ["D", "sat", "3", "2"]]
ORNEK2 = [["giris", "GBP", "41.5", "3"], ["cikis", "GBP", "40", "3"], ["giris", "GBP", "40.20", "2"]]
YARI = [["H", "al", "1", "2.125"], ["H", "al", "1", "2.135"], ["H", "sat", "1", "2.125"], ["H", "sat", "1", "2.135"],
        ["H2", "al", "0.125", "8"], ["H2", "sat", "0.125", "4"], ["H3", "al", "1", "2.12499999"]]
EKSI = [["N1", "al", "1", "1.004"], ["N1", "sat", "1", "1"], ["N2", "al", "3", "-0"], ["N2", "sat", "1", "-0"],
        ["N3", "al", "2", "0.003"], ["N3", "sat", "1", "0"]]
KALEM = [["USD", "al", "10", "30"], ["usd", "al", "5", "40"], [" USD", "al", "2", "50"], [" ", "al", "1", "7"],
         ["USD", "sat", "4", "31"], ["usd", "sat", "5", "41"], [" USD", "al", "2", "60"], [" ", "sat", "1", "7"]]
ETIKET = [["E", "al", "2", "3"], ["E", "AL", "1", "4"], ["E", "al", "1", "4"]]
YINELE = [["R", "al", "2", "5"], ["R", "al", "2", "5"], ["R", "sat", "1", "6"], ["R", "sat", "1", "6"]]
BICIM_S = ["not", "fiyat", "kalem", "miktar", "tur", "ek"]
BICIM = [["", "010.50", "K", "007", "al", "x"], ["1e5", "2.50", "K", "03.0", "sat", ""],
         ["abc", "00.000", "K", "4.000", "al", "-"], [" ", "-0.0", "K", "0008", "sat", "1,5"]]
AD_S = [" ", "tur", "Q", "q"]
AD_R = [["A", "in", "2", "3"], ["A", "out", "1", "3.5"]]

VEKTORLER = [
    {"id": "interleaved-items", "case": "typical", "covers": ["interleaved-items"], "oracle": "interleaved-items",
     "input": M(T(K4, ORNEK1), 2),
     "expected": SONUC(K7, EK(ORNEK1, [
         ("32.00", "100.00", "0.00"), ("32.50", "150.00", "0.00"), ("32.50", "90.00", "90.00"),
         ("35.20", "40.00", "0.00"), ("35.23", "60.00", "0.00"), ("35.23", "30.00", "23.00"),
         ("32.60", "120.00", "0.00"), ("0.00", "0.00", "-72.00")]))},
    {"id": "single-item-mixed", "case": "typical", "covers": ["single-item-mixed"], "oracle": "single-item-mixed",
     "input": M(T(["tarih", "sku", "hareket", "adet", "birim"], TEK), 4, kalem="sku", tur="hareket", giris="IN",
                cikis="OUT", miktar="adet", fiyat="birim", ort="ort_birim", kalan="stok", kar="kar_zarar"),
     "expected": SONUC(["tarih", "sku", "hareket", "adet", "birim", "ort_birim", "stok", "kar_zarar"], EK(TEK, [
         ("10.0000", "3.0000", "0.0000"), ("10.5714", "7.0000", "0.0000"), ("10.5714", "5.0000", "-2.1429"),
         ("10.8512", "6.0000", "0.0000"), ("0.0000", "0.0000", "0.8929")]))},
    {"id": "in-only", "case": "typical", "covers": ["in-only"], "oracle": "in-only",
     "input": M(T(K4, GIRIS), 3),
     "expected": SONUC(K7, EK(GIRIS, [
         ("1.500", "2.000", "0.000"), ("100.000", "0.500", "0.000"), ("1.667", "3.000", "0.000"),
         ("80.000", "0.750", "0.000"), ("1.333", "6.000", "0.000")]))},
    # sınırlar
    {"id": "decimals-zero", "case": "boundary", "covers": ["decimals-range"], "oracle": "decimals-range",
     "input": M(T(K4, D0), 0),
     "expected": SONUC(K7, EK(D0, [("10", "3", "0"), ("11", "7", "0"), ("11", "5", "8"), ("11", "4", "-6")]))},
    {"id": "decimals-eight", "case": "boundary", "covers": ["decimals-range"], "oracle": "decimals-range",
     "input": M(T(K4, D8), 8),
     "expected": SONUC(K7, EK(D8, [("1.00000000", "3.00000000", "0.00000000"),
                                   ("1.57142857", "7.00000000", "0.00000000"),
                                   ("1.57142857", "6.00000000", "0.42857143")]))},
    {"id": "decimals-nine-no-rows", "case": "invalid", "covers": ["decimals-range", "no-rows"], "oracle": "sozlesme",
     "input": M(T(K4, []), 9)},
    {"id": "decimals-negative", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": M(T(K4, D8), -1)},
    {"id": "decimals-string", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": M(T(K4, D8), "2")},
    {"id": "fraction-digits-max", "case": "boundary", "covers": ["fraction-digits-max"],
     "oracle": "fraction-digits-max", "input": M(T(K4, KESIR), 8),
     "expected": SONUC(K7, EK(KESIR, [("0.00000001", "0.00000003", "0.00000000"),
                                      ("0.00000002", "0.00000004", "0.00000000"),
                                      ("0.00000000", "0.00000000", "0.00000049")]))},
    {"id": "fraction-digits-over", "case": "invalid", "covers": ["fraction-digits-max"], "oracle": "sozlesme",
     "input": M(T(K4, [["F", "al", "1", "1.123456789"]]), 8)},
    {"id": "integer-digits-max", "case": "boundary", "covers": ["integer-digits-max"], "oracle": "integer-digits-max",
     "input": M(T(K4, BUYUK), 0),
     "expected": SONUC(K7, EK(BUYUK, [(N, N, "0"), ("0", "0", "0"), (N, "1", "0"), ("0", "0", "-" + N),
                                      ("0", "1", "0"), ("0", "0", N)]))},
    {"id": "integer-digits-over-balance", "case": "invalid", "covers": ["integer-digits-max"], "oracle": "sozlesme",
     "input": M(T(K4, [["B", "al", N, "1"], ["B", "al", "1", "1"]]), 0)},
    {"id": "integer-digits-over-pnl", "case": "invalid", "covers": ["integer-digits-max"], "oracle": "sozlesme",
     "input": M(T(K4, [["B", "al", "2", N], ["B", "sat", "2", "0"]]), 0)},
    {"id": "integer-digits-over-by-rounding", "case": "invalid", "covers": ["integer-digits-max"],
     "oracle": "sozlesme", "input": M(T(K4, [["B", "al", "1", N + ".5"]]), 0)},
    {"id": "no-rows", "case": "boundary", "covers": ["no-rows"], "oracle": "no-rows",
     "input": M(T(K4, []), 2), "expected": SONUC(K7, [])},
    {"id": "no-rows-same-labels", "case": "invalid", "covers": ["no-rows"], "oracle": "sozlesme",
     "input": M(T(K4, []), 2, cikis="al")},
    {"id": "no-rows-new-column-exists", "case": "invalid", "covers": ["no-rows"], "oracle": "sozlesme",
     "input": M(T(K4 + ["ort"], []), 2)},
    {"id": "positive-quantity", "case": "boundary", "covers": ["positive-quantity"], "oracle": "positive-quantity",
     "input": M(T(K4, [["S", "al", "0.00000001", "3"], ["S", "sat", "0.00000001", "4"]]), 8),
     "expected": SONUC(K7, [["S", "al", "0.00000001", "3", "3.00000000", "0.00000001", "0.00000000"],
                            ["S", "sat", "0.00000001", "4", "0.00000000", "0.00000000", "0.00000001"]])},
    {"id": "quantity-zero", "case": "invalid", "covers": ["positive-quantity"], "oracle": "sozlesme",
     "input": M(T(K4, [["S", "al", "5", "3"], ["S", "sat", "0", "4"]]), 2)},
    {"id": "quantity-negative-zero", "case": "invalid", "covers": ["positive-quantity"], "oracle": "sozlesme",
     "input": M(T(K4, [["S", "al", "-0", "3"]]), 2)},
    {"id": "stock-limit", "case": "boundary", "covers": ["stock-limit"], "oracle": "stock-limit",
     "input": M(T(K4, STOK), 2),
     "expected": SONUC(K7, EK(STOK, [("4.00", "2.50", "0.00"), ("4.00", "1.50", "1.00"), ("0.00", "0.00", "-1.50"),
                                     ("4.00", "1.00", "0.00"), ("4.00", "0.00", "0.00"), ("0.00", "0.00", "0.00")]))},
    {"id": "stock-over", "case": "invalid", "covers": ["stock-limit"], "oracle": "sozlesme",
     "input": M(T(K4, [["K", "al", "2.5", "4"], ["K", "sat", "2.50000001", "5"]]), 2)},
    {"id": "out-before-in", "case": "invalid", "covers": ["stock-limit"], "oracle": "sozlesme",
     "input": M(T(K4, [["K", "sat", "1", "5"], ["K", "al", "5", "4"]]), 2)},
    {"id": "zero-price", "case": "boundary", "covers": ["zero-price"], "oracle": "zero-price",
     "input": M(T(K4, SIFIRF), 2),
     "expected": SONUC(K7, EK(SIFIRF, [("0.00", "4.00", "0.00"), ("5.00", "8.00", "0.00"),
                                       ("5.00", "6.00", "-10.00"), ("3.75", "8.00", "0.00"),
                                       ("0.00", "0.00", "-30.00")]))},
    {"id": "price-negative", "case": "invalid", "covers": ["zero-price"], "oracle": "sozlesme",
     "input": M(T(K4, [["K", "al", "4", "-0.00000001"]]), 2)},
    # uçlar
    {"id": "deferred-rounding", "case": "edge", "covers": ["deferred-rounding"], "oracle": "deferred-rounding",
     "input": M(T(K4, ERTELE), 2),
     "expected": SONUC(K7, EK(ERTELE, [("1.00", "1.00", "0.00"), ("1.01", "3.00", "0.00"), ("1.01", "1.50", "1.49"),
                                       ("1.01", "3.00", "0.00"), ("0.00", "0.00", "2.96")]))},
    {"id": "restart-after-empty", "case": "edge", "covers": ["half-up-tie", "restart-after-empty"],
     "oracle": "restart-after-empty",
     "input": M(T(["tur", "kalem", "fiyat", "miktar"], ORNEK2), 0, giris="giris", cikis="cikis"),
     "expected": SONUC(["tur", "kalem", "fiyat", "miktar", "ort", "kalan", "kar"],
                       EK(ORNEK2, [("42", "3", "0"), ("0", "0", "-5"), ("40", "2", "0")]))},
    {"id": "half-up-tie", "case": "edge", "covers": ["half-up-tie"], "oracle": "half-up-tie",
     "input": M(T(K4, YARI), 2),
     "expected": SONUC(K7, EK(YARI, [("2.13", "1.00", "0.00"), ("2.13", "2.00", "0.00"), ("2.13", "1.00", "-0.01"),
                                     ("0.00", "0.00", "0.01"), ("8.00", "0.13", "0.00"), ("0.00", "0.00", "-0.50"),
                                     ("2.12", "1.00", "0.00")]))},
    {"id": "negative-zero", "case": "edge", "covers": ["negative-zero"], "oracle": "negative-zero",
     "input": M(T(K4, EKSI), 2),
     "expected": SONUC(K7, EK(EKSI, [("1.00", "1.00", "0.00"), ("0.00", "0.00", "0.00"), ("0.00", "3.00", "0.00"),
                                     ("0.00", "2.00", "0.00"), ("0.00", "2.00", "0.00"), ("0.00", "1.00", "0.00")]))},
    {"id": "exact-item-equality", "case": "edge", "covers": ["exact-item-equality"], "oracle": "exact-item-equality",
     "input": M(T(K4, KALEM), 0),
     "expected": SONUC(K7, EK(KALEM, [("30", "10", "0"), ("40", "5", "0"), ("50", "2", "0"), ("7", "1", "0"),
                                      ("30", "6", "4"), ("0", "0", "5"), ("55", "4", "0"), ("0", "0", "0")]))},
    {"id": "item-case-out", "case": "invalid", "covers": ["exact-item-equality"], "oracle": "sozlesme",
     "input": M(T(K4, [["USD", "al", "10", "30"], ["usd", "sat", "1", "31"]]), 2)},
    {"id": "exact-label-equality", "case": "edge", "covers": ["exact-label-equality"],
     "oracle": "exact-label-equality", "input": M(T(K4, ETIKET), 1, cikis="AL"),
     "expected": SONUC(K7, EK(ETIKET, [("3.0", "2.0", "0.0"), ("3.0", "1.0", "1.0"), ("3.5", "2.0", "0.0")]))},
    {"id": "label-trailing-space", "case": "invalid", "covers": ["exact-label-equality"], "oracle": "sozlesme",
     "input": M(T(K4, [["E", "al", "2", "3"], ["E", "al ", "1", "3"]]), 2)},
    {"id": "duplicate-rows", "case": "edge", "covers": ["duplicate-rows"], "oracle": "duplicate-rows",
     "input": M(T(K4, YINELE), 2),
     "expected": SONUC(K7, EK(YINELE, [("5.00", "2.00", "0.00"), ("5.00", "4.00", "0.00"), ("5.00", "3.00", "1.00"),
                                       ("5.00", "2.00", "1.00")]))},
    {"id": "equal-decimal-forms", "case": "edge", "covers": ["equal-decimal-forms", "unnamed-columns-copied"],
     "oracle": "equal-decimal-forms", "input": M(T(BICIM_S, BICIM), 2),
     "expected": SONUC(BICIM_S + ["ort", "kalan", "kar"], EK(BICIM, [
         ("10.50", "7.00", "0.00"), ("10.50", "4.00", "-24.00"), ("5.25", "8.00", "0.00"),
         ("0.00", "0.00", "-42.00")]))},
    {"id": "column-name-forms", "case": "edge", "covers": ["column-name-forms"], "oracle": "column-name-forms",
     "input": M(T(AD_S, AD_R), 1, kalem=" ", giris="in", cikis="out", miktar="Q", fiyat="q", ort="C", kalan="Q ",
                kar="  "),
     "expected": SONUC(AD_S + ["C", "Q ", "  "], EK(AD_R, [("3.0", "2.0", "0.0"), ("3.0", "1.0", "0.5")]))},
    # önkoşullar ve şema
    {"id": "empty-item", "case": "invalid", "oracle": "sozlesme",
     "input": M(T(K4, [["USD", "al", "1", "2"], ["", "al", "1", "2"]]), 2)},
    {"id": "same-input-columns", "case": "invalid", "oracle": "sozlesme",
     "input": M(T(K4, [["USD", "al", "10", "10"]]), 2, fiyat="miktar")},
    {"id": "same-new-columns", "case": "invalid", "oracle": "sozlesme",
     "input": M(T(K4, [["USD", "al", "10", "10"]]), 2, kalan="ort")},
    {"id": "extra-field", "case": "invalid", "oracle": "sozlesme",
     "input": {**M(T(K4, []), 2), "method": "fifo"}},
]
