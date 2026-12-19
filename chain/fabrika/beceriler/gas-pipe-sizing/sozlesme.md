# gas-pipe-sizing 0.1.0 sözleşmesi

Görev: her satırda debi, boru uzunluğu ve izin verilen basınç kaybından, istekte verilen aday iç çaplar arasında genel üslü basınç kaybı formülüne göre kaybı izin verilenin altında ya da ona eşit kalan en küçük çapı seçer ve seçilen çapı ile o çaptaki basınç kaybını iki yeni sütun olarak en sona ekler. Kaynak: borularda basınç kaybının genel üslü (güç yasası) biçimi ΔP = k·L·Q^a·D^(−b); sabit sürtünme katsayılı Darcy–Weisbach denklemi (Darcy 1857, Weisbach 1845; kamu malı) bu biçimin a = 2, b = 5 özel hâlidir, Renouard ve Pole gibi ampirik gaz formülleri de aynı biçimdedir. Hiçbir formülün katsayısı gömülü değildir: k, a ve b her istekte kullanıcıdan gelir. Kod alınmaz; yalnız aşağıdaki tanım ve formül uygulanır.

Girdi: `{"table": ortak tablo, "flow_column": ad, "length_column": ad, "allowed_loss_column": ad, "allowed_loss_unit": "mbar" | "Pa", "formula_unit": "mbar" | "Pa", "k": ondalık metin, "a": ondalık metin, "b": ondalık metin, "diameters": [ondalık metin, ...], "decimals": 0–8 tam sayı}`; on bir alanın hepsi zorunlu; başka alan yok; üç sütun adı birbirinden farklıdır.

Sonuç: `{"table": ortak tablo}`; girdi tablosunun bütün sütunları ve satırları aynı sırayla, sonuna `diameter_mm` ve `pressure_loss` sütunları (bu sırayla) eklenmiş olarak.

## Birimler

- Formülde Q debi m³/h, L uzunluk m, D iç çap mm'dir; ΔP `formula_unit` birimindedir. k bu birimlerle tutarlı olacak biçimde kullanıcı tarafından verilir; beceri k'nın fiziksel birimini ya da gaz türünü denetlemez, birim dönüşümü yalnız basınç için yapılır.
- `allowed_loss_column` hücreleri `allowed_loss_unit` birimindedir. `pressure_loss` çıkışı da `allowed_loss_unit` birimindedir (girdi sütunuyla aynı birim; zincirde table-column-subtract ya da table-threshold-flag ile doğrudan karşılaştırılabilir).
- Basınç dönüşümü kesindir: 1 mbar = 100 Pa. `c` çarpanı formül biriminden izin birimine geçiştir: `formula_unit` = `allowed_loss_unit` ise c = 1; `mbar` → `Pa` ise c = 100; `Pa` → `mbar` ise c = 1/100. İzin verilen kaybın formül birimindeki değeri `izin_f = izin / c` (kesin).
- Birim metinleri birebir eşleşir: yalnız `"mbar"` ve `"Pa"` geçerlidir (`"MBAR"`, `"pa"`, `" Pa"`, `"bar"` geçersiz).

## Girdi kuralları

- Ortak tablo `{"columns": [ad, ...], "rows": [[metin, ...], ...]}` (tablo.py): sütun adları boş olmayan, birbirinden farklı metinlerdir; her satır başlık genişliğindedir; her hücre metindir.
- Sütun adları birebir dizgi eşitliğiyle bulunur: harf duyarlıdır (`Q` ≠ `q`), kırpma ve Unicode normalleştirmesi yoktur. Yalnız boşluktan oluşan ad (ör. `" "`) geçerli bir addır ve tabloda tam o adla varsa kullanılır. Adı geçen üç sütun tabloda olmalıdır.
- `diameter_mm` ya da `pressure_loss` adlı bir sütun girdi tablosunda zaten varsa girdi geçersizdir (harf duyarlı: `Pressure_Loss` sorun değildir).
- Ondalık metin deseni `^-?[0-9]{1,32}(\.[0-9]{1,8})?$` (nokta ayraç; `-0` sıfırdır). Hücreler, `k`, `a`, `b` ve `diameters` öğeleri bu desene uyan JSON metinleridir (JSON sayısı `2`, `2.0` geçersiz).
- Hücreler: debi Q > 0, uzunluk L > 0, izin verilen kayıp > 0. Boş hücre (`""`), yalnız boşluklu hücre ya da başı/sonu boşluklu hücre adı geçen üç sütunda geçersizdir. Adı geçmeyen sütunların hücreleri denetlenmez ve değiştirilmeden aktarılır.
- `k` > 0; 0 < `a` ≤ 10; 0 < `b` ≤ 10 (a ve b tam sayı olmak zorunda değildir: `1.82` geçerlidir).
- `diameters`: 1–100 öğeli JSON dizisi; her öğe > 0 ve dizi sayısal değerce kesin artandır (`"26"` ile `"26.0"` eşittir → yinelenme → geçersiz; azalan sıra geçersiz; boş dizi geçersiz).
- `decimals` JSON tam sayısıdır, 0 ≤ `decimals` ≤ 8 (`2.0`, `"2"`, `true` geçersiz).
- `k`, `a`, `b`, `diameters`, birimler ve `decimals` satır olmasa da doğrulanır.
- Satırsız tablo: yalnız iki sütun adı eklenir, satır yoktur. Satır sırası korunur; aynı değerlerin yinelenmesi serbesttir (her satır bağımsız hesaplanır, anahtar yoktur).

## Hesap

Her satır ve her aday çap Dᵢ için:

1. Matematiksel kayıp `ΔP*ᵢ = k · L · Q^a · Dᵢ^(−b)` (formül biriminde). Kesirli üslü kuvvet gerçek pozitif tabanın gerçek kuvvetidir (`x^y = exp(y · ln x)`); Q > 0 ve Dᵢ > 0 olduğundan her zaman tanımlı ve > 0'dır.
2. Ara değer `Iᵢ`: ΔP*ᵢ'nin 30 kesir basamağına `half_even` yuvarlanmışı (formül biriminde).
3. Yeterlilik: `Iᵢ ≤ izin_f` ise Dᵢ yeterlidir. Eşitlik yeterli sayılır.
4. Seçim: `diameters` sırasıyla (artan) taranır; yeterli olan ilk çap seçilir. k, L, Q > 0 ve b > 0 olduğundan ΔP* çap arttıkça kesin azalır, I azalmaz; bu yüzden ilk yeterli çap en küçük yeterli çaptır ve ondan sonraki bütün adaylar da yeterlidir.
5. Hiçbir aday yeterli değilse `diameter_mm` ve `pressure_loss` hücreleri boş metin `""` olur (bu tek boş hücre durumudur; satır geçersiz sayılmaz).

Karşılaştırmanın kesin olmayan ΔP ile bağlanması (sınır durumu):

- `izin_f`, en çok 10 kesir basamaklı kesin bir ondalıktır, dolayısıyla 30 kesir basamaklı ızgaranın üzerindedir. Karşılaştırma bağlayıcı olarak ara değer I ile yapılır, ΔP* ile değil.
- Sonuç: ΔP* ≤ izin_f ise çap her zaman yeterlidir (ΔP* = izin_f ise I = izin_f). ΔP* > izin_f ise çap yetmez; tek ayrım `izin_f < ΔP* < izin_f + 5e-31` aralığıdır: orada I = izin_f olur ve çap yeterli sayılır ("30 basamakta eşit"). Bu aralık bu sözleşmenin tanımıdır, hata değildir.
- Örnek: a = 0.5, Q = 4 için Q^a tam 2'dir; ln/exp ile hesaplanan yaklaşık değer 0.0999…9993 çıkabilir, ama I = 0.1 olur ve izin 0.1 ile eşitlik yeterli sayılır (Örnek 3).

Sayısal kesinlik ve yuvarlama (solar-position sözleşmesindeki kalıp):

- Tanım: yazılan `pressure_loss`, seçilen çaptaki `Iᵢ · c` değerinin `decimals` kesir basamağına `half_up` (tam yarıda sıfırdan uzağa: `97.65625`, 4 basamak → `97.6563`) yuvarlanmışıdır. a ve b kesirli olduğunda ΔP* irrasyonel olabilir; sonuç "matematiksel değerin istenen basamağa half_up yuvarlanmışı, en az 50 anlamlı basamakla, mutlak hata < 1e-40; önce 30 kesir basamağına half_even ara değer, sonra decimals basamağına half_up" olarak tanımlıdır.
- Hesap: Decimal aritmetiğiyle (ya da tam sayı/Fraction ile), en az 50 anlamlı basamakla, mutlak hatası |v − ΔP*| < 1e-40 olan bir v yaklaşığı bulunur (mutlak hata koşulu bağlayıcıdır; büyük değerlerde gerekirse daha çok basamak kullanılır). I, v'nin 30 kesir basamağına `half_even` yuvarlanmasıyla elde edilir. ΔP* ≥ 2·izin_f olduğu ayrıca gösterilebilen bir aday için yalnız "yetmez" kararının doğru olması yeter; o aday için 1e-40 koşulu aranmaz. ln, exp ya da seri yöntemi serbesttir. Kayan nokta (float, `math` modülü) hiçbir adımda kullanılmaz.
- Bu yol, ΔP* 30 basamaklı ızgaranın yarım noktalarından (31. kesir basamağı tam 5 olan değerler) en az 1e-40 uzaktaysa tanımdaki I'yı verir; ayrıca `Iᵢ · c` değeri hedef `decimals` ızgarasının yarım noktasında tam duruyorsa (Örnek 1, `97.65625`) ya da ondan en az 1e-30 uzaktaysa yazılan değer tanımla aynıdır. Test vektörleri yalnız bu türden girdi kullanır.
- `pressure_loss` her zaman tam `decimals` kesir basamağıyla yazılır (`decimals` 0 ise nokta yazılmaz; `128` → `128.0000`). Değer ≥ 0 olduğundan eksi işaret çıkmaz; ΔP* < 5e-31 ise I = 0 ve `0.000…` yazılır.
- `diameter_mm`, seçilen `diameters` öğesinin en kısa biçimidir: baştaki gereksiz sıfırlar (`026` → `26`, `0.5` kalır), sondaki kesir sıfırları ve boş kalan nokta atılır (`32.0` → `32`, `26.50` → `26.5`). Değer aynıdır, yalnız yazım kanonikleşir.
- Yazılan `pressure_loss` 32 tam basamağı aşarsa (yalnız izin değeri 32 tam basamağa çok yakınken, yukarı yuvarlamayla olabilir) girdi INVALID_INPUT'tur (tablo.py `ondalik_yaz` kuralı).

## Hata

- Kurala uymayan tek bir hücre ya da alan bütün girdiyi INVALID_INPUT yapar; kısmi sonuç yazılmaz.
- Şemaya ya da bu koşullara uymayan girdi: `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2.

## Örnekler (elle hesaplanmış)

Örnekteki k, a ve b değerleri UYDURMADIR: yalnız hesabı göstermek içindir, gerçek bir gaz, boru malzemesi ya da standart için katsayı değildir.

Örnek 1 (tam sayı üsler, kesin hesap; formül mbar, izin Pa; çap metni kanonikleşir; `half_up` tam yarı; hiçbir çap yetmeyen satır; `decimals` 4):

Girdi: `{"table":{"columns":["hat","Q","L","izin"],"rows":[["A","10","20","300"],["B","5","10","128"],["C","10","20","100"],["D","40","50","300"]]},"flow_column":"Q","length_column":"L","allowed_loss_column":"izin","allowed_loss_unit":"Pa","formula_unit":"mbar","k":"50000","a":"2","b":"5","diameters":["20","25","32.0","40"],"decimals":4}`

Hesap: ΔP (mbar) = 50000·L·Q²/D⁵; c = 100; izin_f = izin/100 mbar.
- A: izin_f = 3. D20: 31.25; D25: 10.24; D32: 2.98023223876953125 ≤ 3 → `32`; 298.023223876953125 Pa → `298.0232`.
- B: izin_f = 1.28. D20: 3.90625; D25: 1.28 = izin_f (eşitlik yeterli) → `25`; 128 Pa → `128.0000`.
- C: izin_f = 1. D20: 31.25; D25: 10.24; D32: 2.98023…; D40: 0.9765625 ≤ 1 → `40`; 97.65625 Pa → `97.6563` (tam yarı, sıfırdan uzağa; `half_even` olsaydı `97.6562`).
- D: izin_f = 3. En büyük çapta bile D40: 39.0625 > 3 → `""`, `""`.

Çıktı: `{"ok":true,"result":{"table":{"columns":["hat","Q","L","izin","diameter_mm","pressure_loss"],"rows":[["A","10","20","300","32","298.0232"],["B","5","10","128","25","128.0000"],["C","10","20","100","40","97.6563"],["D","40","50","300","",""]]}}}`

Örnek 2 (kesirli üsler, Renouard benzeri biçim, uydurma katsayılar; formül ve izin mbar; `decimals` 3):

Girdi: `{"table":{"columns":["hat","Q","L","izin"],"rows":[["H1","2.5","15","1"],["H2","6","30","1"],["H3","0.8","40","0.5"],["H4","25","50","1"]]},"flow_column":"Q","length_column":"L","allowed_loss_column":"izin","allowed_loss_unit":"mbar","formula_unit":"mbar","k":"13920","a":"1.82","b":"4.82","diameters":["16","20","26","33"],"decimals":3}`

Ara değerler I (mbar, 12 kesir basamağına kısaltılmış):
- H1: D16 1.738293049700 > 1; D20 0.592948167219 ≤ 1 → `20`, `0.593`.
- H2: D16 17.105566012451; D20 5.834870028438; D26 1.647495467548; D33 0.522105869399 ≤ 1 → `33`, `0.522`.
- H3: D16 0.582726390059 > 0.5; D20 0.198773472077 ≤ 0.5 → `20`, `0.199`.
- H4: D16 382.826276218045; D20 130.585656363387; D26 36.871305776645; D33 11.684842561079 > 1 → `""`, `""`.

Çıktı: `{"ok":true,"result":{"table":{"columns":["hat","Q","L","izin","diameter_mm","pressure_loss"],"rows":[["H1","2.5","15","1","20","0.593"],["H2","6","30","1","33","0.522"],["H3","0.8","40","0.5","20","0.199"],["H4","25","50","1","",""]]}}}`

Örnek 3 (kesirli üs ama tam sınır eşitliği; formül ve izin Pa; `decimals` 4):

Girdi: `{"table":{"columns":["Q","L","izin"],"rows":[["4","1","0.1"],["9","1","0.1"]]},"flow_column":"Q","length_column":"L","allowed_loss_column":"izin","allowed_loss_unit":"Pa","formula_unit":"Pa","k":"1","a":"0.5","b":"1","diameters":["10","20","25"],"decimals":4}`

Hesap: ΔP = Q^0.5 / D. Satır 1: √4 = 2; D10 0.2 > 0.1; D20 tam 0.1 (I = 0.1 = izin, yeterli) → `20`, `0.1000`. Satır 2: √9 = 3; D10 0.3; D20 0.15; D25 0.12, hepsi > 0.1 → `""`, `""`.

Çıktı: `{"ok":true,"result":{"table":{"columns":["Q","L","izin","diameter_mm","pressure_loss"],"rows":[["4","1","0.1","20","0.1000"],["9","1","0.1","",""]]}}}`

Örnek 4 (geçersiz): `diameters` `["25","20"]` ya da `["20","20.0"]` ya da `[]`; `a` `"0"`; `b` `"10.5"`; `k` `"-1"`; `allowed_loss_unit` `"pa"`; debi hücresi `""` ya da `"0"`; izin hücresi `" 3"`; `decimals` `9`; tabloda zaten `pressure_loss` sütunu; fazladan bir alan → her biri INVALID_INPUT, çıkış 2.
