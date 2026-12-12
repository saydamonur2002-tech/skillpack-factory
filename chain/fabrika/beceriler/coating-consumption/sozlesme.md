# coating-consumption 0.1.0 sözleşmesi

Görev: her satırda yüzey alanı, kat sayısı, film kalınlığı (kuru ya da yaş), hacimce katı madde oranı ve uygulama veriminden teorik yayılımı (m²/L) ve boya/vernik miktarını litre olarak hesaplar ve iki yeni sütun olarak en sona ekler. Kaynak: teorik yayılım tanımı US Army Corps of Engineers EM 1110-2-3400, Painting: New Construction and Maintenance (ABD hükümeti belgesi, kamu malı): teorik kaplama = 1604 × hacimce katı % / kuru film (mil) ft²/gal; metrik eşdeğeri birim tanımından türetilir: 1 m² yüzeyde 1 µm kuru film 1 cm³ = 0,001 L katı madde hacmidir, dolayısıyla teorik yayılım = 10 × katı% / kuru film µm (m²/L) ve kuru film = yaş film × katı% / 100. Uygulama verimi (transfer efficiency) tanımı 40 CFR 60.391 (ABD federal düzenlemesi, kamu malı): yüzeye aktarılan kaplama katısının kullanılan toplam kaplama katısına oranı. Kod alınmamıştır; yalnız tanım ve formül. (ISO 12944 ve ASTM D6132 gibi telifli standartların tabloları kullanılmamıştır.)

Girdi: `{"table": ortak tablo, "area_column": ad, "coats": {"column": ad} | {"constant": ondalık metin}, "film_thickness": {"column": ad} | {"constant": ondalık metin}, "film_basis": "dry" | "wet", "solids_percent": {"column": ad} | {"constant": ondalık metin}, "efficiency": {"column": ad} | {"constant": ondalık metin}, "decimals": 0–8 tam sayı}`; `efficiency` isteğe bağlıdır (yoksa `100`, kayıpsız), diğer yedi alan zorunludur; başka alan yok; `coats`, `film_thickness`, `solids_percent`, `efficiency` nesnelerinde tam olarak bir alan. Sütun olarak verilen bütün adlar (`area_column` ve `column` biçimindekiler) birbirinden farklıdır.

Kapsam: yalnız bir satırın (yüzeyin) teorik yayılımı ve litre ihtiyacı. Yüzey alanı hesabı, pürüzlülük/gözenek ölü hacmi, inceltici payı, kutu/ambalaj yuvarlaması, birim dönüşümü ve toplamlar kapsam dışıdır (toplam table-group-sum'ın, birim dönüşümü table-column-multiply/divide'ın işidir). Kayıp ayrıca bir "kayıp oranı" alanıyla verilmez: kayıp yüzdesi k ise verim = 100 − k olarak verilir.

## Girdi değerleri ve birimler

- Yüzey alanı (`area_column`): ondalık metin, > 0, metrekare (m²).
- Kat sayısı (`coats`): ondalık metin, tam sayı değerli (`2.0` = 2, `2.5` geçersiz), ≥ 1.
- Film kalınlığı (`film_thickness`): ondalık metin, > 0, mikrometre (µm); her katın kalınlığıdır.
- `film_basis`: JSON metni, tam olarak `"dry"` (verilen kalınlık kuru film) ya da `"wet"` (verilen kalınlık yaş film); birebir dizgi eşitliği, harf duyarlı, kırpma yok (`"Dry"`, `" dry"`, `""` geçersiz). Bütün satırlara aynı anlam uygulanır; satır olmasa da doğrulanır.
- Hacimce katı madde oranı (`solids_percent`): yüzde (`50` = %50), ondalık metin, 0 < katı ≤ 100 (`100` dahil, `0` ve `100.01` geçersiz). Yaş filmde de zorunludur ve doğrulanır.
- Uygulama verimi (`efficiency`): yüzde (`80` = %80), ondalık metin, 0 < verim ≤ 100 (`100` dahil, `0` ve `100.01` geçersiz). Alan yoksa bütün satırlarda `100`.
- `-0` sıfırdır; > 0 ve ≥ 1 koşullarını sağlamaz.
- `decimals`: JSON tam sayısı 0–8 (`2.0`, `"2"`, `true` geçersiz); satır olmasa da doğrulanır.
- Sabit (`constant`) değerler JSON metni olmalıdır (`{"constant": 50}` geçersiz) ve satır olmasa da desene ve değer kurallarına uyar.

## Hesap (satır başına)

- Kuru film DFT (µm): `film_basis` `"dry"` ise DFT = kalınlık; `"wet"` ise DFT = kalınlık × katı / 100.
- Teorik yayılım R (m²/L) = 10 × katı / DFT. (Yaş filmde bu 1000 / yaş film değerine eşittir.)
- Miktar V (L) = alan × kat sayısı / R × 100 / verim = alan × kat sayısı × DFT / (10 × katı) × 100 / verim.
- Bütün ara adımlar kesin kesirdir (Fraction ya da eşdeğer kesin aritmetik; bölmeler sonlu ondalık bağlamına yapılmaz); kayan nokta ve ara yuvarlama yoktur. V, yuvarlanmamış kesin R'den (ya da doğrudan kesin formülden) hesaplanır, yazılan R'den değil.
- Her iki sonuç kesin değerinden bir kez `decimals` kesir basamağına `half_up` ile yuvarlanır (tam yarıda sıfırdan uzağa; tam yarı yalnız kesin değer tam yarıysa olur: `1.2375` → 3 basamakta `1.238`; `8.3333…` → 3 basamakta `8.333`) ve her zaman tam `decimals` kesir basamağıyla yazılır (`decimals` 0 ise nokta yazılmaz; `10` → 3 basamakta `10.000`). Yuvarlanınca sıfır kalırsa `0`, `0.00` vb. yazılır; `-0` yazılmaz.
- Yuvarlanmış sonuçlardan birinin tam kısmı 32 basamağı aşarsa (yuvarlamayla 10^32'ye ulaşma dahil) girdi geçersizdir.

## Çıkış

- Başarı: `{"ok":true,"result":{"table": çıkış tablosu}}`, çıkış 0.
- Çıkış tablosu: girdi sütunları kendi sırasıyla ve hücreleri değiştirilmeden (`2.50` yine `2.50`), ardından sabit adlı `spread_rate_m2_per_l` (R), sonra `coating_l` (V). Satır sayısı ve sırası değişmez. `spread_rate_m2_per_l` ya da `coating_l` adı girdi tablosunda varsa girdi geçersizdir.
- Satırlar bağımsızdır: aynı yüzey adı ya da birebir aynı satır birden çok kez gelirse her biri ayrı hesaplanır; birleştirme ya da toplama yoktur. Gruplama ya da anahtar sütunu yoktur.
- Satırsız tablo: yalnız `spread_rate_m2_per_l` ve `coating_l` sütun adları eklenir, `rows` boş kalır. Sabitler, `film_basis`, adı geçen sütunların varlığı, ad farklılığı ve `decimals` yine denetlenir.

## Ortak kurallar ve geçersizlik

- Ondalık metin deseni `^-?[0-9]{1,32}(\.[0-9]{1,8})?$` (nokta ayraç; `-0` sıfırdır ve çıkışta `-0` yazılmaz). Adı geçen sayı sütunlarında boş hücre (`""`), yalnız boşluklu ya da başı/sonu boşluklu hücre (`" 40"`), `+40`, `.5`, `40.`, `2,5`, `1e2` desene uymaz ve geçersizdir.
- Ortak tablo: `{"columns": [ad, ...], "rows": [[metin, ...], ...]}`; en az bir sütun; sütun adları boş olmayan ve birbirinden farklı metinlerdir; her hücre JSON metnidir; her satır başlık genişliğindedir. Ad eşleşmesi birebir dizgi eşitliğidir: kırpma yok, harf duyarlı (`Alan` ile `alan` farklıdır); yalnız boşluktan oluşan ad (`" "`) geçerli bir addır ve olduğu gibi eşlenir. Adı geçen sütunlar tabloda vardır.
- Adı geçmeyen sütunların hücreleri denetlenmez (boş ya da sayı olmayan olabilir) ve aynen taşınır.
- Yinelenen JSON anahtarı §5.2 gereği `INVALID_JSON`'dur; yinelenen sütun adı geçersizdir.
- Adı geçen sütunlarda kurala uymayan tek bir hücre bütün girdiyi INVALID_INPUT yapar.
- Hata: şemaya ya da bu koşullara uymayan girdi `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2.
- Belirlenimli: kesin aritmetik; aynı girdi her işletim sisteminde bayt bayt aynı çıktıyı verir.

## Elle hesaplanmış örnekler

Örnek 1 (kuru film; kalınlık ve katı sabit, kat sütundan, `efficiency` yok, `decimals` 2):

Girdi: `{"table":{"columns":["yuzey","alan","kat"],"rows":[["Kapak","2.5","2"],["Yan","1.2","1"]]},"area_column":"alan","coats":{"column":"kat"},"film_thickness":{"constant":"40"},"film_basis":"dry","solids_percent":{"constant":"50"},"decimals":2}`

Hesap: DFT = 40; R = 10 × 50 / 40 = 12.5 → `12.50` (her iki satır). Kapak: V = 2.5 × 2 × 40 / (10 × 50) × 100 / 100 = 200 / 500 = 0.4 → `0.40`. Yan: V = 1.2 × 1 × 40 / 500 = 0.096 → `0.10`.

Çıktı: `{"ok":true,"result":{"table":{"columns":["yuzey","alan","kat","spread_rate_m2_per_l","coating_l"],"rows":[["Kapak","2.5","2","12.50","0.40"],["Yan","1.2","1","12.50","0.10"]]}}}`

Örnek 2 (yaş film; hepsi sütundan, verim sütundan, `decimals` 3, ikinci satırda tam yarı):

Girdi: `{"table":{"columns":["no","A","n","wft","vs","eta"],"rows":[["R1","10","2","120","40","65"],["R2","3.3","3","100","35","80"]]},"area_column":"A","coats":{"column":"n"},"film_thickness":{"column":"wft"},"film_basis":"wet","solids_percent":{"column":"vs"},"efficiency":{"column":"eta"},"decimals":3}`

Hesap:
- R1: DFT = 120 × 40 / 100 = 48; R = 10 × 40 / 48 = 8.3333… → `8.333`; V = 10 × 2 × 48 / 400 × 100 / 65 = 2.4 × 100 / 65 = 3.692307… → `3.692`.
- R2: DFT = 100 × 35 / 100 = 35; R = 10 × 35 / 35 = 10 → `10.000`; V = 3.3 × 3 × 35 / 350 × 100 / 80 = 0.99 × 1.25 = 1.2375 → `1.238` (tam yarı, sıfırdan uzağa).

Çıktı: `{"ok":true,"result":{"table":{"columns":["no","A","n","wft","vs","eta","spread_rate_m2_per_l","coating_l"],"rows":[["R1","10","2","120","40","65","8.333","3.692"],["R2","3.3","3","100","35","80","10.000","1.238"]]}}}`

Örnek 3 (satırsız tablo, `decimals` 0): Örnek 1'in alanları ve `{"table":{"columns":["yuzey","alan","kat"],"rows":[]},...,"decimals":0}` → `{"ok":true,"result":{"table":{"columns":["yuzey","alan","kat","spread_rate_m2_per_l","coating_l"],"rows":[]}}}`.

Örnek 4 (geçersiz): Örnek 1'de `kat` hücresi `"1.5"`, `"0"` ya da `""` ise; `alan` hücresi `"-0"` ise; `"film_basis":"Dry"` ise; `"solids_percent":{"constant":"0"}` ya da `{"constant":"100.01"}` ise; `"efficiency":{"constant":"0"}` ise; `"coats":{"column":"alan"}` ise (aynı sütun iki kez); ya da tabloda `coating_l` adlı bir sütun varsa çıktı `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2.
