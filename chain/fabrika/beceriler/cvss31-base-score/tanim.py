from fabrika.sema import SUTUN_ADI, TABLO, TABLO_SONUC

AD = "cvss31-base-score"
SURUM = "0.1.0"
GOMULU = ["tablo.py"]
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Compute the CVSS v3.1 base score and qualitative severity of each vector string in a table column, "
            "with exact rational arithmetic and the integer Roundup method, and append both as two new columns.")
GOVDE = (
    "Her satırda `vector_column` sütunundaki CVSS v3.1 vektör metninden taban skoru ve nitel önem düzeyini "
    "hesaplar ve `score_column`, `severity_column` adlarıyla bu sırayla tablonun sonuna ekler. Kaynak: FIRST CVSS "
    "v3.1 belirtimi, taban formülleri (§7.1), nitel ölçek (§5), Roundup (Ek A); atıflar ve ağırlıklar bellekten "
    "yazılmıştır, doğrulanmadı. Yalnız taban metrik grubu; zamansal ve çevresel skor, ara değerler (ISS, Impact, "
    "Exploitability), sıralama ve eşik işaretleme kapsam dışıdır. Çıktı güvenlik denetimi ya da resmî zafiyet "
    "değerlendirmesi değildir.\n\n"
    "Girdi: `table` (ortak tablo), `vector_column`, `score_column`, `severity_column`; dört alan zorunlu, başka "
    "alan yok.\n\n"
    "Vektör hücresi (tam eşleşme): `CVSS:3.1/` öneki ve `/` ile ayrılmış tam sekiz `ad:değer` parçası. Adlar ve "
    "değerler (harf duyarlı): `AV` N A L P; `AC` L H; `PR` N L H; `UI` N R; `S` U C; `C`, `I`, `A` H L N. Sekiz "
    "taban metriğinin her biri tam bir kez geçer; parça sırası serbesttir ve skoru değiştirmez. Eksik ya da "
    "yinelenen metrik, başka sürüm öneki ya da öneksiz yazım, küçük harf, zamansal ya da çevresel metrik (`X` "
    "değeriyle bile), bilinmeyen ad ya da değer, boş parça, `:` içermeyen ya da birden çok `:` içeren parça, "
    "boşluk, sekme, satır sonu, ASCII dışı karakter ve boş hücre geçersizdir; kırpma ya da harf dönüştürme "
    "yapılmaz. Kurala uymayan tek bir vektör hücresi bütün girdiyi INVALID_INPUT yapar.\n\n"
    "Ağırlıklar (× 1/100): AV N 85, A 62, L 55, P 20; AC L 77, H 44; PR `S:U` iken N 85, L 62, H 27, `S:C` iken "
    "N 85, L 68, H 50; UI N 85, R 62; C, I, A H 56, L 22, N 0.\n\n"
    "Hesap kesin kesirle yapılır: ISS = 1 − (1 − C)(1 − I)(1 − A); `S:U` Impact = 6.42·ISS; `S:C` Impact = "
    "7.52·(ISS − 0.029) − 3.25·(ISS − 0.02)^15; Exploitability = 8.22·AV·AC·PR·UI. Impact ≤ 0 ise skor `0.0`. "
    "Değilse x = min(Impact + Exploitability, 10) (`S:U`) ya da x = min(1.08·(Impact + Exploitability), 10) "
    "(`S:C`) ve skor = Roundup(x): y = x·100000 yarımda yukarı en yakın tamsayı n'ye yuvarlanır; n 10000'e tam "
    "bölünüyorsa skor n/100000, değilse (⌊n/10000⌋ + 1)/10.\n\n"
    "Yazım: skor tek kesir basamağıyla (`0.0`, `1.6`, `10.0`); önem düzeyi `0.0` → `None`, `0.1`–`3.9` → `Low`, "
    "`4.0`–`6.9` → `Medium`, `7.0`–`8.9` → `High`, `9.0`–`10.0` → `Critical`.\n\n"
    "Önkoşullar: hücreler JSON dizgisi; her satır başlık genişliğinde; üç ad boş değil ve en az bir boşluk dışı "
    "karakter içerir, kırpılmaz, birebir eşleşir; `vector_column` tabloda var; `score_column` ve "
    "`severity_column` tabloda yok ve birbirinden farklı. Adı geçmeyen sütunların hücreleri denetlenmez, aynen "
    "kopyalanır. Satırlar girdi sırasıyla; aynı vektör her satırda ayrı hesaplanır. Satırsız tablo: yalnız iki "
    "sütun adı eklenir, ad kuralları yine doğrulanır.")
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False,
    "required": ["table", "vector_column", "score_column", "severity_column"],
    "description": "Tablo, CVSS v3.1 vektör sütununun adı ve eklenecek skor ile önem düzeyi sütunlarının adları.",
    "properties": {"table": TABLO, "vector_column": SUTUN_ADI, "score_column": SUTUN_ADI,
                   "severity_column": SUTUN_ADI},
}
SONUC_SEMASI = TABLO_SONUC
BOLUMLER = ["scope-changed", "scope-unchanged"]
SINIRLAR = ["column-names", "eight-metrics", "no-rows", "score-cap", "severity-bands", "zero-impact"]
UCLAR = ["case-sensitive-names", "duplicate-vectors", "metric-order", "other-cells-untouched", "pr-scope-weight",
         "roundup-exact-multiple", "roundup-up"]
KAPSAM = {
    "scope-unchanged": "`S:U` vektörleri: Impact = 6.42·ISS, 1.08 çarpanı yok (7.5, 7.8, 4.3, 5.9).",
    "scope-changed": "`S:C` vektörleri: üs 15'li Impact, PR ağırlığı L 68 / H 50, 1.08 çarpanı (6.1, 7.7, 8.8, "
                     "8.0, 5.6).",
    "eight-metrics": "Tam sekiz taban metriği ve her izinli değer en az bir kez geçerli; 7 parça (eksik metrik), "
                     "9 parça (yinelenen metrik ya da `E:X`, `MAV:N`) ve 8 parçada bir metrik yinelenip biri "
                     "eksikse INVALID_INPUT.",
    "severity-bands": "Önem sınırları her iki yanıyla: 0.0 None, 1.6 (en küçük sıfır dışı skor) Low, 3.9 Low / 4.0 "
                      "Medium, 6.9 Medium / 7.0 High, 8.9 High / 9.0 Critical.",
    "score-cap": "`S:C`'de 1.08·(Impact + Exploitability) > 10 iken x = 10 → `10.0`; hemen altında 9.9 ve 9.6; "
                 "`S:U` en yüksek 9.8 (tavana ulaşmaz).",
    "zero-impact": "ISS = 0: `S:U` Impact = 0, `S:C` Impact < 0 → `0.0` `None` (Exploitability en yüksek olsa da); "
                   "en küçük sıfır dışı ISS 0.22 ile skor sıfır değil.",
    "no-rows": "Satırsız tablo: yalnız iki sütun adı eklenir; satırsızken var olan sütun adı yine INVALID_INPUT.",
    "column-names": "Boşluk içeren ama boşluk dışı karakteri olan ad (` d `) geçerli ve kırpılmaz; yalnız "
                    "boşluktan oluşan ad INVALID_INPUT.",
    "case-sensitive-names": "Adlar harf duyarlı: `Vektor` ile `vektor`, `Skor` ile `skor` farklıdır.",
    "metric-order": "Parçalar ters ya da karışık sırada: aynı skor, vektör hücresi girdideki yazımıyla kalır.",
    "roundup-exact-multiple": "x = 5.29999597… → y yuvarlanınca n = 530000, 10000'e bölünür → `5.3` (bir üst kata "
                              "çıkılmaz).",
    "roundup-up": "Bir 0.1 katını az aşan x yukarı atılır: 5.50032… → 5.6, 6.00046… → 6.1, 5.349… → 5.4; "
                  "5.6997… → 5.7.",
    "pr-scope-weight": "Aynı vektör `S:U` ve `S:C` ile: PR:H 27→50, PR:L 62→68 (4.7 → 6.6, 6.3 → 7.4).",
    "duplicate-vectors": "Aynı vektör birden çok satırda: her satır ayrı hesaplanır, birleştirilmez.",
    "other-cells-untouched": "Vektör sütunu ortada; adı geçmeyen sütunlarda boş, boşluklu, geçersiz vektör ya da "
                             "ASCII dışı hücreler denetlenmez ve aynen kopyalanır.",
}
ORNEK_GECERLI = "contract-example-1"
ORNEK_GECERSIZ = "missing-metric"
OGRETI = ("Vektör metni önce dilbilgisine göre birebir okunur: `CVSS:3.1/` öneki ve sekiz taban metriği, her biri "
          "tam bir kez, sıra serbest. Skor kesin kesirle hesaplanır: ISS, kapsama göre Impact, Exploitability; "
          "Impact sıfır ya da negatifse skor 0.0'dır. Sonra Roundup tamsayı yöntemi tek kesir basamaklı skoru "
          "verir ve önem düzeyi skordan sabit bantlarla okunur. Tek bir bozuk vektör bütün girdiyi reddeder.")
KAYNAK = ("FIRST, Common Vulnerability Scoring System v3.1: Specification Document (2019), taban formülleri, "
          "nitel önem ölçeği ve Roundup tanımı; kamu malı eşdeğeri NVD CVSS v3.1 hesaplayıcı belgeleri. Atıflar ve "
          "ağırlıklar sözleşmedeki gibi bellekten yazılmıştır, doğrulanmadı. Beklenen skorlar beceri koşusundan "
          "önce sözleşmedeki ağırlık ve formüllerle elle hesaplandı; yalnız aritmetik denetimi için ayrı bir kesin "
          "`fractions.Fraction` hesabıyla karşılaştırıldı (beceri kodu değil). Ortak `fabrika/tablo.py` gömülü.")

BEKLENEN_MD = """# Önceden belirlenmiş beklenen sonuçlar

Elle hesaplandı, sözleşmedeki ağırlıklar (× 1/100) ve formüllerle, kesin kesir: ISS = 1 − (1 − C)(1 − I)(1 − A);
`S:U` Impact = 6.42·ISS; `S:C` Impact = 7.52·(ISS − 0.029) − 3.25·(ISS − 0.02)^15; Expl. = 8.22·AV·AC·PR·UI;
Impact ≤ 0 → `0.0`; değilse x = min(Impact + Expl., 10) (`S:U`) ya da x = min(1.08·(Impact + Expl.), 10) (`S:C`);
y = 100000·x, n = y'nin yarımda yukarı en yakın tamsayısı; n % 10000 = 0 ise skor n/100000, değilse
(⌊n/10000⌋ + 1)/10. `≈` yalnız gösterimdir (sekiz ya da dört kesir basamağında kesilmiş); karar kesin değerle
verildi. Önem: 0.0 None; 0.1–3.9 Low; 4.0–6.9 Medium; 7.0–8.9 High; 9.0–10.0 Critical.

Satırlar yalnız vektör parçasıyla yazıldı; her hücrenin başında `CVSS:3.1/` vardır. Çıktı her vektörde girdi
sütunları + `score_column` + `severity_column`; diğer hücreler değişmez.

Varsayımlar ve notlar (sözleşme açıkça söylemiyor ya da sınanamıyor):
- Sonuç ortak tablo sonucu biçimindedir: `{"table": {...}}`.
- Bu ağırlıklarla en küçük sıfır dışı skor 1.6'dır; 0.1–1.5 skorları hiçbir vektörle oluşmaz, `Low` alt sınırı
  (0.1) yalnız 1.6 ile sınanır. `S:U` en yüksek x 9.76…'dır; `S:U` tavanı (10) hiçbir vektörle oluşmaz.
- Sözleşmeye göre hiçbir vektörde y tam yarıda düşmez ve Roundup ile saf tavan ayrışmaz (kendi kesin taramamda da
  2592 vektörün hiçbirinde ayrışma ve tam yarı yok); bu iki fark vektörle sınanmaz.
- Bu becerinin girdisinde tam sayı alanı yoktur; JSON `2.0` tuzağı (JCS ile `2` olur) burada doğmaz.
- Aynı JSON nesnesinde yinelenen anahtar `INVALID_JSON` olur; vectors.json nesneleri bunu taşıyamadığından vektör yok.

## contract-example-1
Sözleşme Örnek 1, birebir: SV-11 9.8 Critical; SV-12 10.0 Critical; SV-13 8.8 High; SV-14 9.9 Critical; SV-15 0.0
None; SV-16 5.4 Medium; SV-17 6.5 Medium; SV-18 1.6 Low; SV-19 (ters sıra) 9.8 Critical; SV-20 0.0 None. Kendi
kesin hesabım:
- SV-11 `AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:H/A:H`: ISS = 0.914816; Impact = 5.87311872; Expl. = 3.887042775;
  x = 9.760161495; y = 976016.1495 → n = 976016 → `9.8`.
- SV-12 `…/S:C/C:H/I:H/A:H`: Impact ≈ 6.04773049; 1.08·(Impact + 3.887042775) ≈ 10.7296 > 10 → x = 10 →
  n = 1000000 → `10.0`.
- SV-13 `PR:L`, `S:U`: Expl. = 2.83525473; x = 8.70837345 → n = 870837 → `8.8`.
- SV-14 `PR:L`, `S:C`: Expl. = 3.10963422; x ≈ 9.88995 → n = 988995 → `9.9`.
- SV-15 ve SV-20: ISS = 0; Impact 0 (`S:U`) ve ≈ −0.21808 (`S:C`) → `0.0`.
- SV-16 `UI:R/S:U/C:L/I:L/A:N`: ISS = 0.3916; Impact = 2.514072; x = 5.34932673 → n = 534933 → `5.4`.
- SV-17 `AV:A/…/C:H/I:N/A:N`: Impact = 3.5952; Expl. = 2.83525473; x = 6.43045473 → n = 643045 → `6.5`.
- SV-18 `AV:P/AC:H/PR:H/UI:R/S:U/C:L/I:N/A:N`: Impact = 1.4124; Expl. = 0.121090464; x = 1.533490464 →
  n = 153349 → `1.6`.

## no-rows
Sözleşme Örnek 2: columns [kayit, vektor], rows [] → columns [kayit, vektor, skor, duzey], rows [].

""" + """## scope-unchanged
- `AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:N/A:N`: ISS = 0.56; Impact = 3.5952; Expl. = 3.887042775; x = 7.482242775; y = 748224.2775 → n = 748224 → `7.5` `High`.
- `AV:L/AC:L/PR:L/UI:N/S:U/C:H/I:H/A:H`: ISS = 0.914816; Impact = 5.87311872; Expl. = 1.83457659; x = 7.70769531; y = 770769.531 → n = 770770 → `7.8` `High`.
- `AV:N/AC:L/PR:N/UI:R/S:U/C:L/I:N/A:N`: ISS = 0.22; Impact = 1.4124; Expl. = 2.83525473; x = 4.24765473; y = 424765.473 → n = 424765 → `4.3` `Medium`.
- `AV:N/AC:H/PR:N/UI:N/S:U/C:H/I:N/A:N`: ISS = 0.56; Impact = 3.5952; Expl. = 2.2211673; x = 5.8163673; y = 581636.73 → n = 581637 → `5.9` `Medium`.

## scope-changed
- `AV:N/AC:L/PR:N/UI:R/S:C/C:L/I:L/A:N`: ISS = 0.3916; Impact ≈ 2.72675084; Expl. = 2.83525473; x ≈ 6.00696602; y ≈ 600696.602 → n = 600697 → `6.1` `Medium`.
- `AV:N/AC:L/PR:L/UI:N/S:C/C:H/I:N/A:N`: ISS = 0.56; Impact ≈ 3.99280538; Expl. = 3.10963422; x ≈ 7.67063477; y ≈ 767063.4765 → n = 767063 → `7.7` `High`.
- `AV:L/AC:L/PR:L/UI:N/S:C/C:H/I:H/A:H`: ISS = 0.914816; Impact ≈ 6.04773049; Expl. = 2.01211626; x ≈ 8.70463449; y ≈ 870463.4492 → n = 870463 → `8.8` `High`.
- `AV:N/AC:H/PR:N/UI:R/S:C/C:H/I:H/A:N`: ISS = 0.8064; Impact ≈ 5.75763097; Expl. = 1.62014556; x ≈ 7.96799865; y ≈ 796799.865 → n = 796800 → `8.0` `High` (796800 10000'e bölünmez; ⌊79.68⌋ + 1 = 80).
- `AV:A/AC:H/PR:N/UI:R/S:C/C:H/I:N/A:N`: ISS = 0.56; Impact ≈ 3.99280538; Expl. = 1.181753232; x ≈ 5.5885233; y ≈ 558852.3298 → n = 558852 → `5.6` `Medium`.

## eight-metrics
Her değer en az bir kez: AV N A L P, AC L H, PR N L H, UI N R, S U C, C/I/A H L N.
- `AV:L/AC:L/PR:N/UI:N/S:U/C:H/I:H/A:H`: ISS = 0.914816; Impact = 5.87311872; Expl. = 2.515145325; x = 8.388264045; y = 838826.4045 → n = 838826 → `8.4` `High`.
- `AV:A/AC:H/PR:L/UI:R/S:C/C:L/I:H/A:N`: ISS = 0.6568; Impact ≈ 4.71732411; Expl. = 0.9454025856; x ≈ 6.11574483; y ≈ 611574.4828 → n = 611574 → `6.2` `Medium`.
- `AV:P/AC:L/PR:L/UI:R/S:U/C:N/I:H/A:L`: ISS = 0.6568; Impact = 4.216656; Expl. = 0.486604272; x = 4.703260272; y = 470326.0272 → n = 470326 → `4.8` `Medium`.
- `AV:N/AC:H/PR:H/UI:N/S:C/C:N/I:N/A:L`: ISS = 0.22; Impact ≈ 1.43632; Expl. = 1.306569; x ≈ 2.96232012; y ≈ 296232.012 → n = 296232 → `3.0` `Low`.
- `AV:A/AC:L/PR:H/UI:R/S:C/C:L/I:L/A:H`: ISS = 0.732304; Impact ≈ 5.26880763; Expl. = 1.21651068; x ≈ 7.00414378; y ≈ 700414.3776 → n = 700414 → `7.1` `High`.

## severity-low-medium
- `AV:P/AC:H/PR:H/UI:R/S:U/C:N/I:N/A:N`: ISS = 0; Impact = 0 ≤ 0 → `0.0` `None`.
- `AV:P/AC:H/PR:H/UI:N/S:U/C:L/I:N/A:N`: ISS = 0.22; Impact = 1.4124; Expl. = 0.16601112; x = 1.57841112; y = 157841.112 → n = 157841 → `1.6` `Low` (en küçük sıfır dışı skor).
- `AV:N/AC:H/PR:H/UI:R/S:U/C:L/I:L/A:L`: ISS = 0.525448; Impact = 3.37337616; Expl. = 0.514634472; x = 3.888010632; y = 388801.0632 → n = 388801 → `3.9` `Low`.
- `AV:N/AC:H/PR:N/UI:N/S:C/C:L/I:N/A:N`: ISS = 0.22; Impact ≈ 1.43632; Expl. = 2.2211673; x ≈ 3.95008628; y ≈ 395008.6284 → n = 395009 → `4.0` `Medium`.

## severity-high-critical
- `AV:N/AC:L/PR:H/UI:R/S:C/C:H/I:L/A:N`: ISS = 0.6568; Impact ≈ 4.71732411; Expl. = 1.6677969; x ≈ 6.89593069; y ≈ 689593.0688 → n = 689593 → `6.9` `Medium`.
- `AV:N/AC:H/PR:N/UI:N/S:U/C:H/I:L/A:L`: ISS = 0.732304; Impact = 4.70139168; Expl. = 2.2211673; x = 6.92255898; y = 692255.898 → n = 692256 → `7.0` `High`.
- `AV:N/AC:L/PR:L/UI:R/S:C/C:H/I:H/A:L`: ISS = 0.848992; Impact ≈ 5.97129321; Expl. = 2.268203784; x ≈ 8.89865675; y ≈ 889865.6752 → n = 889866 → `8.9` `High`.
- `AV:N/AC:L/PR:L/UI:R/S:C/C:H/I:H/A:H`: ISS = 0.914816; Impact ≈ 6.04773049; Expl. = 2.268203784; x ≈ 8.98120902; y ≈ 898120.9018 → n = 898121 → `9.0` `Critical`.

## score-cap
- `AV:N/AC:L/PR:N/UI:N/S:C/C:H/I:H/A:N`: ISS = 0.8064; Impact ≈ 5.75763097; Expl. = 3.887042775; 1.08·(Impact + Expl.) ≈ 10.4162 > 10 → x = 10; y = 1000000 → n = 1000000, 10000'e bölünür → `10.0` `Critical`.
- `AV:N/AC:L/PR:N/UI:N/S:C/C:N/I:H/A:H`: aynı ISS, aynı sonuç → `10.0` `Critical`.
- `AV:N/AC:L/PR:N/UI:N/S:C/C:H/I:L/A:L`: ISS = 0.732304; Impact ≈ 5.26880763; Expl. = 3.887042775; x ≈ 9.88831844 (< 10); y ≈ 988831.8438 → n = 988832 → `9.9` `Critical`.
- `AV:N/AC:L/PR:N/UI:R/S:C/C:H/I:H/A:H`: ISS = 0.914816; Impact ≈ 6.04773049; Expl. = 2.83525473; x ≈ 9.59362404; y ≈ 959362.4039 → n = 959362 → `9.6` `Critical`.
- `AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:H/A:H`: x = 9.760161495 (tavanın altında, `S:U` en yüksek); n = 976016 → `9.8` `Critical`.

## zero-impact
- `AV:N/AC:L/PR:N/UI:N/S:U/C:N/I:N/A:N`: ISS = 0; Impact = 0 ≤ 0 → `0.0` `None` (Expl. 3.887042775 bakılmaz).
- `AV:P/AC:H/PR:H/UI:R/S:C/C:N/I:N/A:N`: ISS = 0; Impact = 7.52·(−0.029) − 3.25·(−0.02)^15 ≈ −0.21808 ≤ 0 → `0.0` `None`.
- `AV:P/AC:H/PR:H/UI:R/S:C/C:L/I:N/A:N`: ISS = 0.22 (en küçük sıfır dışı); Impact ≈ 1.43632 > 0; Expl. = 0.2242416; x ≈ 1.79340653; y ≈ 179340.6528 → n = 179341 → `1.8` `Low`.
- `AV:N/AC:L/PR:N/UI:N/S:U/C:L/I:N/A:N`: ISS = 0.22; Impact = 1.4124; Expl. = 3.887042775; x = 5.299442775; y = 529944.2775 → n = 529944 → `5.3` `Medium`.

## roundup-exact-multiple
- `AV:P/AC:L/PR:N/UI:N/S:C/C:H/I:N/A:N`: ISS = 0.56; Impact ≈ 3.99280538; Expl. = 0.9145983; x = 1.08·(Impact + Expl.) ≈ 5.29999597; y ≈ 529999.5972 → yarımda yukarı n = 530000; 530000 % 10000 = 0 → skor 530000/100000 = `5.3` `Medium` (bir üst kata, 5.4'e çıkılmaz).
- `AV:P/AC:L/PR:N/UI:N/S:C/C:N/I:N/A:H`: aynı ISS ve Expl. → `5.3` `Medium`.
- `AV:P/AC:L/PR:N/UI:N/S:U/C:H/I:N/A:N` (karşılaştırma, `S:U`): Impact = 3.5952; Expl. = 0.9145983; x = 4.5097983; y = 450979.83 → n = 450980 → `4.6` `Medium`.

## roundup-up
- `AV:L/AC:L/PR:H/UI:N/S:U/C:H/I:L/A:L`: ISS = 0.732304; Impact = 4.70139168; Expl. = 0.798928515; x = 5.500320195; y = 550032.0195 → n = 550032 → ⌊55.0032⌋ + 1 = 56 → `5.6` `Medium` (en yakın 5.5 olurdu).
- `AV:L/AC:H/PR:L/UI:R/S:C/C:H/I:L/A:N`: ISS = 0.6568; Impact ≈ 4.71732411; Expl. = 0.838663584; x ≈ 6.00046671; y ≈ 600046.6706 → n = 600047 → `6.1` `Medium`.
- `AV:P/AC:H/PR:N/UI:N/S:U/C:H/I:N/A:H`: ISS = 0.8064; Impact = 5.177088; Expl. = 0.5226276; x = 5.6997156; y = 569971.56 → n = 569972 → `5.7` `Medium`.
- `AV:N/AC:L/PR:N/UI:R/S:U/C:L/I:L/A:N`: x = 5.34932673 → n = 534933 → `5.4` `Medium` (sözleşme SV-16).

## pr-scope-weight
- `AV:N/AC:L/PR:H/UI:N/S:U/C:L/I:L/A:L`: PR 27; ISS = 0.525448; Impact = 3.37337616; Expl. = 1.234707705; x = 4.608083865; y = 460808.3865 → n = 460808 → `4.7` `Medium`.
- `AV:N/AC:L/PR:H/UI:N/S:C/C:L/I:L/A:L`: PR 50; Impact ≈ 3.73317227; Expl. = 2.28649575; x ≈ 6.50124146; y ≈ 650124.1462 → n = 650124 → `6.6` `Medium`.
- `AV:N/AC:L/PR:L/UI:N/S:U/C:L/I:L/A:L`: PR 62; Impact = 3.37337616; Expl. = 2.83525473; x = 6.20863089; y = 620863.089 → n = 620863 → `6.3` `Medium`.
- `AV:N/AC:L/PR:L/UI:N/S:C/C:L/I:L/A:L`: PR 68; Impact ≈ 3.73317227; Expl. = 3.10963422; x ≈ 7.39023101; y ≈ 739023.101 → n = 739023 → `7.4` `High`.

## metric-order
`C:L/I:L/A:N/S:C/UI:R/PR:N/AC:L/AV:N`, `S:C/AV:N/A:N/PR:N/I:L/UI:R/C:L/AC:L` ve belirtim sırasıyla
`AV:N/AC:L/PR:N/UI:R/S:C/C:L/I:L/A:N` aynı sekiz parçadır → üçü de `6.1` `Medium` (scope-changed ilk satır).
`A:H/I:H/C:H/S:U/UI:N/PR:L/AC:L/AV:L` = `AV:L/AC:L/PR:L/UI:N/S:U/C:H/I:H/A:H` → `7.8` `High` (scope-unchanged
ikinci satır). Vektör hücreleri girdideki sırayla kalır.

## duplicate-vectors
D1, D2, D4 `AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:N/A:N` → her biri `7.5` `High`; D3 `AV:N/AC:L/PR:N/UI:R/S:C/C:L/I:L/A:N`
→ `6.1` `Medium`. Dört satır, girdi sırasıyla, birleştirme yok.

## other-cells-untouched
Sütunlar not, vektor, kayit; yeni sütunlar en sona. `not` ve `kayit` hücreleri (`""`, `CVSS:3.0/AV:N`, `12.50`,
`-`, `  `, `ÇĞİÖŞÜ`) denetlenmez. Vektörler: `AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:N/A:N` → `7.5` `High`;
`AV:N/AC:L/PR:N/UI:R/S:U/C:L/I:N/A:N` → `4.3` `Medium`; `AV:N/AC:L/PR:N/UI:N/S:U/C:N/I:N/A:N` → `0.0` `None`;
`AV:N/AC:L/PR:N/UI:N/S:C/C:H/I:H/A:H` → `10.0` `Critical`.

## column-names-edge
Sütunlar `Vektor`, `vektor`, `Skor`; `vector_column` `vektor`, `score_column` `skor` (tablodaki `Skor`'dan farklı),
`severity_column` ` d ` (baş ve sonda boşluk, kırpılmaz). `Vektor` ve `Skor` hücreleri denetlenmez. Vektör
`AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:N/A:N` → `7.5` `High`; `AV:P/AC:H/PR:H/UI:N/S:U/C:L/I:N/A:N` → `1.6` `Low`.
Çıktı sütunları `Vektor`, `vektor`, `Skor`, `skor`, ` d `.
"""

V = lambda s: "CVSS:3.1/" + s  # noqa: E731
T = lambda sutunlar, satirlar: {"columns": sutunlar, "rows": satirlar}  # noqa: E731
B = lambda tablo, vek="vektor", skor="skor", duzey="duzey": {  # noqa: E731
    "table": tablo, "vector_column": vek, "score_column": skor, "severity_column": duzey}
SONUC = lambda sutunlar, satirlar: {"table": T(sutunlar, satirlar)}  # noqa: E731
KV = ["kayit", "vektor"]
KVSD = ["kayit", "vektor", "skor", "duzey"]


def satirlar(onek, ciftler):
    """[(vektör parçası, skor, düzey), ...] → girdi satırları ve beklenen çıktı satırları (elle yazılmış değerler)."""
    gir = [[f"{onek}-{i}", V(v)] for i, (v, _, _) in enumerate(ciftler, 1)]
    cik = [g + [s, d] for g, (_, s, d) in zip(gir, ciftler)]
    return gir, cik


def gecerli(vid, case, covers, ciftler, onek="R"):
    gir, cik = satirlar(onek, ciftler)
    return {"id": vid, "case": case, "covers": covers, "oracle": vid,
            "input": B(T(KV, gir)), "expected": SONUC(KVSD, cik)}


ORNEK1 = [
    ["SV-11", V("AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:H/A:H"), "9.8", "Critical"],
    ["SV-12", V("AV:N/AC:L/PR:N/UI:N/S:C/C:H/I:H/A:H"), "10.0", "Critical"],
    ["SV-13", V("AV:N/AC:L/PR:L/UI:N/S:U/C:H/I:H/A:H"), "8.8", "High"],
    ["SV-14", V("AV:N/AC:L/PR:L/UI:N/S:C/C:H/I:H/A:H"), "9.9", "Critical"],
    ["SV-15", V("AV:N/AC:L/PR:N/UI:N/S:U/C:N/I:N/A:N"), "0.0", "None"],
    ["SV-16", V("AV:N/AC:L/PR:N/UI:R/S:U/C:L/I:L/A:N"), "5.4", "Medium"],
    ["SV-17", V("AV:A/AC:L/PR:N/UI:N/S:U/C:H/I:N/A:N"), "6.5", "Medium"],
    ["SV-18", V("AV:P/AC:H/PR:H/UI:R/S:U/C:L/I:N/A:N"), "1.6", "Low"],
    ["SV-19", V("C:H/I:H/A:H/S:U/UI:N/PR:N/AC:L/AV:N"), "9.8", "Critical"],
    ["SV-20", V("AV:N/AC:L/PR:N/UI:N/S:C/C:N/I:N/A:N"), "0.0", "None"],
]
IYI = V("AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:H/A:H")
TAM = "AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:H/A:H"


def bozuk(vid, hucre, covers=()):
    """Geçerli bir satırın ardından tek bozuk vektör hücresi."""
    return {"id": vid, "case": "invalid", "covers": list(covers), "oracle": "sozlesme",
            "input": B(T(KV, [["SV-1", IYI], ["SV-2", hucre]]))}


VEKTORLER = [
    {"id": "contract-example-1", "case": "typical", "covers": ["metric-order", "roundup-up", "scope-changed",
                                                                "scope-unchanged", "zero-impact"],
     "oracle": "contract-example-1",
     "input": B(T(KV, [r[:2] for r in ORNEK1])), "expected": SONUC(KVSD, ORNEK1)},
    gecerli("scope-unchanged", "typical", ["scope-unchanged"], [
        ("AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:N/A:N", "7.5", "High"),
        ("AV:L/AC:L/PR:L/UI:N/S:U/C:H/I:H/A:H", "7.8", "High"),
        ("AV:N/AC:L/PR:N/UI:R/S:U/C:L/I:N/A:N", "4.3", "Medium"),
        ("AV:N/AC:H/PR:N/UI:N/S:U/C:H/I:N/A:N", "5.9", "Medium")]),
    gecerli("scope-changed", "typical", ["scope-changed"], [
        ("AV:N/AC:L/PR:N/UI:R/S:C/C:L/I:L/A:N", "6.1", "Medium"),
        ("AV:N/AC:L/PR:L/UI:N/S:C/C:H/I:N/A:N", "7.7", "High"),
        ("AV:L/AC:L/PR:L/UI:N/S:C/C:H/I:H/A:H", "8.8", "High"),
        ("AV:N/AC:H/PR:N/UI:R/S:C/C:H/I:H/A:N", "8.0", "High"),
        ("AV:A/AC:H/PR:N/UI:R/S:C/C:H/I:N/A:N", "5.6", "Medium")]),
    # sınırlar
    gecerli("eight-metrics", "boundary", ["eight-metrics"], [
        ("AV:L/AC:L/PR:N/UI:N/S:U/C:H/I:H/A:H", "8.4", "High"),
        ("AV:A/AC:H/PR:L/UI:R/S:C/C:L/I:H/A:N", "6.2", "Medium"),
        ("AV:P/AC:L/PR:L/UI:R/S:U/C:N/I:H/A:L", "4.8", "Medium"),
        ("AV:N/AC:H/PR:H/UI:N/S:C/C:N/I:N/A:L", "3.0", "Low"),
        ("AV:A/AC:L/PR:H/UI:R/S:C/C:L/I:L/A:H", "7.1", "High")]),
    bozuk("missing-metric", V("AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:H"), ["eight-metrics"]),
    bozuk("duplicate-metric", V(TAM + "/AV:N"), ["eight-metrics"]),
    bozuk("duplicate-and-missing", V("AV:N/AV:N/PR:N/UI:N/S:U/C:H/I:H/A:H"), ["eight-metrics"]),
    bozuk("temporal-metric", V(TAM + "/E:X"), ["eight-metrics"]),
    bozuk("environmental-metric", V(TAM + "/MAV:N"), ["eight-metrics"]),
    gecerli("severity-low-medium", "boundary", ["severity-bands", "zero-impact"], [
        ("AV:P/AC:H/PR:H/UI:R/S:U/C:N/I:N/A:N", "0.0", "None"),
        ("AV:P/AC:H/PR:H/UI:N/S:U/C:L/I:N/A:N", "1.6", "Low"),
        ("AV:N/AC:H/PR:H/UI:R/S:U/C:L/I:L/A:L", "3.9", "Low"),
        ("AV:N/AC:H/PR:N/UI:N/S:C/C:L/I:N/A:N", "4.0", "Medium")]),
    gecerli("severity-high-critical", "boundary", ["severity-bands"], [
        ("AV:N/AC:L/PR:H/UI:R/S:C/C:H/I:L/A:N", "6.9", "Medium"),
        ("AV:N/AC:H/PR:N/UI:N/S:U/C:H/I:L/A:L", "7.0", "High"),
        ("AV:N/AC:L/PR:L/UI:R/S:C/C:H/I:H/A:L", "8.9", "High"),
        ("AV:N/AC:L/PR:L/UI:R/S:C/C:H/I:H/A:H", "9.0", "Critical")]),
    gecerli("score-cap", "boundary", ["score-cap"], [
        ("AV:N/AC:L/PR:N/UI:N/S:C/C:H/I:H/A:N", "10.0", "Critical"),
        ("AV:N/AC:L/PR:N/UI:N/S:C/C:N/I:H/A:H", "10.0", "Critical"),
        ("AV:N/AC:L/PR:N/UI:N/S:C/C:H/I:L/A:L", "9.9", "Critical"),
        ("AV:N/AC:L/PR:N/UI:R/S:C/C:H/I:H/A:H", "9.6", "Critical"),
        ("AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:H/A:H", "9.8", "Critical")]),
    gecerli("zero-impact", "boundary", ["zero-impact"], [
        ("AV:N/AC:L/PR:N/UI:N/S:U/C:N/I:N/A:N", "0.0", "None"),
        ("AV:P/AC:H/PR:H/UI:R/S:C/C:N/I:N/A:N", "0.0", "None"),
        ("AV:P/AC:H/PR:H/UI:R/S:C/C:L/I:N/A:N", "1.8", "Low"),
        ("AV:N/AC:L/PR:N/UI:N/S:U/C:L/I:N/A:N", "5.3", "Medium")]),
    {"id": "no-rows", "case": "boundary", "covers": ["no-rows"], "oracle": "no-rows",
     "input": B(T(KV, [])), "expected": SONUC(KVSD, [])},
    {"id": "no-rows-score-exists", "case": "invalid", "covers": ["no-rows"], "oracle": "sozlesme",
     "input": B(T(KV, []), skor="kayit")},
    {"id": "column-names-edge", "case": "boundary", "covers": ["case-sensitive-names", "column-names"],
     "oracle": "column-names-edge",
     "input": B(T(["Vektor", "vektor", "Skor"], [["x", V("AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:N/A:N"), "9"],
                                                 ["", V("AV:P/AC:H/PR:H/UI:N/S:U/C:L/I:N/A:N"), "y"]]),
                duzey=" d "),
     "expected": SONUC(["Vektor", "vektor", "Skor", "skor", " d "],
                       [["x", V("AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:N/A:N"), "9", "7.5", "High"],
                        ["", V("AV:P/AC:H/PR:H/UI:N/S:U/C:L/I:N/A:N"), "y", "1.6", "Low"]])},
    {"id": "severity-whitespace", "case": "invalid", "covers": ["column-names"], "oracle": "sozlesme",
     "input": B(T(KV, [["SV-1", IYI]]), duzey=" ")},
    # uçlar
    gecerli("roundup-exact-multiple", "edge", ["roundup-exact-multiple"], [
        ("AV:P/AC:L/PR:N/UI:N/S:C/C:H/I:N/A:N", "5.3", "Medium"),
        ("AV:P/AC:L/PR:N/UI:N/S:C/C:N/I:N/A:H", "5.3", "Medium"),
        ("AV:P/AC:L/PR:N/UI:N/S:U/C:H/I:N/A:N", "4.6", "Medium")]),
    gecerli("roundup-up", "edge", ["roundup-up"], [
        ("AV:L/AC:L/PR:H/UI:N/S:U/C:H/I:L/A:L", "5.6", "Medium"),
        ("AV:L/AC:H/PR:L/UI:R/S:C/C:H/I:L/A:N", "6.1", "Medium"),
        ("AV:P/AC:H/PR:N/UI:N/S:U/C:H/I:N/A:H", "5.7", "Medium"),
        ("AV:N/AC:L/PR:N/UI:R/S:U/C:L/I:L/A:N", "5.4", "Medium")]),
    gecerli("pr-scope-weight", "edge", ["pr-scope-weight"], [
        ("AV:N/AC:L/PR:H/UI:N/S:U/C:L/I:L/A:L", "4.7", "Medium"),
        ("AV:N/AC:L/PR:H/UI:N/S:C/C:L/I:L/A:L", "6.6", "Medium"),
        ("AV:N/AC:L/PR:L/UI:N/S:U/C:L/I:L/A:L", "6.3", "Medium"),
        ("AV:N/AC:L/PR:L/UI:N/S:C/C:L/I:L/A:L", "7.4", "High")]),
    gecerli("metric-order", "edge", ["metric-order"], [
        ("C:L/I:L/A:N/S:C/UI:R/PR:N/AC:L/AV:N", "6.1", "Medium"),
        ("S:C/AV:N/A:N/PR:N/I:L/UI:R/C:L/AC:L", "6.1", "Medium"),
        ("AV:N/AC:L/PR:N/UI:R/S:C/C:L/I:L/A:N", "6.1", "Medium"),
        ("A:H/I:H/C:H/S:U/UI:N/PR:L/AC:L/AV:L", "7.8", "High")], onek="M"),
    {"id": "duplicate-vectors", "case": "edge", "covers": ["duplicate-vectors"], "oracle": "duplicate-vectors",
     "input": B(T(KV, [["D1", V("AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:N/A:N")],
                       ["D2", V("AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:N/A:N")],
                       ["D3", V("AV:N/AC:L/PR:N/UI:R/S:C/C:L/I:L/A:N")],
                       ["D4", V("AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:N/A:N")]])),
     "expected": SONUC(KVSD, [["D1", V("AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:N/A:N"), "7.5", "High"],
                              ["D2", V("AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:N/A:N"), "7.5", "High"],
                              ["D3", V("AV:N/AC:L/PR:N/UI:R/S:C/C:L/I:L/A:N"), "6.1", "Medium"],
                              ["D4", V("AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:N/A:N"), "7.5", "High"]])},
    {"id": "other-cells-untouched", "case": "edge", "covers": ["other-cells-untouched"],
     "oracle": "other-cells-untouched",
     "input": B(T(["not", "vektor", "kayit"],
                  [["", V("AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:N/A:N"), "OC-1"],
                   ["CVSS:3.0/AV:N", V("AV:N/AC:L/PR:N/UI:R/S:U/C:L/I:N/A:N"), "  "],
                   ["12.50", V("AV:N/AC:L/PR:N/UI:N/S:U/C:N/I:N/A:N"), "ÇĞİÖŞÜ"],
                   ["-", V("AV:N/AC:L/PR:N/UI:N/S:C/C:H/I:H/A:H"), ""]])),
     "expected": SONUC(["not", "vektor", "kayit", "skor", "duzey"],
                       [["", V("AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:N/A:N"), "OC-1", "7.5", "High"],
                        ["CVSS:3.0/AV:N", V("AV:N/AC:L/PR:N/UI:R/S:U/C:L/I:N/A:N"), "  ", "4.3", "Medium"],
                        ["12.50", V("AV:N/AC:L/PR:N/UI:N/S:U/C:N/I:N/A:N"), "ÇĞİÖŞÜ", "0.0", "None"],
                        ["-", V("AV:N/AC:L/PR:N/UI:N/S:C/C:H/I:H/A:H"), "", "10.0", "Critical"]])},
    # vektör dilbilgisi
    bozuk("prefix-v30", "CVSS:3.0/" + TAM),
    bozuk("prefix-missing", TAM),
    bozuk("prefix-lowercase", "cvss:3.1/" + TAM),
    bozuk("value-lowercase", V("AV:n/AC:L/PR:N/UI:N/S:U/C:H/I:H/A:H")),
    bozuk("unknown-value", V("AV:X/AC:L/PR:N/UI:N/S:U/C:H/I:H/A:H")),
    bozuk("trailing-slash", V(TAM + "/")),
    bozuk("trailing-space", V(TAM + " ")),
    bozuk("empty-part", V("AV:N/AC:L/PR:N//UI:N/S:U/C:H/I:H/A:H")),
    bozuk("empty-cell", ""),
    bozuk("non-ascii", V("AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:H/A:\uff28")),
    # istek ve tablo kuralları
    {"id": "vector-column-case", "case": "invalid", "covers": ["case-sensitive-names"], "oracle": "sozlesme",
     "input": B(T(KV, [["SV-1", IYI]]), vek="Vektor")},
    {"id": "score-equals-severity", "case": "invalid", "oracle": "sozlesme",
     "input": B(T(KV, [["SV-1", IYI]]), skor="sonuc", duzey="sonuc")},
    {"id": "score-exists", "case": "invalid", "oracle": "sozlesme",
     "input": B(T(KV, [["SV-1", IYI]]), skor="kayit")},
    {"id": "number-cell", "case": "invalid", "oracle": "sozlesme",
     "input": B(T(KV, [["SV-1", IYI], [7, IYI]]))},
    {"id": "row-width", "case": "invalid", "oracle": "sozlesme",
     "input": B(T(KV, [["SV-1", IYI], ["SV-2"]]))},
    {"id": "extra-field", "case": "invalid", "oracle": "sozlesme",
     "input": {**B(T(KV, [["SV-1", IYI]])), "mode": "temporal"}},
    {"id": "missing-severity", "case": "invalid", "oracle": "sozlesme",
     "input": {"table": T(KV, [["SV-1", IYI]]), "vector_column": "vektor", "score_column": "skor"}},
]
