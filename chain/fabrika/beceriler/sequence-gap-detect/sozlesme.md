# sequence-gap-detect 0.1.0 sözleşmesi

Görev: bir tabloda seri başına sıra numaralarını sayıca dizer ve ardışık numaralar arasındaki boşlukları ve aynı seride birden çok kez geçen (mükerrer) numaraları yeni bir tablo olarak listeler. Kaynak: tamsayı ardışıklığının temel tanımı (kamu malı aritmetik) ve girdinin eksiksizliğini sıra numarası denetimiyle (sequence checking) sınama kavramı; ABD hükümeti eseri olduğundan kamu malı olan GAO, Federal Information System Controls Audit Manual (FISCAM, GAO-09-232G), uygulama denetimleri bölümü. Kaynaktan tablo ya da kod alınmaz; aşağıdaki tanım ve formüller bu sözleşmenindir.

Kapsam notu (mali müşavirlik, uygulama 093-09 "Fatura numara boşluğu"): bu beceri yalnız verilen metin numaralarında aritmetik boşluk ve yineleme listeler. Hiçbir çıktısı vergi danışmanlığı, beyanname, resmî defter kaydı, e-fatura denetimi, mali müşavir raporu ya da vergi idaresine bildirim değildir; bir boşluğun ya da mükerrerin nedeni (iptal, hatalı giriş, başka dönem) yorumlanmaz. Zincirde önceki adım `table-sort-rows`, sonraki adım `table-xlsx-write`dir; girdi satır sırası sonucu değiştirmez.

Girdi: `{"table": ortak tablo, "series_column": ad, "number_column": ad, "series_output_column": ad, "kind_output_column": ad, "first_output_column": ad, "last_output_column": ad, "count_output_column": ad, "gap_label": metin, "duplicate_label": metin}`; on alanın hepsi zorunludur, varsayılan yoktur, başka alan yok. Kip, eylem ya da yalnız boşluk/yalnız mükerrer seçen bir alan yoktur (standart §3); türe göre süzme zincirde ayrı adımdır.

- Ortak tablo `{"columns": [ad, ...], "rows": [[metin, ...], ...]}` biçimindedir, başka anahtar yoktur. Sütun adları JSON metni, boş değil ve birebir dizgi eşitliğiyle benzersizdir; her satır başlık genişliğindedir; her hücre JSON metnidir (sayı, `null`, dizi ya da nesne hücre geçersizdir).
- `series_column` ve `number_column` tabloda vardır ve birbirinden farklıdır. Ad eşleşmesi birebirdir: harf duyarlı, kırpma yok, Unicode normalleştirme yok (`seri` ile `Seri` iki ayrı addır). Girdi sütun adları için yalnız tablo kuralı uygulanır.
- Adı geçmeyen sütunların içeriği denetlenmez ve çıktıya kopyalanmaz (yalnız şema gereği metin olmaları gerekir).
- Seri hücresi: metin, birebir kullanılır. Boş (`""`) ya da yalnız boşluktan oluşan seri hücresi geçersizdir. Kırpma yoktur: `FTA` ile `FTA ` iki ayrı seridir. Harf duyarlıdır: `FTA` ile `fta` iki ayrı seridir. Unicode normalleştirme yapılmaz.
- Sıra numarası hücresi: desen `^[1-9][0-9]{0,17}$`; yalnız ASCII rakamları (U+0030–U+0039), baştaki sıfır yok, işaret yok, boşluk yok, nokta ya da ayraç yok, en çok 18 hane (değer 1 ≤ n < 10¹⁸). Boş hücre, `0`, `00`, `0012`, `+7`, `-3`, `7.0`, ` 7`, `7 `, `1e3` ve 19 haneli numara geçersizdir. Kurala uymayan tek bir numara hücresi bütün girdiyi geçersiz yapar.
- Çıkış sütun adları (`series_output_column`, `kind_output_column`, `first_output_column`, `last_output_column`, `count_output_column`): her biri JSON metni, boş değil, yalnız boşluktan oluşmaz ve beşi birebir dizgi eşitliğiyle birbirinden farklıdır (harf duyarlı: `Seri` ile `seri` farklı sayılır ve birlikte kullanılabilir). Çıktı yeni bir tablodur: bu adların girdi tablosundaki sütun adlarıyla (`series_column`, `number_column` dahil) aynı olması serbesttir, çakışma sayılmaz.
- Tür etiketleri `gap_label` ve `duplicate_label`: her biri JSON metni, boş değil, yalnız boşluktan oluşmaz ve birbirine birebir eşit değildir (harf duyarlı: `B` ile `b` farklıdır). Etiketler kırpılmadan hücreye birebir yazılır.
- "Yalnız boşluk": bütün karakterleri U+0009, U+000A, U+000B, U+000C, U+000D ya da U+0020 olan boş olmayan metin. Başka hiçbir karakter (ör. U+00A0) boşluk sayılmaz.
- Çıkış adları ve etiketler satır olmasa da doğrulanır.

Hesap (yalnız tamsayı; kayan nokta, Decimal yuvarlaması ya da kesir basamağı yoktur):

- Satırlar seri değerine göre gruplanır (birebir dizgi eşitliği). Her seride numaraların tamsayı değerleri sayıca küçükten büyüğe dizilir; girdi sırası önemsizdir. `12` sayıca `7`'den büyüktür (metin sırası kullanılmaz).
- Mükerrer: bir seride k ≥ 2 kez geçen her n numarası için bir satır: tür = `duplicate_label`, ilk = son = n, adet = k − 1 (fazladan geçiş sayısı). Gerekçe: adet sütunu her iki türde de "temiz ardışık diziye göre sapan numara sayısı"dır; boşlukta eksik, mükerrerde fazla numara sayılır. Böylece her seri için geçiş sayısı = (en büyük − en küçük + 1) − Σ(boşluk adet) + Σ(mükerrer adet) denetimi tutar ve adet toplamları anlamlı kalır. Toplam geçiş isteyen, adet + 1 alır.
- Boşluk: tekrarsız dizide ardışık iki farklı numara a < b için b − a ≥ 2 ise bir satır: tür = `gap_label`, ilk = a + 1, son = b − 1, adet = son − ilk + 1 = b − a − 1 (≥ 1). Ardışık eksikler tek satırda birleşir; b − a = 1 ise satır yoktur.
- Serinin en küçük numarasından önceki ve en büyük numarasından sonraki eksikler bilinemez ve raporlanmaz (seri 20'den başlıyorsa 1–19 boşluk değildir). Başlangıç ya da bitiş numarası veren bir alan yoktur; kapsam dışıdır.
- Tek satırlık (tek geçişli tek numaralı) seri satır üretmez. Tek farklı numarası birden çok kez geçen seri yalnız mükerrer satırı üretir, boşluk üretmez.
- Bütün değerler < 10¹⁸ olduğundan ilk, son ve adet en çok 18 hanedir; 32 tam basamak sınırı aşılamaz, taşma durumu yoktur.

Çıkış:

- Sütun sırası: `series_output_column`, `kind_output_column`, `first_output_column`, `last_output_column`, `count_output_column`.
- Hücreler: seri, girdideki seri metni birebir; tür, ilgili etiket birebir; ilk, son ve adet ondalıksız tamsayı metni (baştaki sıfır yok, işaret yok, nokta yok; ör. `9`, `11`, `3`).
- Satır sırası: önce seri metnine göre Unicode kod noktası sırası (karakter karakter kod noktası; UTF-16 birim sırası ya da yerel ayar sırası değil; biri ötekinin önekiyse kısa olan önce: `FTA` < `FTA-2`; büyük harf küçükten önce: `FTA` (U+0046) < `fta` (U+0066)); seri içinde ilk değerine göre sayıca artan.
- Aynı seride bir mükerrer satırının ilk değeri ile bir boşluk satırının ilk değeri hiçbir zaman eşit olamaz: mükerrer ilk'i bir mevcut numaradır, boşluk ilk'i (a + 1) mevcut olmayan bir numaradır. Bitişik durumda sıra doğal okuma sırasıdır: a'daki mükerrer, ardından a + 1 … b − 1 boşluğu, ardından b'deki mükerrer. Kural tam olsun diye: ilk değerleri eşit iki satır oluşsaydı mükerrer satırı önce gelirdi.
- Hiç boşluk ve mükerrer yoksa (satırsız tablo dahil) çıktı yalnız beş sütun adını taşıyan satırsız tablodur.
- Başarı yanıtı her zaman `{"ok":true,"result":{"table":{"columns":[...],"rows":[...]}}}` sarmalıyla verilir.

Belirlenimlilik: sonuç yalnız girdiden gelir; aynı girdi her işletim sisteminde ve her süreçte bayt bayt aynı çıktıyı verir (JCS, tek LF). Kayan nokta, yerel ayar, saat ya da ortam değişkeni kullanılmaz. Yinelenen JSON anahtarı INVALID_JSON'dur (standart §5.2); aynı seri ve numaranın birden çok satırda geçmesi hata değil, mükerrer satırıdır.

Hata:

- Kurala uymayan tek bir hücre bütün girdiyi INVALID_INPUT yapar.
- Şemaya ya da bu koşullara uymayan girdi (eksik ya da fazla alan, metin olmayan alan, tabloda olmayan ya da eşit girdi sütunları, boş/yalnız boşluk/yinelenen çıkış adı, boş/yalnız boşluk/eşit etiket, boş ya da yalnız boşluk seri hücresi, desene uymayan numara hücresi, genişliği tutmayan satır, yinelenen tablo sütun adı) `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2.

## Elle hesaplanmış örnekler

Örnek 1: iki seri, birinde tek eksik, ötekinde ardışık üç eksik; sırasız girdi; denetlenmeyen sütun.

```json
{"table":{"columns":["seri","no","not"],"rows":[["IRS-B","12","x"],["FTA","3",""],["FTA","1","x"],["IRS-B","8","?"],["FTA","4","x"],["IRS-B","7","x"]]},"series_column":"seri","number_column":"no","series_output_column":"seri","kind_output_column":"tur","first_output_column":"ilk","last_output_column":"son","count_output_column":"adet","gap_label":"boşluk","duplicate_label":"mükerrer"}
```

Hesap: `FTA` → {1, 3, 4}; 1→3 arası 2 eksik: ilk 2, son 2, adet 1; 3→4 bitişik. `IRS-B` → sayıca {7, 8, 12}; 8→12 arası: ilk 9, son 11, adet 11 − 9 + 1 = 3. `not` sütunu (boş ve `?` dahil) denetlenmez. Seri sırası `FTA` (U+0046) < `IRS-B` (U+0049).

```json
{"ok":true,"result":{"table":{"columns":["seri","tur","ilk","son","adet"],"rows":[["FTA","boşluk","2","2","1"],["IRS-B","boşluk","9","11","3"]]}}}
```

Örnek 2: iki ve üç geçişli mükerrer, aynı seride bitişik mükerrer ve boşluk, harf büyüklüğü farklı iki seri, tek numaralı seri.

```json
{"table":{"columns":["S","N"],"rows":[["FTA","24"],["fta","23"],["FTA","21"],["IRS-B","9"],["FTA","20"],["FTA","24"],["fta","21"],["FTA","21"],["FTA","24"]]},"series_column":"S","number_column":"N","series_output_column":"Seri","kind_output_column":"Tür","first_output_column":"İlk","last_output_column":"Son","count_output_column":"Adet","gap_label":"GAP","duplicate_label":"DUP"}
```

Hesap: `FTA` → geçişler 20, 21, 21, 24, 24, 24; tekrarsız {20, 21, 24}. 21 iki kez: DUP, adet 2 − 1 = 1. 21→24 arası: GAP 22–23, adet 2. 24 üç kez: DUP, adet 3 − 1 = 2. 20 öncesi (1–19) raporlanmaz. Denetim: (24 − 20 + 1) − 2 + 3 = 6 geçiş. `fta` ayrı seridir → {21, 23}: GAP 22–22, adet 1 (`FTA`'daki 21 ile karışmaz). `IRS-B` tek numaralı (9): satır yok. Sıra: `FTA` (U+0046) < `IRS-B` (U+0049) < `fta` (U+0066); `FTA` içinde ilk 21 (DUP), 22 (GAP), 24 (DUP).

```json
{"ok":true,"result":{"table":{"columns":["Seri","Tür","İlk","Son","Adet"],"rows":[["FTA","DUP","21","21","1"],["FTA","GAP","22","23","2"],["FTA","DUP","24","24","2"],["fta","GAP","22","22","1"]]}}}
```

Örnek 3: düzensizlik yok (ardışık seri ve tek numaralı seri) → satırsız sonuç.

```json
{"table":{"columns":["seri","no"],"rows":[["FTA","2"],["IRS-B","40"],["FTA","1"],["FTA","3"]]},"series_column":"seri","number_column":"no","series_output_column":"seri","kind_output_column":"tur","first_output_column":"ilk","last_output_column":"son","count_output_column":"adet","gap_label":"boşluk","duplicate_label":"mükerrer"}
```

```json
{"ok":true,"result":{"table":{"columns":["seri","tur","ilk","son","adet"],"rows":[]}}}
```

Örnek 4: satırsız girdi tablosu → satırsız sonuç (adlar ve etiketler yine doğrulanır).

```json
{"table":{"columns":["seri","no"],"rows":[]},"series_column":"seri","number_column":"no","series_output_column":"seri","kind_output_column":"tur","first_output_column":"ilk","last_output_column":"son","count_output_column":"adet","gap_label":"boşluk","duplicate_label":"mükerrer"}
```

```json
{"ok":true,"result":{"table":{"columns":["seri","tur","ilk","son","adet"],"rows":[]}}}
```

Örnek 5: geçersiz girdiler. Örnek 1'in girdisinde yalnız şu değişikliklerden biri yapılırsa sonuç `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2 olur:

- bir `no` hücresi `0`, `""`, `007`, `7.0` ya da ` 7`;
- bir `seri` hücresi `""` ya da `"  "`;
- `gap_label` ile `duplicate_label` ikisi de `boşluk`, ya da biri `" "`;
- `first_output_column` ile `last_output_column` ikisi de `ilk`;
- `series_column` ile `number_column` ikisi de `no`, ya da `number_column` `No` (tabloda yok);
- fazladan bir `mode` alanı.
