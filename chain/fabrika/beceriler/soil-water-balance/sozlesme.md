# soil-water-balance 0.1.0 sözleşmesi

Görev: tek bir parselin gün sıralı tablosunda günlük bitki su tüketimi, yağış ve uygulanan sulamadan kök bölgesi tükenmesini (depletion) ve derine sızmayı gün gün izler, tükenme izin verilen sınıra ulaştığı günleri işaretleyip önerilen net sulamayı yazar; dört yeni sütun olarak en sona ekler. Kaynak: FAO Irrigation and Drainage Paper No. 56 (Allen, Pereira, Raes, Smith, 1998), Bölüm 8: kök bölgesi su dengesi (Eş. 85), tükenmenin sınırları (Eş. 86), derine sızma (Eş. 88), kolay kullanılabilir su RAW = p × TAW (Eş. 83); aynı "checkbook" (hesap defteri) sulama planlama yöntemi USDA NRCS National Engineering Handbook Part 623, Chapter 2 (1993; ABD hükümeti belgesi, kamu malı) içinde de anlatılır. Yalnız denklemler kendi sözlerimizle ve aşağıdaki sadeleştirmelerle alınmıştır; toprak su tutma ya da p tabloları kopyalanmamış, uygulama bağlamındaki depolardan kod alınmamıştır.

Girdi: `{"table": ortak tablo, "etc_column": ad, "rain_column": ad, "irrigation_column": ad, "taw": ondalık metin, "depletion_fraction": ondalık metin, "initial_depletion": ondalık metin, "decimals": 0–8 tam sayı}`; hepsi zorunludur; başka alan yok; üç sütun adı birbirinden farklıdır. Başarı yanıtı `{"ok":true,"result":{"table": ortak tablo}}`.

## Kapsam

- Tek işlev: bir parselin gün dizisi boyunca kök bölgesi tükenmesi. Bir satır bir gündür; satır sırası gün sırasıdır. Beceri tarih sütunu almaz: tarih (ya da gün no) sütunu varsa adı geçmeyen sütun olarak aynen taşınır, hesaplanmaz, sıralanmaz, boşluk/yineleme denetlenmez. Sıralama gerekiyorsa önce table-sort-rows kullanılır. Birden çok parsel tek tabloda verilirse beceri onları tek bir parselin ardışık günleri sayar (yanlış sonuç); parsel ayırma (table-filter-rows) önce yapılmalıdır.
- ETc girdidir (crop-water-requirement ya da ölçüm). Su stresi katsayısı Ks uygulanmaz: tükenme TAW'a ulaştığında ETc azaltılmaz, yalnız tükenme TAW'da kesilir (aşağıda "kurak sınır").
- Yüzey akışı (RO) ve kılcal (kapiler) yükselme (CR) yoktur: yağış sütunu olduğu gibi kök bölgesine giren su sayılır (gerekiyorsa kullanıcı akış düşülmüş yağış verir), CR = 0.
- TAW ve p sabittir (parametre); kök derinliğinin ve p'nin mevsim içinde değişmesi, toprak tablosundan TAW hesabı (TAW = 1000·(θFC − θWP)·Zr) kapsam dışıdır. TAW, p ve başlangıç tükenmesi hiçbir yerde gömülü değildir.
- Önerilen sulama bilgidir, dengeye geri yazılmaz: bir sonraki günün hesabına yalnız `irrigation_column`'daki uygulanmış sulama girer. Sulama randımanı (brüt miktar) table-column-divide'ın, eşik işaretlemesinin başka biçimleri table-threshold-flag'in işidir.

## Birimler (bağlayıcı)

- ETc, yağış, sulama, TAW, başlangıç tükenmesi ve bütün çıktılar aynı derinlik birimindedir (mm; ETc mm/gün, yağış ve sulama o günün mm toplamı). p birimsiz orandır. Beceri birim dönüşümü yapmaz ve birimi denetleyemez.

## Girdi değerleri

- ETc (`etc_column`), yağış (`rain_column`), sulama (`irrigation_column`): ondalık metin, her biri ≥ 0 (`-0` sıfırdır ve geçerlidir). Sulama ya da yağış yoksa hücreye `0` yazılmalıdır; boş hücre geçersizdir.
- `taw` (TAW): JSON metni olarak ondalık metin, TAW > 0.
- `depletion_fraction` (p): JSON metni olarak ondalık metin, 0 < p ≤ 1 (`0` geçersiz, `1` geçerli).
- `initial_depletion` (Dr0, ilk satırdan önceki günün sonundaki tükenme): JSON metni olarak ondalık metin, 0 ≤ Dr0 ≤ TAW (iki uç dahil; `0` tarla kapasitesi demektir).
- Üç parametre JSON sayısı olarak verilemez (`"taw": 100` geçersiz) ve satır olmasa da doğrulanır.
- `decimals`: JSON tam sayısı, 0 ≤ `decimals` ≤ 8 (`2.0`, `"2"`, `true`, `null` geçersiz); satır olmasa da doğrulanır. Bütün sayısal çıktılar aynı `decimals` ile yazılır.

## Hesap

Kesin kesir (Fraction) aritmetiği; kayan nokta, `math` modülü ve ara yuvarlama yoktur. RAW = p × TAW (kesin). D_0 = Dr0. Satırlar baştan sona sırayla, i = 1, 2, … için (ETc_i, R_i, I_i o satırın değerleri, D_{i−1} bir önceki satırın kesin tükenmesi):

1. W = D_{i−1} − R_i − I_i + ETc_i (kesin).
2. Tükenme: W ≤ 0 ise D_i = 0; 0 < W ≤ TAW ise D_i = W; W > TAW ise D_i = TAW (kurak sınır: tükenme TAW'ı, solma noktasını, aşamaz; aşan ETc karşılanmamış sayılır ve hiçbir sütuna yazılmaz).
3. Derine sızma: DP_i = max(0, R_i + I_i − ETc_i − D_{i−1}) (= W < 0 ise −W, değilse 0). Kök bölgesini tarla kapasitesinin üstüne çıkaran su derine sızar.
4. Bayrak: D_i ≥ RAW ise `irrigate` = `evet`, değilse `hayir` (karşılaştırma kesin D_i ile; eşitlik `evet`).
5. Önerilen net sulama: `irrigate` `evet` ise D_i (tükenmeyi sıfırlayıp tarla kapasitesine getiren miktar), `hayir` ise 0.
6. Bir sonraki satıra kesin D_i aktarılır; yazılan yuvarlanmış değer aktarılmaz, önerilen sulama da eklenmez.

Yazım:
- `depletion` (D_i), `deep_percolation` (DP_i), `suggested_irrigation` kesin değerlerinden ayrı ayrı bir kez `decimals` kesir basamağına `half_up` (tam yarıda sıfırdan uzağa: `4.25`→`4.3`) ile yuvarlanır ve her zaman tam `decimals` kesir basamağıyla yazılır (`decimals` 0 ise nokta yazılmaz). Yuvarlama yalnız yazımdadır.
- `irrigate` hücresi tam olarak küçük harfli ASCII `evet` ya da `hayir`'dır (Türkçe karakter yok, `ı` değil `i`).
- Bütün sayısal çıktılar ≥ 0'dır; `-0` yazılmaz (`0.0`).
- Bayrak kesin değere göre konduğundan yazılan değer ile RAW yan yana kıyaslanınca son basamakta tutarsız görünebilir (ör. D_i = 49.96, RAW = 50, `decimals` 1 → `50.0` yazılır ama `hayir`); bu sözleşmeye uygundur.
- 32 tam basamak sınırı: herhangi bir satırın yuvarlanmış `depletion`, `deep_percolation` ya da `suggested_irrigation` değerinin tam kısmı 32 basamağı aşarsa (≥ 10^32; yuvarlamayla 10^32'ye ulaşma dahil; ör. çok büyük yağış ve sulama toplamından doğan DP) girdi geçersizdir.

## Çıkış

- Çıkış tablosu: girdi sütunları kendi sırasıyla ve hücreleri değiştirilmeden (`5.50` yine `5.50`), ardından sabit adlı sütunlar bu sırayla: `depletion`, `deep_percolation`, `irrigate`, `suggested_irrigation`. Satır sayısı ve sırası değişmez (satır sırası gün sırasıdır).
- Bu dört addan biri girdi tablosunda zaten varsa girdi geçersizdir (harf duyarlı: `Depletion` sorun değildir ve aynen taşınır).
- Satırlar bağımsız değildir: her satırın sonucu önceki bütün satırlara bağlıdır; aynı tarihli ya da birebir aynı iki satır iki ayrı ardışık gün sayılır. Anahtar teklik denetimi yoktur.
- Satırsız tablo: yalnız dört sütun adı eklenir, `rows` boş kalır. `taw`, `depletion_fraction`, `initial_depletion` (Dr0 ≤ TAW dahil), adı geçen sütunların varlığı ve farklılığı, sabit ad çakışması ve `decimals` yine denetlenir.

## Adlar, hücreler ve ortak kurallar

- Ortak tablo: `{"columns": [ad, ...], "rows": [[metin, ...], ...]}`; en az bir sütun; sütun adları boş olmayan ve birbirinden farklı metinlerdir; her hücre JSON metnidir; her satır başlık genişliğindedir.
- Ad eşleşmesi birebir dizgi eşitliğidir: kırpma yok, Unicode normalleştirmesi yok, harf duyarlı (`ETc` ile `etc` farklı sütundur); yalnız boşluktan oluşan ad (`" "`) geçerli bir addır ve olduğu gibi eşlenir. Boş ad (`""`) geçersizdir.
- Sütun olarak verilen üç ad tabloda vardır ve birbirinden farklıdır (aynı sütun iki parametreye verilemez).
- Ondalık metin deseni `^-?[0-9]{1,32}(\.[0-9]{1,8})?$` (nokta ayraç; baştaki sıfırlar geçerlidir, `007` = 7; `-0` sıfırdır ve çıkışta `-0` yazılmaz); hücreler ve üç parametre buna uyar. Adı geçen üç sütunda boş hücre (`""`), yalnız boşluklu ya da başı/sonu boşluklu hücre (`" 5"`), `+5`, `.5`, `5.`, `5,5`, `1e2`, `NaN` desene uymaz ve geçersizdir; boş hücreye varsayılan değer verilmez.
- Adı geçmeyen sütunların hücreleri (tarih dahil) denetlenmez (boş ya da sayı olmayan olabilir) ve aynen taşınır.
- Girdi JSON'unda yinelenen anahtar standart §5.2 gereği `INVALID_JSON`'dur (bu becerinin kuralı değildir); yinelenen sütun adı geçersizdir.
- Kurala uymayan tek bir hücre ya da alan (hangi satırda olursa olsun) bütün girdiyi INVALID_INPUT yapar; kısmi sonuç yazılmaz.
- Hata: şemaya ya da bu koşullara uymayan girdi `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2.
- Belirlenimli: kesin rasyonel aritmetik ve sabit satır sırası; aynı girdi her işletim sisteminde bayt bayt aynı çıktıyı verir.

## Elle hesaplanmış örnekler

Örnek 1 (TAW 100, p 0.5 → RAW 50, Dr0 40, `decimals` 1; derine sızma ve kesin taşıma):

Girdi: `{"table":{"columns":["tarih","etc","yagis","sulama"],"rows":[["2026-07-01","6","0","0"],["2026-07-02","5.5","0","0"],["2026-07-03","5","0","50"],["2026-07-04","4","30","0"],["2026-07-05","4.25","0","0"],["2026-07-06","0.05","0","0"]]},"etc_column":"etc","rain_column":"yagis","irrigation_column":"sulama","taw":"100","depletion_fraction":"0.5","initial_depletion":"40","decimals":1}`

Hesap:
- 07-01: W = 40 − 0 − 0 + 6 = 46 → D = 46; DP = max(0, 0 − 6 − 40) = 0; 46 < 50 → `hayir`, öneri 0.
- 07-02: W = 46 + 5.5 = 51.5 → D = 51.5; DP = 0; 51.5 ≥ 50 → `evet`, öneri 51.5.
- 07-03: W = 51.5 − 50 + 5 = 6.5 → D = 6.5; DP = max(0, 50 − 5 − 51.5) = 0; `hayir`. (Önerilen 51.5 değil, uygulanan 50 girer.)
- 07-04: W = 6.5 − 30 + 4 = −19.5 → D = 0; DP = 30 − 4 − 6.5 = 19.5; `hayir`.
- 07-05: W = 0 + 4.25 = 4.25 → D = 4.25 → `4.3` (tam yarı); DP = 0; `hayir`.
- 07-06: W = 4.25 + 0.05 = 4.30 → D = 4.3 → `4.3`. (Yazılan `4.3` taşınsaydı 4.35 → `4.4` olurdu; bu yol yanlıştır.)

Çıktı: `{"ok":true,"result":{"table":{"columns":["tarih","etc","yagis","sulama","depletion","deep_percolation","irrigate","suggested_irrigation"],"rows":[["2026-07-01","6","0","0","46.0","0.0","hayir","0.0"],["2026-07-02","5.5","0","0","51.5","0.0","evet","51.5"],["2026-07-03","5","0","50","6.5","0.0","hayir","0.0"],["2026-07-04","4","30","0","0.0","19.5","hayir","0.0"],["2026-07-05","4.25","0","0","4.3","0.0","hayir","0.0"],["2026-07-06","0.05","0","0","4.3","0.0","hayir","0.0"]]}}}`, çıkış 0.

Örnek 2 (TAW 30, p 0.8 → RAW 24, Dr0 20, `decimals` 2; RAW'a tam eşitlik, kurak sınır, adı geçmeyen boş hücre):

Girdi: `{"table":{"columns":["gun","ETc","P","I","not"],"rows":[["1","4","0","0",""],["2","7.333","0","0","sicak"],["3","2","12.5","20",""]]},"etc_column":"ETc","rain_column":"P","irrigation_column":"I","taw":"30","depletion_fraction":"0.8","initial_depletion":"20","decimals":2}`

Hesap:
- Gün 1: W = 20 + 4 = 24 → D = 24; DP = 0; 24 ≥ 24 (eşit) → `evet`, öneri 24.
- Gün 2: W = 24 + 7.333 = 31.333 > 30 → D = 30 (kurak sınır); DP = 0; `evet`, öneri 30.
- Gün 3: W = 30 − 12.5 − 20 + 2 = −0.5 → D = 0; DP = 12.5 + 20 − 2 − 30 = 0.5; `hayir`, öneri 0.

Çıktı: `{"ok":true,"result":{"table":{"columns":["gun","ETc","P","I","not","depletion","deep_percolation","irrigate","suggested_irrigation"],"rows":[["1","4","0","0","","24.00","0.00","evet","24.00"],["2","7.333","0","0","sicak","30.00","0.00","evet","30.00"],["3","2","12.5","20","","0.00","0.50","hayir","0.00"]]}}}`, çıkış 0.

Örnek 3 (satırsız): Örnek 2'nin `rows` alanı `[]` → `{"ok":true,"result":{"table":{"columns":["gun","ETc","P","I","not","depletion","deep_percolation","irrigate","suggested_irrigation"],"rows":[]}}}`, çıkış 0. Satırsız olsa da `initial_depletion` `"30.5"` (TAW'dan büyük), `depletion_fraction` `"0"` ya da `taw` `"0"` INVALID_INPUT verir.

Örnek 4 (geçersiz; her biri INVALID_INPUT, çıkış 2): ETc, yağış ya da sulama hücresi `"-1"`, `""`, `" 5"`, `"5,5"`, `"1e2"` (tablonun hangi satırında olursa olsun); `taw` `"0"`, `"-10"` ya da JSON sayısı `100`; `depletion_fraction` `"0"`, `"1.01"` ya da `"-0.5"`; `initial_depletion` `"-1"` ya da TAW'dan büyük; adı geçen sütun tabloda yok; iki parametreye aynı sütun adı; girdi tablosunda `depletion`, `deep_percolation`, `irrigate` ya da `suggested_irrigation` sütunu zaten var; `decimals` `9`, `-1`, `2.0` ya da `"2"`; fazladan alan (ör. `"date_column":"tarih"`); eksik alan.
