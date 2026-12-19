# bond-duration 0.1.0 sözleşmesi

Görev: her satırda (bir tahvil, kupon tarihinde değerleme) nominal, yıllık kupon oranı, yıllık nominal getiri ve kalan kupon dönemi sayısından fiyatı, Macaulay süresini ve düzeltilmiş süreyi kesin rasyonel hesapla bulur ve üç yeni sütun olarak en sona ekler. Kaynak: genel tahvil matematiğinin bugünkü değer toplamı olarak fiyat tanımı ve Macaulay süresinin genel tanımı (nakit akışı zamanlarının, akışların bugünkü değerleriyle ağırlıklı ortalaması), düzeltilmiş sürenin Macaulay süresi / (1 + dönemlik getiri) tanımı; aynı tanımlar ABD hükümeti belgesi Federal Reserve "Commercial Bank Examination Manual", faiz oranı riski yönetimi bölümünde (kamu malı) yer alır, fiyat ilişkisinin kamu malı bir tanımı 31 CFR Part 356 Ek B'dedir. Hiçbir metin, tablo ya da kod kopyalanmamıştır; tanımlar bu sözleşmenin kendi sözleriyledir.

Bu beceri yatırım tavsiyesi, alım-satım emri ya da SPK lisanslı yatırım danışmanlığı değildir; yalnız verilen getiri ve nakit akışı varsayımıyla aritmetik yapar.

Girdi: `{"table": ortak tablo, "id_column": ad, "face_column": ad, "coupon_rate_column": ad, "yield_column": ad, "periods_column": ad, "frequency": tam sayı, "price_column": ad, "macaulay_column": ad, "modified_column": ad, "decimals": tam sayı, "factor_decimals": tam sayı}`; on iki alanın hepsi zorunludur, başka alan yok.

## Kapsam

- Model: değerleme bir kupon ödeme tarihinde, o günün kuponu ödendikten hemen sonra yapılır. Kalan n kuponun ilki bir dönem sonra, sonrakiler birer dönem arayla ödenir; anapara son kuponla birlikte ödenir. Birikmiş faiz sıfırdır.
- F nominal, c yıllık kupon oranı, y yıllık nominal getiri (f kez bileşik), f yılda kupon sayısı (`frequency`), n kalan kupon dönemi. Dönem kuponu C = c × F / f. Nakit akışı CF_k = C (k = 1 … n − 1), CF_n = C + F. İskonto çarpanı v = 1 / (1 + y/f).
- Fiyat: P = Σ_{k=1..n} CF_k × v^k.
- Macaulay süresi (yıl): D_mac = Σ_{k=1..n} (k / f) × CF_k × v^k / P.
- Düzeltilmiş süre (yıl): D_mod = D_mac / (1 + y/f).
- Fiyat nominalle aynı ölçektedir (nominal `100` ise 100 nominalin fiyatı). Süreler nominalden bağımsızdır.
- Kapsam dışı: konveksite, etkin (opsiyon ayarlı) süre, anahtar vade süreleri, DV01 ve fiyat duyarlılığı tahmini, opsiyonlu (çağrılabilir, satılabilir) tahvil, değişken ya da enflasyona bağlı kupon, amortismanlı anapara, birikmiş faiz ve kirli fiyat, iki kupon arasında değerleme, gün sayım kuralı, vergi. Getiriden fiyat değil fiyattan getiri gerekiyorsa `bond-ytm` becerisi kullanılır.

## Girdi kuralları

- Ortak tablo: `{"columns": [ad, ...], "rows": [[hücre, ...], ...]}`. Sütun adları boş olmayan, birbirinden farklı JSON metinleridir; her satır başlık genişliğindedir; bütün hücreler (adı geçmeyen sütunlarda da) JSON metnidir. Metin olmayan hücre (sayı, `null`, `true`) girdiyi geçersiz yapar.
- Adlar birebir dizgidir: kırpma ve Unicode normalleştirmesi yok, harf duyarlı (`Getiri` ≠ `getiri`); yalnız `""` boş sayılır ve geçersizdir; yalnız boşluktan oluşan ad (`" "`) geçerli bir addır ve birebir eşleşir (`" "` ≠ `"  "`).
- Beş girdi sütunu (`id_column`, `face_column`, `coupon_rate_column`, `yield_column`, `periods_column`) tabloda vardır ve birbirinden farklıdır. Üç yeni sütun (`price_column`, `macaulay_column`, `modified_column`) tabloda yoktur ve birbirinden farklıdır.
- Kimlik hücresi `""` olamaz; kimlikler birbirinden farklıdır (birebir dizgi eşitliği; yinelenen kimlik geçersiz). Kimliğin içeriği başka kurala bağlı değildir.
- Nominal hücresi ondalık metin ve > 0.
- Kupon oranı hücresi ondalık metin ve 0 ≤ c ≤ 1, iki uç dahil (`"0"`, `"-0"`, `"1"` geçerli; `"1.00000001"`, `"-0.01"`, `"6%"` geçersiz). Sıfır kuponlu tahvil geçerlidir (D_mac = n / f).
- Getiri hücresi ondalık metin ve y > −`frequency` (yani 1 + y/f > 0); sıfır ve eksi getiri bu sınırın üstünde geçerlidir (`frequency` 2 iken `"-1.99"` geçerli, `"-2"` geçersiz). Üst sınır yoktur; yazılacak değer 32 tam basamağı aşarsa aşağıdaki kural uygulanır.
- Kalan dönem hücresi tam sayı metni: `^[1-9][0-9]{0,3}$` ve değeri 1–1200 (`1200` geçerli; `1201`, `0`, `012`, `4.0`, `+4`, `" 4"`, `""` geçersiz).
- `frequency` JSON tam sayısıdır ve yalnız 1, 2, 4 ya da 12 olabilir (`3`, `2.0`, `"2"`, `true` geçersiz). Bütün satırlara aynı sıklık uygulanır.
- `decimals` (fiyat sütununun kesir basamağı) JSON tam sayısıdır, 0–8. `factor_decimals` (iki süre sütununun kesir basamağı) JSON tam sayısıdır, 1–8. `2.0`, `"2"`, `true` geçersizdir. `frequency`, `decimals` ve `factor_decimals` satır olmasa da doğrulanır.
- Ondalık metin deseni `^-?[0-9]{1,32}(\.[0-9]{1,8})?$` (nokta ayraç; binlik ayraç, boşluk, `+` ve üs yok; `-0` sıfırdır). Boş hücre (`""`) ve boşluk içeren hücre ondalık değildir, geçersizdir.
- Adı geçmeyen sütunların içeriği denetlenmez ve olduğu gibi kopyalanır.

## Hesap

- Bütün aritmetik kesin kesirle (Fraction) yapılır: v, P, D_mac ve D_mod kesin rasyoneldir. Kayan nokta ve yaklaşık Decimal hesabı kullanılmaz. Ara sonuçlar yuvarlanmaz.
- Bütün nakit akışları ≥ 0, CF_n ≥ F > 0 ve v > 0 olduğundan P > 0'dır; bölme her zaman tanımlıdır. D_mac, 1/f ile n/f arasındadır.
- D_mod, yuvarlanmış D_mac'tan değil kesin D_mac'tan hesaplanır.
- Yazım: P kesin değerinden `decimals` kesir basamağına, D_mac ve D_mod kendi kesin değerlerinden `factor_decimals` kesir basamağına ayrı ayrı `half_up` (tam yarıda sıfırdan uzağa: `1.234565`→`1.23457`) ile yuvarlanır ve her zaman tam basamakla yazılır (`decimals` 0 ise fiyat noktasız yazılır). Değerler artı olduğundan eksi işaret çıkmaz; çok küçük artı fiyat sıfıra yuvarlanırsa `0.00…` yazılır, `-0` yazılmaz.
- 32 tam basamak sınırı: yuvarlanmış üç değerden biri ondalık metin desenine sığmazsa (ör. getiri −f'ye çok yakın, 1200 dönemli tahvilde v^n çok büyük) bütün girdi geçersizdir.
- Öneri (bağlayıcı değil): y ≠ 0 iken Σ v^k için geometrik toplam kapalı biçimi kullanılabilir; sonuç aynıdır.
- Belirlenimli: saat, yerel ayar ya da ortam kullanılmaz; aynı girdi her işletim sisteminde bayt bayt aynı çıktıyı verir.

## Çıkış

- Başarı: `{"ok":true,"result":{"table":{"columns":[...],"rows":[...]}}}`, çıkış 0.
- Sütun sırası: girdi sütunları kendi sıralarıyla, sonra sırayla `price_column`, `macaulay_column`, `modified_column`. Satır sırası ve bütün girdi hücreleri bayt bayt değişmez.
- Satırsız tablo (`"rows": []`): alanlar yine doğrulanır; yalnız üç sütun adı eklenir, satırsız sonuç döner.
- Kurala uymayan tek bir hücre bütün girdiyi INVALID_INPUT yapar; kısmi sonuç yazılmaz.
- Hata: şemaya ya da bu koşullara uymayan girdi `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2.
- Zincir: tablo `csv-table-read` ile okunur; sonuç `table-column-multiply`, `table-group-sum`, `table-sort-rows`, `table-xlsx-write` gibi ortak tablo becerilerine aynen verilebilir.

## Örnekler (elle hesaplanmış)

### Örnek 1: yıllık kupon (`frequency` 1), `decimals` 4, `factor_decimals` 6

Girdi:

```json
{"table":{"columns":["kod","nominal","kupon","getiri","donem","not"],"rows":[["Z3","100","0","0.1","3","sifir kupon"],["K2","100","0.1","0.1","2",""],["N2","100","0.06","-0.01","2","eksi getiri"],["S4","100","0.08","0","4",""]]},"id_column":"kod","face_column":"nominal","coupon_rate_column":"kupon","yield_column":"getiri","periods_column":"donem","frequency":1,"price_column":"fiyat","macaulay_column":"macaulay","modified_column":"duzeltilmis","decimals":4,"factor_decimals":6}
```

Elle hesap:

- Z3: tek akış 100, k = 3. P = 100 / 1.331 = 75.13148… → `75.1315`. D_mac = 3 tam → `3.000000`. D_mod = 3 / 1.1 = 2.7272727… → `2.727273`.
- K2: akışlar 10, 110. PV: 10/1.1 = 9.090909…, 110/1.21 = 90.909090… → P = 100 → `100.0000`. D_mac = (1 × 9.090909… + 2 × 90.909090…) / 100 = 1.9090909… (tam 21/11) → `1.909091`. D_mod = (21/11) / 1.1 = 210/121 = 1.7355371… → `1.735537`.
- N2: v = 1/0.99. PV: 6/0.99 = 6.060606…, 106/0.9801 = 108.152229… → P = 114.212835… → `114.2128`. D_mac = (6.060606… + 2 × 108.152229…) / 114.212835… = 1.9469358… → `1.946936`. D_mod = 1.9469358… / 0.99 = 1.9666018… → `1.966602`.
- S4: y = 0, v = 1. P = 8 + 8 + 8 + 108 = 132 → `132.0000`. D_mac = (8 + 16 + 24 + 432) / 132 = 480/132 = 40/11 = 3.6363636… → `3.636364`. D_mod = D_mac / 1 → `3.636364`.

Çıktı:

```json
{"ok":true,"result":{"table":{"columns":["kod","nominal","kupon","getiri","donem","not","fiyat","macaulay","duzeltilmis"],"rows":[["Z3","100","0","0.1","3","sifir kupon","75.1315","3.000000","2.727273"],["K2","100","0.1","0.1","2","","100.0000","1.909091","1.735537"],["N2","100","0.06","-0.01","2","eksi getiri","114.2128","1.946936","1.966602"],["S4","100","0.08","0","4","","132.0000","3.636364","3.636364"]]}}}
```

### Örnek 2: yarıyıllık kupon (`frequency` 2), `decimals` 2, `factor_decimals` 4

Girdi:

```json
{"table":{"columns":["id","nom","c","y","n"],"rows":[["B-A","1000","0.06","0.08","4"]]},"id_column":"id","face_column":"nom","coupon_rate_column":"c","yield_column":"y","periods_column":"n","frequency":2,"price_column":"p","macaulay_column":"dmac","modified_column":"dmod","decimals":2,"factor_decimals":4}
```

Elle hesap: dönem kuponu 0.06 × 1000 / 2 = 30, dönemlik getiri 0.04, v = 1/1.04. Akışlar 30, 30, 30, 1030.

- PV: 28.846154, 27.736686, 26.669891, 880.448317 (6 basamakta) → P = 963.701048… → `963.70`.
- Zaman ağırlıklı PV (k/2 yıl): 14.423077, 27.736686, 40.004836, 1760.896634 → toplam 1843.061233… → D_mac = 1843.061233… / 963.701048… = 1.9124823… → `1.9125`.
- D_mod = 1.9124823… / 1.04 = 1.8389253… → `1.8389`.

Çıktı:

```json
{"ok":true,"result":{"table":{"columns":["id","nom","c","y","n","p","dmac","dmod"],"rows":[["B-A","1000","0.06","0.08","4","963.70","1.9125","1.8389"]]}}}
```

### Geçersiz örnekler

Hepsi `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2:

- Getiri `"-1"` ve `frequency` 1 (1 + y/f = 0); getiri `""`; kupon `"1.2"`; nominal `"0"`; dönem `"0"`, `"1201"` ya da `"4.0"`.
- `frequency` `3`; `decimals` `9`; `factor_decimals` `0`; iki satırda aynı kimlik; `price_column` ile `modified_column` aynı ad; `macaulay_column` tabloda zaten var; `yield_column` ile `coupon_rate_column` aynı sütun.
