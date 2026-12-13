# concrete-mix-quantities 0.1.0 sözleşmesi

Görev: her satırda (bir karışım) 1 m³ beton için verilen su miktarı, su/çimento oranı, hava içeriği, özgül ağırlıklar ve iri agrega miktarından mutlak hacim yöntemiyle çimento, su, ince agrega ve iri agrega miktarlarını (kg/m³) hesaplar ve dört yeni sütun olarak en sona ekler. Kaynak: mutlak hacim (absolute volume) yönteminin tanımı; US Bureau of Reclamation, Concrete Manual (ABD hükümeti yayını, kamu malı) ve FHWA, Integrated Materials and Construction Practices for Concrete Pavement (FHWA-HIF-07-004, ABD hükümeti yayını): bir bileşenin mutlak hacmi = kütle / (özgül ağırlık × suyun yoğunluğu); 1 m³ betonda çimento, su, hava, ince ve iri agrega mutlak hacimlerinin toplamı 1 m³'tür; ince agrega kalan hacimden bulunur. ACI 211.1 ve TS EN 206 tabloları (su miktarı, iri agrega hacim oranı, hava içeriği önerileri) alınmaz; bu değerlerin hepsi girdidir. Kod alınmamıştır; yalnız tanım ve formül.

Girdi: `{"table": ortak tablo, "water_column": ad, "wc_ratio_column": ad, "air_content_column": ad, "cement_sg_column": ad, "fine_sg_column": ad, "coarse_sg_column": ad, "coarse_mass_column": ad, "water_density": ondalık metin, "decimals": 0–8 tam sayı}`; bütün alanlar zorunludur, başka alan yok. Başarı yanıtı `{"ok":true,"result":{"table": ortak tablo}}`.

## Kapsam

- Tek işlev: bir karışımın 1 m³ için malzeme miktarları. Su miktarının, su/çimento oranının, hava içeriğinin ya da iri agrega miktarının seçimi (dayanım, işlenebilirlik, en büyük agrega tanesi tablolarından), agrega nem ve su emme düzeltmesi (aggregate-moisture-correction), katkı maddeleri ve mineral katkılar, harman (batch) hacmine çarpma (table-column-multiply) ve maliyet kapsam dışıdır.
- Bir satır bir karışımdır. Anahtar sütunu yoktur: aynı değerli satırlar ayrı ayrı hesaplanır, yinelenen satır hata değildir.
- Agrega kütleleri ve özgül ağırlıkları kuru-yüzey-doygun (KYD / SSD) esaslı kabul edilir; beceri bunu denetleyemez. Katkı ve mineral katkı hacmi yoktur (bağlayıcı yalnız çimentodur).
- Hiçbir standart ya da kurum değeri gömülü değildir: çimento özgül ağırlığı (ör. 3.15), agrega özgül ağırlıkları, suyun yoğunluğu (ör. 1000 kg/m³), hava içeriği her istekte verilir.
- 025-01 zincirinde girdi csv-table-read'den gelir, çıkış doğrudan table-xlsx-write'a gider.

## Girdi değerleri

Her satır için (sütunlardan):

- W = `water_column`: 1 m³ betondaki karışım suyu, kg. W > 0.
- R = `wc_ratio_column`: su/çimento oranı (kütlece, birimsiz). R > 0. Üst sınır yoktur.
- A = `air_content_column`: hava içeriği, hacimce yüzde (`2` = %2). A ≥ 0 (A ≥ 100 her zaman aşağıdaki V_ince ≤ 0 kuralıyla geçersiz olur).
- G_ç = `cement_sg_column`, G_i = `fine_sg_column`, G_ir = `coarse_sg_column`: çimento, ince agrega ve iri agrega özgül ağırlıkları (birimsiz). Her biri > 0.
- M_ir = `coarse_mass_column`: 1 m³ betondaki iri agrega kütlesi, kg (KYD). M_ir > 0.

İstek düzeyinde:

- ρ_s = `water_density`: suyun yoğunluğu, kg/m³; JSON metni olarak ondalık metin (`1000` sayı tipi geçersiz) ve > 0. Satır olmasa da doğrulanır.
- `decimals`: JSON tam sayısı, 0 ≤ `decimals` ≤ 8 (`1.0`, `"1"`, `true`, `null` geçersiz); satır olmasa da doğrulanır. Dört çıkış aynı `decimals` ile yazılır.
- Yedi sütun adı alanı JSON metnidir (`null` geçersiz), tabloda vardır ve birbirinden farklıdır (aynı sütun iki parametreye verilemez).

## Hesap

Her satır için, hedef hacim tanım gereği 1 m³'tür:

1. Çimento: M_ç = W / R.
2. Mutlak hacimler (m³): V_ç = M_ç / (G_ç × ρ_s); V_su = W / ρ_s; V_hava = A / 100; V_ir = M_ir / (G_ir × ρ_s).
3. İnce agrega hacmi: V_ince = 1 − V_ç − V_su − V_hava − V_ir.
4. V_ince ≤ 0 ise (eşitlik dahil) girdi geçersizdir; bütün istek INVALID_INPUT olur.
5. İnce agrega: M_ince = V_ince × G_i × ρ_s.
6. Su ve iri agrega çıkışları girdideki W ve M_ir değerleridir (yalnız biçimlenir).

- Hesap kesindir (Fraction ya da kesin Decimal); kayan nokta ve ara yuvarlama yoktur. V_ince kesin değeriyle karşılaştırılır.
- Her çıkış kesin değerinden bir kez, birbirinden bağımsız olarak `decimals` kesir basamağına `half_up` ile yuvarlanır (tam yarıda sıfırdan uzağa: `427.5` → 0 basamakta `428`, `666.25` → 1 basamakta `666.3`; `half_even` olsaydı `428` ve `666.2` olurdu) ve her zaman tam `decimals` kesir basamağıyla yazılır (`decimals` 0 ise nokta yazılmaz; `180` → 1 basamakta `180.0`). Yuvarlanmış dört değerin hacim toplamı tam 1 m³ vermeyebilir; bu sözleşmeye uygundur.
- Sonuçlar > 0'dır; `-0` yazılmaz. Yuvarlanmış ince agrega `0` ya da `0.0` olabilir (V_ince > 0 ama çok küçükse); bu geçerlidir.
- 32 tam basamak sınırı: yuvarlanmış dört sonuçtan birinin tam kısmı 32 basamağı aşarsa (≥ 10^32; yuvarlamayla 10^32'ye ulaşma dahil) girdi geçersizdir.

## Çıkış

- Çıkış tablosu: girdi sütunları kendi sırasıyla ve hücreleri değiştirilmeden (`2.70` yine `2.70`), ardından sırasıyla sabit adlı `cement_kg`, `water_kg`, `fine_aggregate_kg`, `coarse_aggregate_kg`. Satır sayısı ve sırası değişmez.
- Bu dört addan biri girdi tablosunda varsa girdi geçersizdir (harf duyarlı: `Cement_kg` sorun değildir ve aynen taşınır).
- Satırsız tablo: yalnız dört sütun adı eklenir, `rows` boş kalır. Sütun adlarının varlığı ve farklılığı, ad çakışmaları, `water_density` ve `decimals` yine denetlenir.

## Adlar, hücreler ve ortak kurallar

- Ortak tablo: `{"columns": [ad, ...], "rows": [[metin, ...], ...]}`; en az bir sütun; sütun adları boş olmayan ve birbirinden farklı metinlerdir; her hücre JSON metnidir; her satır başlık genişliğindedir.
- Ad eşleşmesi birebir dizgi eşitliğidir: kırpma yok, Unicode normalleştirmesi yok, harf duyarlı (`Su` ile `su` farklı sütundur); yalnız boşluktan oluşan ad (`" "`) geçerli bir addır ve olduğu gibi eşlenir. Boş ad (`""`) geçersizdir.
- Ondalık metin deseni `^-?[0-9]{1,32}(\.[0-9]{1,8})?$` (nokta ayraç; baştaki sıfırlar geçerlidir, `007` = 7; `-0` sıfırdır ve çıkışta `-0` yazılmaz); hem adı geçen yedi sütunun hücreleri hem `water_density` buna uyar. Bu hücrelerde boş hücre (`""`), yalnız boşluklu ya da başı/sonu boşluklu hücre (`" 180"`), `+180`, `.5`, `5.`, `0,45`, `1e3`, `NaN` desene uymaz ve geçersizdir; varsayılan değer verilmez. Desene uyan ama aralık koşulunu sağlamayan değer (`-0` su/çimento oranı, `-1` hava) de geçersizdir.
- Adı geçmeyen sütunların hücreleri denetlenmez (boş ya da sayı olmayan olabilir) ve aynen taşınır.
- Girdi JSON'unda yinelenen anahtar standart §5.2 gereği `INVALID_JSON`'dur (bu becerinin kuralı değildir); yinelenen sütun adı INVALID_INPUT'tur.
- Kurala uymayan tek bir hücre, alan ya da V_ince ≤ 0 olan tek bir satır bütün girdiyi INVALID_INPUT yapar; kısmi sonuç yazılmaz.
- Hata: şemaya ya da bu koşullara uymayan girdi `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2.
- Belirlenimli: kesin aritmetik; aynı girdi her işletim sisteminde bayt bayt aynı çıktıyı verir.

## Elle hesaplanmış örnekler

Değerler yalnız örnektir; beceri bir standart karışımı tanımaz.

Örnek 1 (`decimals` 1, ρ_s = 1000):

Girdi: `{"table":{"columns":["karisim","su","wc","hava","gc","gi","gir","iri"],"rows":[["K1","180","0.45","2","3.15","2.65","2.70","1100"],["K2","160","0.5","4","3","2.5","2.5","1000"]]},"water_column":"su","wc_ratio_column":"wc","air_content_column":"hava","cement_sg_column":"gc","fine_sg_column":"gi","coarse_sg_column":"gir","coarse_mass_column":"iri","water_density":"1000","decimals":1}`

Hesap:
- K1: M_ç = 180 / 0.45 = 400 → `400.0`. V_ç = 400 / 3150 = 0.126984…; V_su = 0.18; V_hava = 0.02; V_ir = 1100 / 2700 = 0.407407…; V_ince = 1 − 0.126984… − 0.18 − 0.02 − 0.407407… = 251/945 = 0.265608…; M_ince = 251/945 × 2.65 × 1000 = 133030/189 = 703.8624… → `703.9`. Su `180.0`, iri `1100.0`.
- K2: M_ç = 160 / 0.5 = 320 → `320.0`. V_ç = 320 / 3000 = 0.106666…; V_su = 0.16; V_hava = 0.04; V_ir = 1000 / 2500 = 0.4; V_ince = 22/75 = 0.293333…; M_ince = 22/75 × 2500 = 2200/3 = 733.333… → `733.3`. Su `160.0`, iri `1000.0`.

Çıktı: `{"ok":true,"result":{"table":{"columns":["karisim","su","wc","hava","gc","gi","gir","iri","cement_kg","water_kg","fine_aggregate_kg","coarse_aggregate_kg"],"rows":[["K1","180","0.45","2","3.15","2.65","2.70","1100","400.0","180.0","703.9","1100.0"],["K2","160","0.5","4","3","2.5","2.5","1000","320.0","160.0","733.3","1000.0"]]}}}`, çıkış 0.

Örnek 2 (`decimals` 0; tam yarı; sonsuz ondalık; adı geçmeyen sütunda boş hücre):

Girdi: `{"table":{"columns":["id","not","W","R","A","Gc","Gi","Gir","Mir"],"rows":[["M1","","171","0.4","2","3","2.5","2.5","1000"],["M2","deneme","185","0.42","1.5","3.1","2.6","2.7","1050"]]},"water_column":"W","wc_ratio_column":"R","air_content_column":"A","cement_sg_column":"Gc","fine_sg_column":"Gi","coarse_sg_column":"Gir","coarse_mass_column":"Mir","water_density":"1000","decimals":0}`

Hesap:
- M1: M_ç = 171 / 0.4 = 427.5 (tam yarı) → `428`. V_ç = 427.5 / 3000 = 0.1425; V_su = 0.171; V_hava = 0.02; V_ir = 1000 / 2500 = 0.4; V_ince = 0.2665; M_ince = 0.2665 × 2.5 × 1000 = 666.25 → `666`. Su `171`, iri `1000`.
- M2: M_ç = 185 / 0.42 = 9250/21 = 440.476… → `440`. V_ç = (9250/21) / 3100 = 0.142089…; V_su = 0.185; V_hava = 0.015; V_ir = 1050 / 2700 = 0.388888…; V_ince = 2627/9765 = 0.269022…; M_ince = 2627/9765 × 2.6 × 1000 = 1366040/1953 = 699.457… → `699`. Su `185`, iri `1050`.

Çıktı: `{"ok":true,"result":{"table":{"columns":["id","not","W","R","A","Gc","Gi","Gir","Mir","cement_kg","water_kg","fine_aggregate_kg","coarse_aggregate_kg"],"rows":[["M1","","171","0.4","2","3","2.5","2.5","1000","428","171","666","1000"],["M2","deneme","185","0.42","1.5","3.1","2.6","2.7","1050","440","185","699","1050"]]}}}`, çıkış 0.

Örnek 3 (satırsız): Örnek 2'nin `rows` alanı `[]` → `{"ok":true,"result":{"table":{"columns":["id","not","W","R","A","Gc","Gi","Gir","Mir","cement_kg","water_kg","fine_aggregate_kg","coarse_aggregate_kg"],"rows":[]}}}`, çıkış 0. Satırsız olsa da `water_density` `1000` (sayı tipi) ya da `"0"`, `decimals` `9`, tabloda olmayan bir sütun adı ya da iki parametreye aynı sütun INVALID_INPUT verir.

Örnek 4 (geçersiz; her biri INVALID_INPUT, çıkış 2):
- Sınır: satır `["S","180","0.5","2","3","2.65","2.5","1700"]` (Örnek 1 sütunlarıyla, ρ_s = 1000): M_ç = 360; V_ç = 360 / 3000 = 0.12; V_su = 0.18; V_hava = 0.02; V_ir = 1700 / 2500 = 0.68; V_ince = 1 − 1 = 0 → V_ince ≤ 0, geçersiz (aynı tablodaki geçerli satırlar da yazılmaz).
- Hava `"5"` ile su `"200"`, oran `"0.3"`, gc `"3.15"`, gir `"2.7"`, iri `"1500"`: V_ince = 1 − 0.211640… − 0.2 − 0.05 − 0.555555… < 0.
- Hücre: su `"0"`, oran `"0"`, hava `"-1"`, gc `"0"`, iri `"0"`, su `""`, su `" 180"`, oran `"0,45"`, iri `"1e3"`.
- Alan: `water_density` eksik, `"-1000"` ya da `1000` (sayı tipi); `decimals` `-1`, `9` ya da `1.0`; `water_column` `null`; `fine_sg_column` ile `coarse_sg_column` aynı ad; `water_column` `"Su"` verilip tabloda `su` var; fazladan alan (ör. `"volume":"1"`); tabloda `cement_kg` adlı sütun var.
