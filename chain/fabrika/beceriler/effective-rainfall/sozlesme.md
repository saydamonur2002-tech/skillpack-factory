# effective-rainfall 0.1.0 sözleşmesi

Görev: her satırda aylık toplam yağış P'den (mm) USDA SCS yönteminin basitleştirilmiş aylık biçimiyle etkili yağışı Pe hesaplar ve tek yeni sütun olarak en sona ekler. Kaynak: USDA Soil Conservation Service etkili yağış yöntemi, Technical Release No. 21 "Irrigation Water Requirements" (1970) ve USDA NRCS National Engineering Handbook Part 623, Chapter 2 (1993) (ABD hükümeti belgeleri, kamu malı); bu sözleşmenin uyguladığı basitleştirilmiş aylık formül, FAO CROPWAT programının belgelerinde (Smith, FAO Irrigation and Drainage Paper No. 46, 1992) "USDA S.C. Method" adıyla verilen iki dallı biçimdir. Yalnız formül kendi sözlerimizle alınmıştır; SCS tabloları kopyalanmamış, uygulama bağlamındaki depolardan kod alınmamıştır.

Girdi: `{"table": ortak tablo, "rainfall_column": ad, "output_column": ad, "decimals": 0–8 tam sayı}`; hepsi zorunludur; başka alan yok. Başarı yanıtı `{"ok":true,"result":{"table": ortak tablo}}`.

## Kapsam

- Tek işlev: bir satırın aylık yağışından o satırın etkili yağışı. Günlük yağıştan aylık toplam (table-group-sum), Pe'nin bitki su tüketiminden düşülmesi (crop-water-requirement) kapsam dışıdır.
- Tam SCS yöntemi kapsam dışıdır: aylık bitki su tüketimine (ETc) bağlı ilişki ve net sulama derinliğine (toprak su depolama) bağlı düzeltme çarpanı uygulanmaz; formülde yalnız P vardır. Sabit yüzde, güvenilir yağış (dependable rain) ve FAO/AGLW formülleri de bu becerinin işi değildir.
- Formül aylık toplam içindir. Günlük ya da on günlük yağış verilirse beceri bunu sezmez ve formülü yine uygular (sonuç anlamsız olur).

## Birimler (bağlayıcı)

- P ve Pe milimetredir (ay toplamı). Formüldeki 125, 250 ve 0.2/0.1 katsayıları mm içindir; inç ya da başka birimde verilen yağış dönüştürülmez ve denetlenemez.

## Girdi değerleri

- P (`rainfall_column`): ondalık metin, P ≥ 0 (`-0` sıfırdır ve geçerlidir). Üst sınır yoktur. Yağış yoksa hücreye `0` yazılmalıdır; boş hücre geçersizdir.
- `decimals`: JSON tam sayısı, 0 ≤ `decimals` ≤ 8 (`2.0`, `"2"`, `true`, `null` geçersiz); satır olmasa da doğrulanır.

## Hesap

Her satır için, kesin kesir (Fraction) aritmetiğiyle; kayan nokta, `math` modülü ve ara yuvarlama yoktur:

- P ≤ 250 ise: Pe = P × (125 − 0.2 × P) / 125.
- P > 250 ise: Pe = 125 + 0.1 × P.
- Sınır P = 250 birinci dala aittir (≤). İki dal 250'de aynı değeri verir: 250 × 75 / 125 = 150 ve 125 + 25 = 150; bu yüzden sınırın hangi dala gittiği sonucu değiştirmez, ama kod birinci dalı kullanır.
- Katsayılar kesin değerlerdir (0.2 = 1/5, 0.1 = 1/10). P ≥ 0 için 0 ≤ Pe ≤ P'dir (P = 0 → Pe = 0).

Yazım:
- Kesin Pe bir kez `decimals` kesir basamağına `half_up` (tam yarıda sıfırdan uzağa: `35.25`→`35.3`) ile yuvarlanır ve her zaman tam `decimals` kesir basamağıyla yazılır (`decimals` 0 ise nokta yazılmaz).
- Sonuç ≥ 0 olduğundan eksi değer çıkmaz; `-0` yazılmaz (P = `-0` → `0.00`).
- 32 tam basamak sınırı: yuvarlanmış Pe'nin tam kısmı 32 basamağı aşarsa (≥ 10^32; yuvarlamayla 10^32'ye ulaşma dahil) girdi geçersizdir. (Desen P'yi 10^32'nin altında tuttuğundan ve Pe ≤ P olduğundan bu durum pratikte oluşmaz; kural yine de bağlayıcıdır.)

## Çıkış

- Çıkış tablosu: girdi sütunları kendi sırasıyla ve hücreleri değiştirilmeden (`100.0` yine `100.0`), ardından `output_column`. Satır sayısı ve sırası değişmez.
- `output_column` girdi tablosunda zaten varsa girdi geçersizdir (harf duyarlı); `output_column` boş ad (`""`) olamaz.
- Satırlar bağımsızdır: aynı ay ya da birebir aynı satır birden çok kez gelirse her biri ayrı hesaplanır; anahtar teklik denetimi, birleştirme ya da toplama yoktur.
- Satırsız tablo: yalnız `output_column` adı eklenir, `rows` boş kalır. `rainfall_column`'ın varlığı, `output_column` çakışması ve `decimals` yine denetlenir.

## Adlar, hücreler ve ortak kurallar

- Ortak tablo: `{"columns": [ad, ...], "rows": [[metin, ...], ...]}`; en az bir sütun; sütun adları boş olmayan ve birbirinden farklı metinlerdir; her hücre JSON metnidir; her satır başlık genişliğindedir.
- Ad eşleşmesi birebir dizgi eşitliğidir: kırpma yok, Unicode normalleştirmesi yok, harf duyarlı (`P` ile `p` farklı sütundur); yalnız boşluktan oluşan ad (`" "`) geçerli bir addır ve olduğu gibi eşlenir. Boş ad (`""`) geçersizdir.
- `rainfall_column` tabloda vardır.
- Ondalık metin deseni `^-?[0-9]{1,32}(\.[0-9]{1,8})?$` (nokta ayraç; baştaki sıfırlar geçerlidir, `007` = 7; `-0` sıfırdır ve çıkışta `-0` yazılmaz). Yağış sütununda boş hücre (`""`), yalnız boşluklu ya da başı/sonu boşluklu hücre (`" 40"`), `+40`, `.5`, `40.`, `40,5`, `1e2`, `NaN` desene uymaz ve geçersizdir; boş hücreye varsayılan değer verilmez.
- Adı geçmeyen sütunların hücreleri denetlenmez (boş ya da sayı olmayan olabilir) ve aynen taşınır.
- Girdi JSON'unda yinelenen anahtar standart §5.2 gereği `INVALID_JSON`'dur (bu becerinin kuralı değildir); yinelenen sütun adı geçersizdir.
- Kurala uymayan tek bir hücre ya da alan bütün girdiyi INVALID_INPUT yapar; kısmi sonuç yazılmaz.
- Hata: şemaya ya da bu koşullara uymayan girdi `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2.
- Belirlenimli: kesin rasyonel aritmetik; aynı girdi her işletim sisteminde bayt bayt aynı çıktıyı verir.

## Elle hesaplanmış örnekler

Örnek 1 (iki dal ve sınır, `decimals` 2):

Girdi: `{"table":{"columns":["ay","P"],"rows":[["Oca","0"],["Sub","12.3"],["Mar","100"],["Nis","249.99"],["May","250"],["Haz","250.01"],["Tem","300"]]},"rainfall_column":"P","output_column":"Pe","decimals":2}`

Hesap:
- Oca: P = 0 → Pe = 0 → `0.00`.
- Sub: 12.3 × (125 − 2.46) / 125 = 12.3 × 122.54 / 125 = 1507.242 / 125 = 12.057936 → `12.06`.
- Mar: 100 × (125 − 20) / 125 = 10500 / 125 = 84 → `84.00`.
- Nis: 249.99 × (125 − 49.998) / 125 = 249.99 × 75.002 / 125 = 18749.74998 / 125 = 149.99799984 → `150.00`.
- May: P = 250 birinci dal: 250 × 75 / 125 = 150 → `150.00`.
- Haz: P > 250: 125 + 25.001 = 150.001 → `150.00`.
- Tem: 125 + 30 = 155 → `155.00`.

Çıktı: `{"ok":true,"result":{"table":{"columns":["ay","P","Pe"],"rows":[["Oca","0","0.00"],["Sub","12.3","12.06"],["Mar","100","84.00"],["Nis","249.99","150.00"],["May","250","150.00"],["Haz","250.01","150.00"],["Tem","300","155.00"]]}}}`, çıkış 0.

Örnek 2 (tam yarı, `decimals` 1 ve 0; `-0`; adı geçmeyen boş hücre):

Girdi: `{"table":{"columns":["ay","yagis","not"],"rows":[["Agu","37.5",""],["Eyl","-0","kurak"]]},"rainfall_column":"yagis","output_column":"etkili","decimals":1}`

Hesap:
- Agu: 37.5 × (125 − 7.5) / 125 = 37.5 × 117.5 / 125 = 4406.25 / 125 = 35.25 → `35.3` (tam yarı, sıfırdan uzağa).
- Eyl: P = 0 → `0.0` (`-0` yazılmaz).

Çıktı: `{"ok":true,"result":{"table":{"columns":["ay","yagis","not","etkili"],"rows":[["Agu","37.5","","35.3"],["Eyl","-0","kurak","0.0"]]}}}`, çıkış 0.

Aynı girdi `"decimals":0` ile: Agu 35.25 → `35`, Eyl → `0`; çıktı `{"ok":true,"result":{"table":{"columns":["ay","yagis","not","etkili"],"rows":[["Agu","37.5","","35"],["Eyl","-0","kurak","0"]]}}}`, çıkış 0.

Örnek 3 (satırsız): Örnek 1'in `rows` alanı `[]` → `{"ok":true,"result":{"table":{"columns":["ay","P","Pe"],"rows":[]}}}`, çıkış 0. Satırsız olsa da `output_column` `"P"` ya da `decimals` `9` INVALID_INPUT verir.

Örnek 4 (geçersiz; her biri INVALID_INPUT, çıkış 2): P hücresi `"-0.01"`, `"-5"`, `""`, `" 40"`, `"40,5"`, `"1e2"`; `rainfall_column` tabloda yok; `output_column` tabloda zaten var ya da `""`; `decimals` `9`, `-1`, `2.0` ya da `"2"`; fazladan alan (ör. `"method":"scs"`); eksik alan.
