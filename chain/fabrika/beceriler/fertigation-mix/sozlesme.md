# fertigation-mix 0.1.0 sözleşmesi

Görev: her satırda bir gübrenin hedef besin derişimi, besin içeriği, enjeksiyon (stok) oranı ve tank hacminden o gübrenin stok tankına konacak miktarını (kg) hesaplar ve tek yeni sütun olarak en sona ekler. Kaynak: kütle/hacim derişimi ve seyreltme dengesi (stok derişimi × stok hacmi = sulama suyu derişimi × su hacmi; genel kimya tanımı) ve SI birim ilişkileri NIST SP 811 (ABD hükümeti belgesi, kamu malı); seyreltik sulu çözeltide ppm = mg/L kabulü bu sözleşmenin tanımıdır. Gübre içerik tabloları ve etiket değerleri beceriye gömülmez; değerler girdi sütunlarından gelir.

Girdi: `{"table": ortak tablo, "stock_ratio": tam sayı, "tank_volume_l": ondalık metin, "decimals": 0–8 tam sayı}`; dört alanın hepsi zorunlu, başka alan yok. Tablonun sütun adları sabittir: `fertilizer`, `target_ppm`, `nutrient_pct`, `tank` tabloda bulunmalıdır (sırası serbest; ek sütunlar olabilir).

- Satır başına sütunlar: `fertilizer` gübre adı (metin etiket); `target_ppm` sulama suyunda bu satırın karşıladığı besinin hedef derişimi (mg/L, ≥ 0); `nutrient_pct` gübredeki o besinin kütlece yüzdesi (%, 0 < x ≤ 100); `tank` gübrenin konacağı stok tankı, tam olarak `A` ya da `B`.
- Parametreler: `stock_ratio` enjeksiyon oranı R (1:R; `100` = stok çözeltisi sulama suyunun 100 katı derişik), JSON tam sayısı, 1 ≤ R ≤ 1000000 (`100.0`, `"100"`, `true`, `0` geçersiz); `tank_volume_l` her stok tankının hacmi V (L), ondalık metin, > 0; `decimals` JSON tam sayısı, 0 ≤ `decimals` ≤ 8 (`2.0`, `"2"`, `true`, `-1`, `9` geçersiz). Üçü de satır olmasa da doğrulanır. A ve B tankı aynı V hacmindedir.
- Kapsam: her satır tek bir besin hedefini tek bir gübreyle karşılar. Bir gübrenin ikinci besinden yaptığı katkı (ör. iki besin içeren gübre) hesaba katılmaz, satırlar arasında mahsup yapılmaz; bu kapsam dışıdır. Tank ayrımına (kalsiyumlu gübreler ile fosfat/sülfatlı gübrelerin ayrılması) kullanıcı `tank` sütunuyla karar verir; beceri gübre adına ya da içeriğine bakmaz, uyumluluk denetimi yapmaz.
- Hesap adımları (hepsi `Fraction` ile kesin, ara yuvarlama yok):
  1. Sulama suyunda gereken gübre (g/L): q = target_ppm / (nutrient_pct × 10). Gerekçe: target_ppm mg/L besin; gübre mg/L = target_ppm / (nutrient_pct / 100); g/L için 1000'e bölünür.
  2. Stok çözeltisi derişimi (g/L): q × R.
  3. Tanka konacak gübre (kg): stock_kg = q × R × V / 1000 = target_ppm × R × V / (nutrient_pct × 10000).
- Yuvarlama yalnız son adımda: stock_kg kesin değerden `decimals` kesir basamağına `half_up` ile yuvarlanır (tam yarıda sıfırdan uzağa: `0.005`→`0.01`, `50.025`→`50.03`) ve her zaman tam `decimals` kesir basamağıyla yazılır (`decimals` 0 ise nokta yazılmaz; `20` → `decimals` 2 ile `20.00`). `target_ppm` 0 ise sonuç sıfırdır ve `0.00` gibi yazılır; sonuçlar daima ≥ 0'dır, `-0` yazılmaz.
- Sonuç sınırı: yuvarlanmış stock_kg tam kısmı en çok 32 basamak olmalıdır (ondalık metin deseni); aşarsa bütün girdi INVALID_INPUT olur.
- Çıkış: girdi tablosunun bütün sütunları aynı sırayla, ardından `stock_kg`. Satırlar girdi sırasıyla; girdi hücreleri değiştirilmeden kopyalanır. A ve B tankı toplamları ya da ayrı tank tabloları üretilmez (zincir gerekirse `table-group-sum` ile `tank` üzerinden toplar). Başarı: `{"ok":true,"result":{"table":{"columns":[...],"rows":[...]}}}`.
- Satırsız tablo: parametreler ve sabit sütun adlarının varlığı yine doğrulanır, sonuç yalnız `stock_kg` adı eklenmiş satırsız tablodur.
- `tank` hücresi birebir `A` ya da `B` olmalıdır: harf duyarlı ve kırpmasız (`a`, `b`, `" A"`, `"A "`, `AB`, `""` geçersiz).
- `fertilizer` hücresi boş (`""`) olamaz ve yalnız boşluk karakterlerinden oluşamaz (Python `str.isspace()` doğru dönen hücre geçersiz); bunun dışında içeriği denetlenmez, kırpılmaz ve aynen kopyalanır. Aynı gübre adı birden çok satırda (aynı ya da farklı tankta) bulunabilir: yinelenen ad geçerlidir, satırlar birleştirilmez, her satır ayrı hesaplanır. Adlar karşılaştırılmadığı için harf duyarlılığı sonucu etkilemez.
- Ondalık metin deseni `^-?[0-9]{1,32}(\.[0-9]{1,8})?$` (nokta ayraç; `+`, üs, virgül, baş ya da sondaki boşluk geçersiz; baştaki sıfırlar geçerlidir; `-0` sıfırdır: `target_ppm` için geçerli, `nutrient_pct` ve `tank_volume_l` için > 0 koşulunu karşılamaz). `target_ppm` ve `nutrient_pct` hücreleri ile `tank_volume_l` buna uyar; boş ya da yalnız boşluklu hücre desene uymadığı için geçersizdir.
- Sütun adları birebir dizgi eşitliğiyle eşleşir: harf duyarlı (`Tank` ≠ `tank`), kırpma yok (`"tank "` sabit ad sayılmaz). Ortak tablo: `columns` boş olmayan, öğeleri boş olmayan ve birbirinden farklı metin dizisidir (yinelenen sütun adı geçersiz); her satır metin hücrelerinden oluşur ve başlık genişliğindedir. Dört sabit sütun tabloda vardır; `stock_kg` tabloda yoktur. Adı geçmeyen sütunların hücreleri metin olmak dışında denetlenmez ve aynen kopyalanır.
- JSON çözümleme (bozuk JSON, çift anahtar, boyut sınırı) ortak sarmalayıcının işidir; bu sözleşme çözümlenmiş tek bir JSON nesnesini tanımlar.
- Kurala uymayan tek bir hücre bütün girdiyi INVALID_INPUT yapar.
- Hata: şemaya ya da bu koşullara uymayan girdi `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2.

Örnek 1 (elle hesap, R = 100, V = 200 L, `decimals` 2):

Girdi `{"table":{"columns":["fertilizer","target_ppm","nutrient_pct","tank"],"rows":[["G1","150","15","A"],["G2","50","22.7","B"],["G3","0","40","B"]]},"stock_ratio":100,"tank_volume_l":"200","decimals":2}`

- G1: q = 150 / (15 × 10) = 1 g/L; stock_kg = 1 × 100 × 200 / 1000 = 20 → `20.00`.
- G2: q = 50 / 227 g/L; stock_kg = 50 × 100 × 200 / (22.7 × 10000) = 1 000 000 / 227 000 = 4.40528… → `4.41`.
- G3: target 0 → `0.00`.

Çıktı `{"ok":true,"result":{"table":{"columns":["fertilizer","target_ppm","nutrient_pct","tank","stock_kg"],"rows":[["G1","150","15","A","20.00"],["G2","50","22.7","B","4.41"],["G3","0","40","B","0.00"]]}}}`, çıkış 0.

Örnek 2 (elle hesap, tam yarı, R = 200, V = 1000.5 L, `decimals` 2; sütun sırası farklı ve ek sütunlu):

Girdi `{"table":{"columns":["tank","note","fertilizer","nutrient_pct","target_ppm"],"rows":[["A","x","G4","50","125"],["B","","G4","100","0.025"]]},"stock_ratio":200,"tank_volume_l":"1000.5","decimals":2}`

- 1. satır: stock_kg = 125 × 200 × 1000.5 / (50 × 10000) = 25 012 500 / 500 000 = 50.025 → `half_up` ile `50.03`.
- 2. satır: stock_kg = 0.025 × 200 × 1000.5 / (100 × 10000) = 5002.5 / 1 000 000 = 0.0050025 → `0.01`.
- Aynı ad `G4` iki satırda geçerlidir; boş `note` hücresi denetlenmez.

Çıktı `{"ok":true,"result":{"table":{"columns":["tank","note","fertilizer","nutrient_pct","target_ppm","stock_kg"],"rows":[["A","x","G4","50","125","50.03"],["B","","G4","100","0.025","0.01"]]}}}`, çıkış 0.

Örnek 3 (geçersiz): Örnek 1'de G1 satırının `tank` hücresi `"a"`, ya da G2 satırının `nutrient_pct` hücresi `"0"` ya da `"100.5"`, ya da `stock_ratio` `0` ya da `100.0` → `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2.
