# eoq-calc 0.1.0 sözleşmesi

Görev: her satırda yıllık talep, sipariş başına maliyet ve birim başına yıllık elde tutma maliyetinden ekonomik sipariş miktarını (EOQ) hesaplar ve tek yeni sütun olarak tablonun en sonuna ekler. Kaynak: F. W. Harris, "How Many Parts to Make at Once", Factory, The Magazine of Management, 10(2), 1913 (1929 öncesi ABD yayını, kamu malı). Bugünkü yaygın gösterimle: sabit talep, anında teslim ve yok satma olmayan stokta yıllık toplam maliyet TC(Q) = (D/Q)·S + (Q/2)·H'dir; bunu en küçük yapan miktar Q* = √(2·D·S / H)'dir. Türetme ve sözler bu sözleşmenindir; hiçbir kitaptan metin, tablo ya da kod alınmamıştır. Bu oturumda ağ olmadığı için künye kaynak belgeyle yeniden karşılaştırılamadı; bağlayıcı olan bu sözleşmedeki formül ve işlem sırasıdır.

Zincirdeki yeri (uygulama 040-01): `csv-table-read` → `eoq-calc` → `table-xlsx-write`.

Girdi: `{"table": ortak tablo, "demand_column": ad, "order_cost_column": ad, "holding_cost_column": ad, "output_column": ad, "decimals": 0–8 tam sayı}`; altı alanın altısı da zorunludur (varsayılan değer yoktur); başka alan yok. Başarı yanıtı `{"ok":true,"result":{"table":{"columns":[...],"rows":[...]}}}`.

## Kapsam

- Tek işlev: bir satırın D, S ve H değerlerinden o satırın EOQ değeri. Satırlar arası işlem yoktur.
- Kapsam dışı (bu becerinin işi değildir): yıllık sipariş sayısı (D/Q), yıllık toplam maliyet, sipariş aralığı, yeniden sipariş noktası, emniyet stoku (safety-stock-service-level), miktar indirimi, yok satmaya (backorder) izin veren model, üretim hızlı model (EPQ), EOQ'nun tam sayıya ya da paket/koli katına yuvarlanması. Gerekirse zincirde ayrı adımlarla yapılır (ör. D/Q için table-column-divide).
- Elde tutma maliyeti oran olarak (birim maliyetin yıllık yüzdesi i) alınmaz. Oran kullanılıyorsa H = i·C zincirde önceden table-column-multiply ile hesaplanır ve sütun olarak verilir.

## Anlam ve birimler

- D (`demand_column`): yıllık talep, adet/yıl (ya da herhangi bir miktar birimi/yıl).
- S (`order_cost_column`): sipariş (ya da hazırlık) başına sabit maliyet, para birimi/sipariş.
- H (`holding_cost_column`): bir birimi bir yıl stokta tutmanın maliyeti, para birimi/(birim·yıl).
- EOQ: D'nin miktar birimiyle sipariş başına miktar.
- Beceri birim dönüşümü yapmaz ve birim tutarlılığını denetleyemez: D ile H aynı zaman dönemine (yıl) göre verilmelidir; D aylık, H yıllık verilirse sonuç yanlış çıkar ve beceri bunu sezmez. S ile H aynı para biriminde verilmelidir.

## Girdi değerleri

- D: ondalık metin, D ≥ 0. D = 0 geçerlidir ve EOQ = 0 verir (talep yoksa sipariş miktarı 0).
- S: ondalık metin, S ≥ 0. S = 0 geçerlidir ve EOQ = 0 verir (formülün değeridir; sipariş maliyeti yoksa model sıfır miktar önerir).
- H: ondalık metin, H > 0. H = 0 (`0`, `-0`, `0.0`) ve eksi H geçersizdir (sıfıra bölme; EOQ tanımsız).
- `-0` sıfırdır: D ve S için geçerli ve 0'dır; H için geçersizdir.
- Üst sınır yoktur; yalnız ondalık metin deseni ve sonucun 32 tam basamak kuralı geçerlidir.
- `decimals`: JSON tam sayısı, 0 ≤ `decimals` ≤ 8 (`2.0`, `"2"`, `true`, `null`, `9`, `-1` geçersiz); satır olmasa da doğrulanır.
- Üç değer de yalnız sütundan verilir; sabit değer alanı yoktur (sabit S ya da H gerekiyorsa tabloya zincirde sütun olarak eklenir).

## Hesap yolu (bağlayıcıdır)

Kayan nokta (float, `math` modülü, `**` ile kesirli üs) hiçbir adımda kullanılmaz. Python `decimal` bağlamı K = `Context(prec=50, rounding=ROUND_HALF_EVEN, Emin=-999999, Emax=999999, traps=[InvalidOperation, DivisionByZero, Overflow])`. Her satırda adımlar tam olarak bu sırayla yapılır:

1. D, S, H hücre metinlerinden kesin kesir (`fractions.Fraction`) olarak alınır (`-0` → 0).
2. q = 2 × D × S / H, kesin kesir olarak hesaplanır (sadeleşmiş p/r biçiminde, r > 0); ara yuvarlama yoktur.
3. V = K.divide(Decimal(p), Decimal(r)). `Decimal(tam sayı)` kesindir; tek yuvarlama bu bölmenin sonucunun 50 anlamlı basamağa yarımda çifte yuvarlanmasıdır (q 50 anlamlı basamağa sığan sonlu bir ondalıksa V = q kesin çıkar).
4. E50 = K.sqrt(V) (Python `decimal` karekökü; 50 anlamlı basamağa doğru yuvarlanmış, ROUND_HALF_EVEN). q = 0 ise E50 = 0.
5. Son adım (tek `half_up`): E50, `decimals` kesir basamağına `half_up` ile (tam yarıda sıfırdan uzağa) yuvarlanır: `E50.quantize(Decimal(1).scaleb(-decimals), rounding=ROUND_HALF_UP, context=C)`, burada C en az 100 anlamlı basamaklı bir bağlamdır (ortak `tablo.py` `BAGLAM`'ı uygundur). `half_up` yalnız bu adımda ve 50 basamaklı E50'ye uygulanır, matematiksel kesin değere değil.

Notlar:
- Başka işlem sırası (ör. q'yu önce Decimal'de parça parça çarpıp bölmek, √(2D)·√(S/H) biçiminde ayırmak, karekökü Newton yinelemesiyle başka basamakta kesmek) son basamakta farklı sonuç verebilir ve bu sözleşmeye aykırıdır.
- E50 tam kare durumunda kesindir (ör. q = 6.25 → 2.5); bu durumda `half_up` tam yarıyı sıfırdan uzağa yuvarlar (`decimals` 0 → `3`).

Yazım ve sınır:
- Sonuç her zaman tam `decimals` kesir basamağıyla yazılır (`decimals` 0 ise nokta yazılmaz: `24`, `200.00`). EOQ ≥ 0'dır; `-0`, `0E-…` ya da üs gösterimi yazılmaz (sıfır sonuç `0.00`, `decimals` 0 ise `0`). Birim yazılmaz.
- 32 tam basamak sınırı: yuvarlanmış EOQ'nun tam kısmı 32 basamağı aşarsa (≥ 10^32; yuvarlamayla 10^32'ye ulaşma dahil; ör. D ve S `99999999999999999999999999999999`, H `0.00000001`) bütün girdi geçersizdir. K'de doğan `InvalidOperation`, `DivisionByZero` ya da `Overflow` ve son `quantize` adımında doğan `InvalidOperation` da INVALID_INPUT'tur (geçerli aralıkta oluşmaz).

## Çıkış

- Çıkış tablosu: girdi sütunları kendi sırasıyla ve hücreleri değiştirilmeden (`1200.0` yine `1200.0`, `-0` yine `-0`), ardından `output_column`. Satır sayısı ve sırası girdiyle aynıdır.
- Satırlar bağımsızdır; anahtar sütunu yoktur: aynı ürün kodu ya da birebir aynı satır birden çok kez gelirse her biri ayrı ve aynı biçimde hesaplanır; tekilleştirme, birleştirme ya da toplama yapılmaz.
- Satırsız tablo: yalnız `output_column` adı eklenir, `rows` boş kalır. `decimals`, adı geçen sütunların tabloda olması, birbirinden farklı olması ve `output_column`'un tabloda olmaması yine denetlenir.

## Adlar, hücreler ve ortak kurallar

- Ortak tablo: `{"columns": [ad, ...], "rows": [[metin, ...], ...]}`; en az bir sütun; sütun adları boş olmayan ve birbirinden farklı metinlerdir; her hücre JSON metnidir (sayı, `null`, dizi geçersizdir); her satır başlık genişliğindedir.
- Ad alanları (`demand_column`, `order_cost_column`, `holding_cost_column`, `output_column`) boş olmayan JSON metinleridir.
- Ad eşleşmesi birebir dizgi eşitliğidir: kırpma yok, Unicode normalleştirmesi yok, harf duyarlı (`Talep` ile `talep` farklı sütundur); yalnız boşluktan oluşan ad (`" "`) geçerli bir addır ve olduğu gibi eşlenir (`output_column` dahil). Boş ad (`""`) geçersizdir.
- `demand_column`, `order_cost_column` ve `holding_cost_column` tabloda vardır ve birbirinden farklıdır (aynı sütun iki parametreye verilemez). `output_column` girdi tablosunda yoktur (harf duyarlı: `EOQ` varken `eoq` sorun değildir).
- Ondalık metin deseni `^-?[0-9]{1,32}(\.[0-9]{1,8})?$` (nokta ayraç; baştaki sıfırlar geçerlidir, `007` = 7; `-0` sıfırdır ve çıkışta `-0` yazılmaz). Adı geçen üç sütunda boş hücre (`""`), yalnız boşluklu ya da başı/sonu boşluklu hücre (`" 1200"`), `+1200`, `.5`, `12.`, `1.200,5`, `12,5`, `1e3`, `NaN`, `1200 adet` desene uymaz ve geçersizdir; eksik veriye varsayılan değer verilmez.
- Adı geçmeyen sütunların hücreleri denetlenmez (boş ya da sayı olmayan olabilir) ve aynen taşınır.
- Girdi JSON'unda yinelenen anahtar standart §5.2 gereği `INVALID_JSON`'dur (bu becerinin kuralı değildir); yinelenen sütun adı geçersizdir.
- Kurala uymayan tek bir hücre ya da alan bütün girdiyi INVALID_INPUT yapar; kısmi sonuç yazılmaz.
- Hata: şemaya ya da bu koşullara uymayan girdi `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2.
- Belirlenimli: gömülü veri ve kayan nokta yoktur; sabit bağlam ve sabit işlem sırasıyla aynı girdi her işletim sisteminde bayt bayt aynı çıktıyı verir.

## Elle hesaplanmış örnekler (E50 değerleri 4. adımın 50 basamaklı sonucudur)

Örnek 1 (`decimals` 2; tam kare, irrasyonel sonuç, D = 0, adı geçmeyen sütunda boş hücre):

Girdi: `{"table":{"columns":["urun","talep","siparis_maliyeti","tutma_maliyeti","not"],"rows":[["A","1200","50","3",""],["B","10000","40","2.5","x"],["C","0","100","5",""],["D","5000","75.5","1.2",""]]},"demand_column":"talep","order_cost_column":"siparis_maliyeti","holding_cost_column":"tutma_maliyeti","output_column":"eoq","decimals":2}`

Hesap:
- A: q = 2·1200·50/3 = 40000; V = 40000; E50 = 200 → `200.00`.
- B: q = 2·10000·40/2.5 = 320000; E50 = `565.68542494923801952067548968387923142786875015078` → `565.69`.
- C: D = 0 → q = 0 → E50 = 0 → `0.00`.
- D: q = 2·5000·75.5/1.2 = 1887500/3; V = `629166.66666666666666666666666666666666666666666667`; E50 = `793.20026895271957331146040491245490200745671558058` → `793.20`.

Çıktı: `{"ok":true,"result":{"table":{"columns":["urun","talep","siparis_maliyeti","tutma_maliyeti","not","eoq"],"rows":[["A","1200","50","3","","200.00"],["B","10000","40","2.5","x","565.69"],["C","0","100","5","","0.00"],["D","5000","75.5","1.2","","793.20"]]}}}`, çıkış 0.

Örnek 2 (`decimals` 0; tam yarıda `half_up`, `-0` talep, S = 0, kesirli H):

Girdi: `{"table":{"columns":["D","S","H"],"rows":[["25","1","8"],["9","1","8"],["-0","30","4"],["800","0","2"],["12","3","0.125"]]},"demand_column":"D","order_cost_column":"S","holding_cost_column":"H","output_column":" ","decimals":0}`

Hesap:
- 1: q = 50/8 = 6.25; E50 = 2.5 (tam yarı) → `3` (yarımda çift `2` verirdi; yanlış).
- 2: q = 18/8 = 2.25; E50 = 1.5 (tam yarı) → `2`.
- 3: D = `-0` = 0 → E50 = 0 → `0` (`-0` yazılmaz); girdi hücresi `-0` aynen taşınır.
- 4: S = 0 → q = 0 → `0`.
- 5: q = 2·12·3/0.125 = 576; E50 = 24 → `24`.
- `output_column` yalnız boşluktan oluşan ad `" "`'dir ve geçerlidir.

Çıktı: `{"ok":true,"result":{"table":{"columns":["D","S","H"," "],"rows":[["25","1","8","3"],["9","1","8","2"],["-0","30","4","0"],["800","0","2","0"],["12","3","0.125","24"]]}}}`, çıkış 0.

Örnek 3 (satırsız): Örnek 2'de `"rows":[]` → `{"ok":true,"result":{"table":{"columns":["D","S","H"," "],"rows":[]}}}`, çıkış 0. Satırsız olsa da `decimals` `9`, adı geçen bir sütunun tabloda olmaması ya da `output_column`'un tabloda bulunması INVALID_INPUT verir.

Örnek 4 (geçersiz; her biri tek başına `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2). Örnek 1'den tek değişiklikle:
- Bir `tutma_maliyeti` hücresi `"0"`, `"-0"`, `"0.0"` ya da `"-3"`; bir `talep` hücresi `"-1200"`, `""`, `" 1200"`, `"1200.0.0"`, `"1,200"` ya da `"1e3"`; bir `siparis_maliyeti` hücresi `"-50"`.
- `order_cost_column` `"talep"` (`demand_column` ile aynı); `holding_cost_column` `"Tutma_maliyeti"` (tabloda yok; harf duyarlı); `output_column` `"not"` (tabloda var); `output_column` `""`.
- `decimals` `9`, `-1`, `2.0` ya da `"2"`; `decimals` alanı yok; fazladan alan (ör. `"unit_cost_column":"c"` ya da `"holding_rate":"0.2"`).
- Bir satırda `talep` ve `siparis_maliyeti` `"99999999999999999999999999999999"`, `tutma_maliyeti` `"0.00000001"` (EOQ ≈ 1.4 × 10^36; 32 tam basamağı aşar).
