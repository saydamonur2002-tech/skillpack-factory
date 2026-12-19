# bond-ytm 0.1.0 sözleşmesi

Görev: her satırda (bir tahvil, kupon tarihinde değerleme) temiz fiyat, nominal, yıllık kupon oranı ve kalan kupon dönemi sayısından vadeye kadar getiriyi (yıllık nominal oran, kesir) kesin yöntemle bulur ve tek yeni sütun olarak en sona ekler. Kaynak: genel tahvil matematiğinin fiyat-getiri denklemi (kalan kuponların ve anaparanın dönemlik getiriyle iskonto edilmiş bugünkü değerlerinin toplamı); aynı ilişkinin kamu malı bir tanımı ABD Hazinesi ihale yönetmeliği 31 CFR Part 356 Ek B'deki (ABD hükümeti metni) not ve tahvil fiyat formülüdür, bu beceri onun birikmiş faizsiz, kupon tarihindeki özel hâlini kullanır. Hiçbir metin, tablo ya da kod kopyalanmamıştır; tanımlar bu sözleşmenin kendi sözleriyledir.

Bu beceri yatırım tavsiyesi, alım-satım emri ya da SPK lisanslı yatırım danışmanlığı değildir; yalnız verilen fiyat ve nakit akışı varsayımıyla aritmetik yapar.

Girdi: `{"table": ortak tablo, "id_column": ad, "price_column": ad, "face_column": ad, "coupon_rate_column": ad, "periods_column": ad, "frequency": tam sayı, "lower_rate": ondalık metin, "upper_rate": ondalık metin, "output_column": ad, "decimals": tam sayı}`; on bir alanın hepsi zorunludur, başka alan yok.

## Kapsam

- Model: değerleme bir kupon ödeme tarihinde, o günün kuponu ödendikten hemen sonra yapılır. Kalan n kuponun ilki bir dönem sonra, sonrakiler birer dönem arayla ödenir; anapara son kuponla birlikte ödenir. Bu yüzden birikmiş faiz sıfırdır ve temiz fiyat kirli fiyata eşittir.
- F nominal, c yıllık kupon oranı, f yılda kupon sayısı (`frequency`), n kalan kupon dönemi. Dönem kuponu C = c × F / f. y yıllık nominal getiridir (f kez bileşik), dönemlik getiri y / f'dir.
- Fiyat fonksiyonu: P(y) = Σ_{k=1..n} C / (1 + y/f)^k + F / (1 + y/f)^n, y > −f için.
- Vadeye kadar getiri y*, P(y*) = fiyat denkleminin köküdür. Bütün nakit akışları ≥ 0 ve F > 0 olduğundan P, y > −f için kesin azalandır; kök varsa tektir.
- Oran kesir olarak yazılır, yüzde olarak değil (`0.0997` = %9,97).
- Kapsam dışı: birikmiş faiz, kirli fiyat, iki kupon arasında değerleme, ilk ya da son dönemin farklı uzunlukta olması, gün sayım kuralı, takvim ve iş günü kaydırması, vergi, komisyon, opsiyonlu (çağrılabilir, satılabilir) tahvil, değişken ya da enflasyona bağlı kupon, amortismanlı anapara ve getiri eğrisi. Beceri yalnız yukarıdaki denklemi çözer; kirli fiyattan temiz fiyata geçiş gibi adımlar zincirde başka becerinin işidir.

## Girdi kuralları

- Ortak tablo: `{"columns": [ad, ...], "rows": [[hücre, ...], ...]}`. Sütun adları boş olmayan, birbirinden farklı JSON metinleridir; her satır başlık genişliğindedir; bütün hücreler (adı geçmeyen sütunlarda da) JSON metnidir. Metin olmayan hücre (sayı, `null`, `true`) girdiyi geçersiz yapar.
- Adlar birebir dizgidir: kırpma ve Unicode normalleştirmesi yok, harf duyarlı (`Fiyat` ≠ `fiyat`); yalnız `""` boş sayılır ve geçersizdir; yalnız boşluktan oluşan ad (`" "`) geçerli bir addır ve birebir eşleşir (`" "` ≠ `"  "`).
- Beş girdi sütunu (`id_column`, `price_column`, `face_column`, `coupon_rate_column`, `periods_column`) tabloda vardır ve birbirinden farklıdır. `output_column` tabloda yoktur.
- Kimlik hücresi `""` olamaz; kimlikler birbirinden farklıdır (birebir dizgi eşitliği; yinelenen kimlik geçersiz). Kimliğin içeriği başka kurala bağlı değildir (`" "` geçerli bir kimliktir).
- Fiyat hücresi ondalık metin ve > 0. Fiyat, aynı satırdaki nominalle aynı ölçekte verilir: fiyat 100 nominal başına kotasyonsa nominal `100` yazılır; nominal `1000` ise fiyat da 1000 nominalin fiyatıdır. Beceri ölçek dönüşümü yapmaz.
- Nominal hücresi ondalık metin ve > 0.
- Kupon oranı hücresi ondalık metin ve 0 ≤ c ≤ 1, iki uç dahil (`"0"`, `"-0"`, `"1"` geçerli; `"1.00000001"`, `"-0.01"`, `"6%"` geçersiz). Sıfır kuponlu tahvil geçerlidir.
- Kalan dönem hücresi tam sayı metni: `^[1-9][0-9]{0,3}$` ve değeri 1–1200 (`1200` geçerli; `1201`, `0`, `012`, `6.0`, `+6`, `" 6"`, `""` geçersiz).
- `frequency` JSON tam sayısıdır ve yalnız 1, 2, 4 ya da 12 olabilir (`3`, `2.0`, `"2"`, `true` geçersiz). Bütün satırlara aynı sıklık uygulanır; farklı sıklıktaki tahviller zincirde ayrı çağrılarla işlenir.
- `lower_rate` ve `upper_rate` ondalık metindir ve −`frequency` < `lower_rate` < `upper_rate` ≤ 100 olmalıdır (eşitlik geçersiz; `frequency` 2 iken `"-2"` geçersiz, `"-1.99999999"` geçerli).
- `decimals` JSON tam sayısıdır, 1–8 (`0`, `9`, `6.0`, `"6"`, `true` geçersiz).
- `frequency`, `lower_rate`, `upper_rate` ve `decimals` satır olmasa da doğrulanır.
- Ondalık metin deseni `^-?[0-9]{1,32}(\.[0-9]{1,8})?$` (nokta ayraç; binlik ayraç, boşluk, `+` ve üs yok; `-0` sıfırdır). Boş hücre (`""`) ve boşluk içeren hücre ondalık değildir, geçersizdir.
- Kök arama aralığı: kök `lower_rate` ile `upper_rate` arasında (iki uç dahil) olmalıdır, yani P(`upper_rate`) ≤ fiyat ≤ P(`lower_rate`). Bir satırda bu sağlanmazsa (fiyat çok yüksek ya da çok düşük) bütün girdi geçersizdir. Kök tektir, bu yüzden "birden çok kök" durumu doğmaz.
- Adı geçmeyen sütunların içeriği denetlenmez ve olduğu gibi kopyalanır.

## Hesap

- Bütün değerler kesin rasyonel sayılardır (Fraction). Kayan nokta ve yaklaşık Decimal hesabı kullanılmaz.
- g(y) = P(y) − fiyat. P azalan olduğundan, q > −f rasyoneli için: g(q) ≥ 0 ⟺ q ≤ y*; g(q) > 0 ⟺ q < y*; g(q) = 0 ⟺ q = y*. Her işaret sınaması kesin yapılır.
- Bağlayıcı sonuç: yazılan değer y*'ın `decimals` kesir basamağına `half_up` (tam yarıda sıfırdan uzağa) yuvarlanmışıdır. s = 10^−`decimals` olmak üzere yazılan değer m·s'dir; m tam sayısı:
  - y* ≥ 0 ise (m − ½)·s ≤ y* < (m + ½)·s;
  - y* < 0 ise (m − ½)·s < y* ≤ (m + ½)·s.
- Yöntem (ızgaranın yarım noktalarında işaret testi ve tam sayı aralığında ikiye bölme; kesin olduğundan sonuç kök tam bir yarım noktadaysa da yukarıdaki tanıma eşittir). L = `lower_rate` × 10^`decimals`, U = `upper_rate` × 10^`decimals` (kesin):
  1. Önce aralık denetimi: g(`lower_rate`) ≥ 0 ve g(`upper_rate`) ≤ 0 değilse girdi geçersizdir.
  2. g(0) ≥ 0 ise (y* ≥ 0): lo = 0, hi = ⌈U⌉ + 1. hi − lo > 1 oldukça: mid = ⌊(lo + hi) / 2⌋; g((mid − ½)·s) ≥ 0 ise lo = mid, değilse hi = mid. Sonuç m = lo. (Başlangıçta lo için sınama yapılmaz, (−½)·s < 0 ≤ y*'dır; hi için de yapılmaz, (⌈U⌉ + ½)·s > `upper_rate` ≥ y*'dır.)
  3. g(0) < 0 ise (y* < 0): lo = ⌊L⌋ − 1, hi = 0. hi − lo > 1 oldukça: mid = ⌊(lo + hi) / 2⌋ (eksi sayılarda da aşağı yuvarlayan tam bölme); g((mid + ½)·s) ≤ 0 ise hi = mid, değilse lo = mid. Sonuç m = hi. (Başlangıç uçları sınanmaz: (⌊L⌋ − ½)·s < `lower_rate` ≤ y* ve (½)·s > 0 > y*.) Sınanan her nokta (⌊L⌋ + ½)·s ≥ −f + s/2 > −f'dir, yani P tanımlıdır.
- Öneri (bağlayıcı değil, sonucu değiştirmez): q = a/b (b > 0) noktasında 1 + q/f = (f·b + a)/(f·b) yazılıp g(q)'nun işareti, payda (f·b + a)^n ile çarpılmış tam sayı ifadesinin işaretinden bulunabilir; P için geometrik toplam kapalı biçimi (y ≠ 0 iken Σ_{k=1..n} v^k = (1 − v^n) / (y/f), v = 1/(1 + y/f)) kullanılabilir. n ≤ 1200 ve `upper_rate` ≤ 100 sınırları, bu kesin aramanın 10 s içinde bitmesi içindir.
- Yazım: tam `decimals` kesir basamağıyla yazılır; negatif sıfır yazılmaz (y* ∈ (−½·s, 0) ise `0.000…`). |y*| ≤ 100 olduğundan değer her zaman 32 tam basamak sınırına sığar.
- Belirlenimli: saat, yerel ayar ya da ortam kullanılmaz; aynı girdi her işletim sisteminde bayt bayt aynı çıktıyı verir.

## Çıkış

- Başarı: `{"ok":true,"result":{"table":{"columns":[...],"rows":[...]}}}`, çıkış 0.
- Sütun sırası: girdi sütunları kendi sıralarıyla, sonra `output_column`. Satır sırası ve bütün girdi hücreleri bayt bayt değişmez.
- Satırsız tablo (`"rows": []`): alanlar yine doğrulanır; yalnız `output_column` adı eklenir, satırsız sonuç döner.
- Kurala uymayan tek bir hücre ya da tek bir satırın aralık dışı kökü bütün girdiyi INVALID_INPUT yapar; kısmi sonuç yazılmaz.
- Hata: şemaya ya da bu koşullara uymayan girdi `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2.
- Zincir: tablo `csv-table-read` ile okunur; sonuç `table-sort-rows`, `table-threshold-flag`, `table-join`, `table-xlsx-write` gibi ortak tablo becerilerine aynen verilebilir.

## Örnekler (elle hesaplanmış)

### Örnek 1: yarıyıllık kupon (`frequency` 2), `decimals` 6

Girdi:

```json
{"table":{"columns":["kod","fiyat","nominal","kupon","donem","not"],"rows":[["T1","100","100","0.06","10","par"],["T2","950","1000","0.08","6",""],["T3","1020","1000","0.08","6","x"],["T4","81","100","0","2","sifir kupon"]]},"id_column":"kod","price_column":"fiyat","face_column":"nominal","coupon_rate_column":"kupon","periods_column":"donem","frequency":2,"lower_rate":"0","upper_rate":"1","output_column":"vkg","decimals":6}
```

Elle hesap:

- T1: dönem kuponu 0.06 × 100 / 2 = 3. y = 0.06'da dönemlik getiri 0.03 = kupon/nominal, her dönem kupon getiriye eşit, P = 100 = fiyat → y* = 0.06 tam → `0.060000`.
- T2: kupon 0.08 × 1000 / 2 = 40, n = 6. P(0) = 6 × 40 + 1000 = 1240 ≥ 950 → y* ≥ 0. P(0.0996915) ≈ 950.0013 > 950 ve P(0.0996925) ≈ 949.9989 < 950 → (m − ½)·s ≤ y* < (m + ½)·s, m = 99692 → `0.099692` (y* ≈ 0.0996920464).
- T3: P(0.0724625) ≈ 1020.0010 > 1020 ve P(0.0724635) ≈ 1019.9983 < 1020 → `0.072463` (y* ≈ 0.0724628791).
- T4: sıfır kupon, P(y) = 100 / (1 + y/2)^2 = 81 → 1 + y/2 = 10/9 → y* = 2/9 = 0.222222… → `0.222222`.
- Aralık denetimi: her satırda P(1) < fiyat ≤ P(0) (ör. T4: P(1) = 100 / 2.25 ≈ 44.44 ≤ 81 ≤ 100).
- "not" sütunu denetlenmeden kopyalanır.

Çıktı:

```json
{"ok":true,"result":{"table":{"columns":["kod","fiyat","nominal","kupon","donem","not","vkg"],"rows":[["T1","100","100","0.06","10","par","0.060000"],["T2","950","1000","0.08","6","","0.099692"],["T3","1020","1000","0.08","6","x","0.072463"],["T4","81","100","0","2","sifir kupon","0.222222"]]}}}
```

### Örnek 2: kök tam yarım noktada, artı ve eksi (`frequency` 1, `decimals` 2)

Girdi:

```json
{"table":{"columns":["kod","fiyat","nominal","kupon","donem"],"rows":[["Y1","100","112.5","0","1"],["Y2","100","87.5","0","1"]]},"id_column":"kod","price_column":"fiyat","face_column":"nominal","coupon_rate_column":"kupon","periods_column":"donem","frequency":1,"lower_rate":"-0.9","upper_rate":"0.9","output_column":"y","decimals":2}
```

Elle hesap:

- Y1: 100 = 112.5 / (1 + y) → y* = 0.125 tam. g(0) = 12.5 ≥ 0 → artı kol; g((13 − ½) × 0.01) = g(0.125) = 0 ≥ 0, g(0.135) < 0 → m = 13 → `0.13` (tam yarıda sıfırdan uzağa).
- Y2: 100 = 87.5 / (1 + y) → y* = −0.125 tam. g(0) = −12.5 < 0 → eksi kol; g((−13 + ½) × 0.01) = g(−0.125) = 0 ≤ 0, g(−0.135) > 0 → m = −13 → `-0.13`.

Çıktı:

```json
{"ok":true,"result":{"table":{"columns":["kod","fiyat","nominal","kupon","donem","y"],"rows":[["Y1","100","112.5","0","1","0.13"],["Y2","100","87.5","0","1","-0.13"]]}}}
```

### Geçersiz örnekler

Hepsi `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2:

- Kök aralık dışında: satır `["Y3","70","100","0","1"]`, `frequency` 1, `upper_rate` `"0.4"` (y* = 100/70 − 1 ≈ 0.4286 > 0.4).
- `lower_rate` ≤ −`frequency` (`frequency` 1, `lower_rate` `"-1"`); `lower_rate` = `upper_rate`; `upper_rate` `"100.1"`.
- `frequency` `3`; `decimals` `0` ya da `9`; fiyat `"0"`; nominal `""`; kupon `"1.2"`; dönem `"1201"` ya da `"6.0"`; iki satırda aynı kimlik; `output_column` tabloda zaten var; adı geçen sütun tabloda yok (`"Fiyat"` ≠ `"fiyat"`).
