# spc-p-chart-limits 0.1.0 sözleşmesi

Görev: her satırı bir alt grup olan tabloda muayene edilen adet ve hatalı adetten satırın hatalı oranını (p), bütün tablodan merkez çizgisini (p̄) ve satır başına değişken p kartı kontrol limitlerini hesaplar ve sonuçları sabit adlı yeni sütunlar olarak tablonun sonuna ekler. Kaynak: NIST/SEMATECH e-Handbook of Statistical Methods, §6.3.3.2 "Proportions Control Charts" (ABD Ticaret Bakanlığı, NIST; ABD hükümeti eseri, kamu malı): p̄ = Σhatalı / Σadet, UCL = p̄ + 3·√(p̄(1 − p̄)/n), LCL = p̄ − 3·√(p̄(1 − p̄)/n), negatif LCL sıfır alınır. Bölüm numarası bu oturumda ağ olmadığı için doğrulanamadı; formül ve aşağıdaki kırpma kuralları bu sözleşmeyle bağlayıcıdır.

Girdi: `{"table": ortak tablo, "inspected_column": ad, "defective_column": ad, "decimals": 0–8 tam sayı}`; dört alan da zorunludur; başka alan yok; `inspected_column` ile `defective_column` farklı adlardır. Ortak tablo `{"columns": [ad, ...], "rows": [[metin, ...], ...]}` biçimindedir. Başarı yanıtı `{"ok":true,"result":{"table": ortak tablo}}`.

Kapsam: yalnız p, p̄ ve limit hesabı. Limit dışı alt grupların işaretlenmesi, np/c/u kartları, standartlaştırılmış (z) p kartı, Laney p′ düzeltmesi, ortalama n ile sabit limit ve limit dışı alt grupları atıp yeniden hesaplama kapsam dışıdır.

## Girdi değerleri

- Adet (n_i, `inspected_column`): ondalık metin, tam sayı değerli (`100.0` = 100, `100.5` geçersiz) ve ≥ 1. Adet 0 (`0`, `-0`, `0.0`) geçersizdir (p tanımsız).
- Hatalı (d_i, `defective_column`): ondalık metin, tam sayı değerli ve 0 ≤ d_i ≤ n_i. Negatif hatalı ve hatalı > adet geçersizdir. `-0` sıfırdır ve geçerlidir.
- `decimals` JSON tam sayısıdır (`4.0`, `"4"`, `true`, `null` geçersiz), 0 ≤ `decimals` ≤ 8, ve satır olmasa da doğrulanır.
- Satırların anahtarı yoktur: her satır kendi alt grubudur, tablo sırasıyla; aynı değerleri taşıyan iki satır iki ayrı alt gruptur (yinelenen anahtar denetimi yapılmaz). Alt grup sayısı için alt sınır yoktur (k ≥ 1; satırsız tablo aşağıda).

## Hesap

- p_i = d_i / n_i kesin kesir. D = Σd_i, N = Σn_i (bütün satırlar), p̄ = D / N kesin kesir.
- Satır i için kesin kesir V_i = p̄·(1 − p̄) / n_i = D·(N − D) / (N²·n_i).
- Karekök ve limitler, Python `decimal` bağlamı C = `Context(prec=50, rounding=ROUND_HALF_EVEN, Emin=-999999, Emax=999999, traps=[InvalidOperation, DivisionByZero, Overflow])` ile, sırası değişmeden:
  1. `pb = C.divide(Decimal(D), Decimal(N))` (p̄'nin 50 anlamlı basamağa doğru yuvarlanmış değeri; p̄ = 0 ise sıfır).
  2. `v = C.divide(Decimal(V.pay), Decimal(V.payda))` (V_i'nin 50 anlamlı basamağa doğru yuvarlanmış değeri; pay/payda sadeleştirilmiş olsun olmasın aynı sonucu verir; `Decimal(tamsayı)` kesindir).
  3. `s = C.sqrt(v)`.
  4. `m = C.multiply(Decimal(3), s)`.
  5. `u = C.add(pb, m)`; `l = C.subtract(pb, m)`.
  6. Kırpma: `u` > 1 ise UCL = `Decimal(1)`, değilse UCL = `u` (UCL 1'e KIRPILIR, olduğu gibi bırakılmaz; oran 1'i aşamaz). `l` < 0 ise LCL = `Decimal(0)`, değilse LCL = `l`. Karşılaştırmalar 50 basamaklı `u` ve `l` ile yapılır.
  Bu işlemler doğru yuvarlanmıştır; her uyumlu uygulama aynı 50 basamaklı değerleri verir. Kayan nokta, `math` modülü, `**`/`power` ile karekök ve cebirsel eşdeğer başka yol (ör. √p̄(1−p̄) / √n ayrı ayrı) YASAKTIR.
- p̄ = 0 (hiç hatalı yok) geçerlidir: V_i = 0, s = 0, UCL = LCL = 0; bütün sütunlar sıfır yazılır. p̄ = 1 (her birim hatalı) geçerlidir: V_i = 0, UCL = LCL = 1. Bu iki durum reddedilmez.

## Yazım

- `p` kesin p_i'den, `p_cl` kesin p̄'den; `p_ucl` ve `p_lcl` 6. adımdaki 50 basamaklı (kırpılmış) değerden. Her biri tek adımda `decimals` kesir basamağına `half_up` ile (tam yarıda sıfırdan uzağa: `0.125`, `decimals` 2 → `0.13`) yuvarlanır ve her zaman tam `decimals` kesir basamağıyla yazılır (`decimals` 0 ise nokta yazılmaz). Son adım: `deger.quantize(Decimal(1).scaleb(-decimals), rounding=ROUND_HALF_UP)` (yeterli duyarlıklı bağlamda, ör. prec 100); kesin kesirler için aynı kuralın kesin karşılığı.
- Bütün değerler 0 ile 1 arasında olduğundan 32 tam basamak sınırı aşılamaz; negatif sıfır yazılmaz (`0.0000`).

## Çıkış

- Girdi sütunları, sırası ve satır sırası aynen korunur. Sona sırasıyla 4 sabit adlı sütun eklenir: `p`, `p_cl`, `p_ucl`, `p_lcl`. `p_cl` bütün satırlarda aynıdır; `p_ucl` ve `p_lcl` satırın n_i değerine göre değişir (aynı n_i → aynı limitler).
- Bu 4 addan biri girdi tablosunda zaten varsa girdi geçersizdir (birebir dizgi eşitliği; `P` farklı bir addır).
- Satırsız tablo: yalnız 4 sütun adı eklenir, satırsız sonuç (p̄ hesaplanmaz; `decimals` yine doğrulanır).
- Adı geçmeyen sütunlar denetlenmez; hücreleri (boş ya da sayısal olmayan dahil) aynen taşınır. Yalnız ortak tablo gereği metin olmaları gerekir.
- Zincir: 014-02'de sonraki adım yalnız table-xlsx-write'tır; çıktı doğrudan yazılabilir ortak tablodur.

## Sınırlar ve geçersiz durumlar

- Sütun adları birebir dizgi eşitliğiyle eşleşir: harf duyarlıdır, kırpma yoktur. Boş ad (`""`) geçersizdir; yalnız boşluktan oluşan ad (`" "`) geçerli bir addır.
- Ondalık metin deseni `^-?[0-9]{1,32}(\.[0-9]{1,8})?$` (nokta ayraç; baştaki sıfırlar geçerlidir; `-0` sıfırdır ve çıkışta `-0` yazılmaz). Boş hücre, boşluklu hücre, `+5`, `5.`, `.5`, `1e3`, virgüllü yazım geçersizdir.
- Her satır başlık genişliğindedir; başlık adları boş değil ve benzersizdir; adı geçen iki sütun tabloda vardır.
- Geçersiz: alanlardan birinin eksikliği ya da fazlası; iki sütun adı aynı; adet < 1 ya da tam sayı değil; hatalı < 0, tam sayı değil ya da > adet; `decimals` aralık ya da tip dışı; sabit çıkış adlarından biri tabloda var.
- Kurala uymayan tek bir hücre bütün girdiyi INVALID_INPUT yapar (kısmi sonuç yoktur).
- Hata: şemaya ya da bu koşullara uymayan girdi `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2.
- Belirlenimlilik: aynı girdi her işletim sisteminde ve süreçte bayt bayt aynı çıktıyı verir.

## Elle hesaplanmış örnekler

Örnek 1 (4 gün, değişken n, `decimals` 4; bütün LCL negatif → 0):

Girdi: `{"table":{"columns":["gun","muayene","hatali"],"rows":[["1","100","4"],["2","80","2"],["3","120","6"],["4","100","3"]]},"inspected_column":"muayene","defective_column":"hatali","decimals":4}`

- p: 0.04, 0.025, 0.05, 0.03. D = 15, N = 400, p̄ = 3/80 = 0.0375; p̄(1 − p̄) = 0.03609375.
- n = 100: V = 0.0003609375; s = 0.018998355191963329539585930257549556296977908077128; m = 0.056995065575889988618757790772648668890933724231384; u = 0.094495065575889988618757790772648668890933724231384 → `0.0945`; l = −0.01949… < 0 → `0.0000`.
- n = 80: V = 0.000451171875; s = 0.021240806834958035557715626648077461354538346421381; u = 0.10122242050487410667314687994423238406361503926414 → `0.1012`; l = −0.02622… → `0.0000`.
- n = 120: V = 0.00030078125; s = 0.017343046156889509933424661182638982963177955399845; u = 0.089529138470668529800273983547916948889533866199535 → `0.0895`; l = −0.01452… → `0.0000`.

Çıktı: `{"ok":true,"result":{"table":{"columns":["gun","muayene","hatali","p","p_cl","p_ucl","p_lcl"],"rows":[["1","100","4","0.0400","0.0375","0.0945","0.0000"],["2","80","2","0.0250","0.0375","0.1012","0.0000"],["3","120","6","0.0500","0.0375","0.0895","0.0000"],["4","100","3","0.0300","0.0375","0.0945","0.0000"]]}}}`

Örnek 2 (UCL 1'e kırpılır; pozitif LCL; `10.0` tam sayı sayılır):

Girdi: `{"table":{"columns":["parti","n","d"],"rows":[["A","5","4"],["B","20","10"],["C","25","10.0"]]},"inspected_column":"n","defective_column":"d","decimals":4}`

- p: 0.8, 0.5, 0.4. D = 24, N = 50, p̄ = 0.48; p̄(1 − p̄) = 0.2496.
- n = 5: V = 0.04992; s = 0.22342784070030305871814279265738201633024287558280; u = 1.1502835221009091761544283779721460489907286267484 > 1 → UCL 1 → `1.0000`; l = −0.19028… → `0.0000`.
- n = 20: V = 0.01248; s = 0.11171392035015152935907139632869100816512143779140; u = 0.81514176105045458807721418898607302449536431337420 → `0.8151`; l = 0.14485823894954541192278581101392697550463568662580 → `0.1449`.
- n = 25: V = 0.009984; s = 0.099919967974374371293550289935036711377167359647867; u = 0.77975990392312311388065086980511013413150207894360 → `0.7798`; l = 0.18024009607687688611934913019488986586849792105640 → `0.1802`.

Çıktı: `{"ok":true,"result":{"table":{"columns":["parti","n","d","p","p_cl","p_ucl","p_lcl"],"rows":[["A","5","4","0.8000","0.4800","1.0000","0.0000"],["B","20","10","0.5000","0.4800","0.8151","0.1449"],["C","25","10.0","0.4000","0.4800","0.7798","0.1802"]]}}}`

Örnek 3 (tam yarıda yuvarlama, `decimals` 2): tek satır n = 8, d = 1 → p = p̄ = 0.125 → `0.13`, `0.13`; V = 7/512 = 0.013671875; s = 0.11692679333668566829949214788489216567987561899309; u = 0.47578038001005700489847644365467649703962685697927 → `0.48`; l < 0 → `0.00`.

Örnek 4 (p̄ = 0 ve p̄ = 1): satırlar (n, d) = (50, 0), (40, 0), `decimals` 4 → her satırda `0.0000`, `0.0000`, `0.0000`, `0.0000`. Satırlar (3, 3), (2, 2), `decimals` 3 → her satırda `1.000`, `1.000`, `1.000`, `1.000`.

Örnek 5 (geçersiz, her biri tek başına INVALID_INPUT, çıkış 2): adet `0`; hatalı `5`, adet `4`; hatalı `-1`; adet `12.5`; hatalı hücresi `""`; `inspected_column` ile `defective_column` aynı ad; tabloda `p` adlı sütun var; `decimals` `-1`.
