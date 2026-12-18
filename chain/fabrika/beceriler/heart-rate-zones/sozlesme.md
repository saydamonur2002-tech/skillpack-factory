# heart-rate-zones 0.1.0 sözleşmesi

Görev: her satırda yaş ve dinlenik nabızdan Karvonen (yedek nabız) yöntemiyle tek bir hedef nabız bölgesinin alt ve üst sınırını vuruş/dakika (bpm) olarak hesaplar ve bunları iki yeni sütun olarak en sona ekler. Kaynak: Karvonen ve ark. 1957 yedek nabız (heart rate reserve) yöntemi ve Fox ve ark. 1971 "220 − yaş" en yüksek nabız tahmini; formül ve katsayılar sayısal olgu olarak verilir, kendi sözlerimle yazıldı (atıf bellekten, doğrulanmadı). Kılavuz metni, ders kitabı ya da uygulama belgesinden metin, bölge tablosu ya da kod kopyalanmadı.

Kapsam: bu beceri tıbbi değerlendirme, egzersiz reçetesi, antrenman programı ya da sağlık tavsiyesi değildir. Çıktı yalnız formülün verdiği iki sayıdır; bölge adı ("yağ yakımı" vb.), güvenli/güvensiz yargısı ya da yoğunluk önerisi üretilmez. Yüzdeleri seçmek kullanıcının ya da zincirin işidir. En yüksek nabız yalnız 220 − yaş (Fox) ile tahmin edilir; Tanaka, Gellish ve diğer tahminler, ölçülmüş en yüksek nabız ve başka her düzeltme kapsam dışıdır; tahmin seçen bir kip alanı yoktur.

Tek bölge: bir çağrı tek bir bölge (bir alt ve bir üst yüzde) hesaplar. `lower_percent` ve `upper_percent` kip değildir, aynı görevin (aynı formülün) parametreleridir (standart §3). Beş bölgeli tablo isteyen zincir beceriyi beş kez, her seferinde başka yüzde çifti ve başka yeni sütun adlarıyla çağırır (ör. 50–60, 60–70, 70–80, 80–90, 90–100); yeni sütun adları tabloda bulunmamalı olduğundan her çağrının adları öncekilerden farklıdır. Komşu bölgelerin ortak sınır yüzdesi iki çağrıda aynı nabzı verir.

Girdi: `{"table": ortak tablo, "age_column": ad, "resting_hr_column": ad, "lower_percent": tam sayı, "upper_percent": tam sayı, "lower_column": ad, "upper_column": ad}`; yedi alan da zorunlu, başka alan yok.

- Ortak tablo `{"columns": [ad, ...], "rows": [[hücre, ...], ...]}` biçimindedir (yalnız bu iki alan). Sütun adları boş değil ve benzersizdir, her satır başlık genişliğindedir, her hücre JSON dizgisidir (sayı, `null` ya da başka tür hücre, hangi sütunda olursa olsun, geçersizdir).
- `age_column` yaş sütunudur: tam yıl, tam sayı metni, deseni `^[0-9]{1,32}$` (nokta, işaret, boşluk yok; `40.0`, `+40`, `-40`, `40.2`, `" 40"` geçersiz; baştaki sıfır kabul edilir, `040` = 40) ve 10 ≤ yaş ≤ 100 (uçlar dahil; `9` ve `101` geçersiz). Gerekçe: sınır bu sözleşmenin tasarım kararıdır; tahminin çocukta ve çok ileri yaşta güvenilirliği bu beceride iddia edilmez ve sınır en yüksek nabzı 120–210 arasında tutar.
- `resting_hr_column` dinlenik nabız sütunudur (bpm): tam sayı metni, aynı desen ve 30 ≤ dinlenik ≤ 120 (uçlar dahil; `29` ve `121` geçersiz).
- En yüksek nabız M = 220 − yaş. Dinlenik ≥ M ise (yedek nabız ≤ 0) satır, dolayısıyla bütün girdi geçersizdir (ör. yaş 100, dinlenik 120: M = 120). Dinlenik = M − 1 geçerlidir.
- `lower_percent` ve `upper_percent` JSON tam sayılarıdır (`60.0`, `"60"`, `true` geçersiz) ve 0 < `lower_percent` < `upper_percent` ≤ 100 (eşitlik geçersiz; `0`, `101`, eksi değer geçersiz). Satır olmasa da doğrulanır. Yüzde kesir alamaz; `decimals` alanı yoktur.
- `age_column` ve `resting_hr_column` tabloda vardır ve birbirinden farklıdır. `lower_column` ve `upper_column` tabloda yoktur ve birbirinden farklıdır.
- Ad kuralları: istekteki dört ad boş olamaz ve yalnız boşluk karakterlerinden (Python `str.isspace()` doğru) oluşamaz. Eşleşme birebir dizgi eşitliğidir: harf duyarlıdır (`Yas` ≠ `yas`; `HR_ALT` adlı sütun varken `hr_alt` yeni ad olarak kabul edilir), kırpma yapılmaz (`" yas"` ≠ `"yas"`).
- Adı geçmeyen sütunlar denetlenmez: içerikleri boş ya da sayısal olmayan metin olabilir, çıktıya değişmeden geçer. Adı geçen iki sütunda boş hücre (`""`) ya da yalnız boşluklu hücre geçersizdir.
- Yinelenen değerler (aynı üye kodu iki satırda) denetlenmez; her satır bağımsız hesaplanır. İstek JSON'unda yinelenen anahtar ise çağrı sözleşmesine göre `INVALID_JSON` hatasıdır (çıkış 2, "Girdi geçerli JSON değil.").

Hesap (yaş a, dinlenik nabız H, yüzde p):

- M = 220 − a; yedek nabız R = M − H (> 0 olmalı).
- Hedef nabız = H + R × p / 100; alt sınır p = `lower_percent`, üst sınır p = `upper_percent` ile. Kesin kesirle (Fraction; kayan nokta yok).
- Her hedef kesin değerden tam sayı vuruşa (bpm) `half_up` ile yuvarlanır (tam yarıda yukarı: `124.5` → `125`, `131.5` → `132`) ve ondalıksız tam sayı metni olarak, baştaki sıfır olmadan yazılır (`132`). Kesir basamağı seçeneği (`decimals`) yoktur.
- `upper_percent` 100 ise üst sınır M'ye eşittir. Değerler her zaman H ile M arasındadır; girdi sınırları gereği sonuç 30–210 aralığındadır, 32 tam basamak sınırına ulaşılamaz.
- En yüksek nabız ve yedek nabız çıktıya yazılmaz; yalnız iki hedef sütunu eklenir.

Çıkış: başarı `{"ok":true,"result":{"table":{"columns":[...],"rows":[...]}}}`. Sütunlar: girdi sütunları aynı sırayla, sonra `lower_column`, sonra `upper_column` (istekteki anahtar sırası bunu değiştirmez). Satırlar girdi sırasıyla; girdi hücreleri değişmeden kalır. Satırsız tablo: iki sütun adı eklenir, `rows` boş dizidir (adlar ve yüzdeler yine doğrulanır).

Örnek 1 (elle hesap, yüzde 60–70: U-011 yaş 40, dinlenik 60: M 180, R 120, alt 60 + 72 = 132, üst 60 + 84 = 144; U-012 yaş 25, dinlenik 72: M 195, R 123, alt 72 + 73.8 = 145.8 → `146`, üst 72 + 86.1 = 158.1 → `158`; U-013 yaş 67, dinlenik 58: M 153, R 95, alt 58 + 57 = 115, üst 58 + 66.5 = 124.5, tam yarı → `125`):

```json
{"table":{"columns":["uye","yas","dinlenik"],"rows":[["U-011","40","60"],["U-012","25","72"],["U-013","67","58"]]},"age_column":"yas","resting_hr_column":"dinlenik","lower_percent":60,"upper_percent":70,"lower_column":"hr_alt","upper_column":"hr_ust"}
```
→
```json
{"ok":true,"result":{"table":{"columns":["uye","yas","dinlenik","hr_alt","hr_ust"],"rows":[["U-011","40","60","132","144"],["U-012","25","72","146","158"],["U-013","67","58","115","125"]]}}}
```

Örnek 2 (tam yarı, yüzde 55–65: U-021 yaş 30, dinlenik 60: M 190, R 130, alt 60 + 71.5 = 131.5 → `132`, üst 60 + 84.5 = 144.5 → `145`; U-022 yaş 55, dinlenik 64: M 165, R 101, alt 64 + 55.55 = 119.55 → `120`, üst 64 + 65.65 = 129.65 → `130`):

```json
{"table":{"columns":["kod","age","rhr"],"rows":[["U-021","30","60"],["U-022","55","64"]]},"age_column":"age","resting_hr_column":"rhr","lower_percent":55,"upper_percent":65,"lower_column":"Z_alt","upper_column":"Z_ust"}
```
→
```json
{"ok":true,"result":{"table":{"columns":["kod","age","rhr","Z_alt","Z_ust"],"rows":[["U-021","30","60","132","145"],["U-022","55","64","120","130"]]}}}
```

Örnek 3 (uçlar, yüzde 1–100: U-031 yaş 10, dinlenik 30: M 210, R 180, alt 30 + 1.8 = 31.8 → `32`, üst 30 + 180 = 210 = M; U-032 yaş 100, dinlenik 119: M 120, R 1, alt 119 + 0.01 = 119.01 → `119`, üst 120 = M; U-033 adı geçmeyen `not` sütunu boş, denetlenmez):

```json
{"table":{"columns":["uye","not","yas","dinlenik"],"rows":[["U-031","","10","30"],["U-032","x","100","119"],["U-033","","19","61"]]},"age_column":"yas","resting_hr_column":"dinlenik","lower_percent":1,"upper_percent":100,"lower_column":"alt","upper_column":"ust"}
```
→
```json
{"ok":true,"result":{"table":{"columns":["uye","not","yas","dinlenik","alt","ust"],"rows":[["U-031","","10","30","32","210"],["U-032","x","100","119","119","120"],["U-033","","19","61","62","201"]]}}}
```

(U-033: yaş 19, dinlenik 61: M 201, R 140, alt 61 + 1.4 = 62.4 → `62`, üst 61 + 140 = 201.)

Örnek 4 (satırsız tablo):

```json
{"table":{"columns":["yas","dinlenik"],"rows":[]},"age_column":"yas","resting_hr_column":"dinlenik","lower_percent":70,"upper_percent":80,"lower_column":"z3_alt","upper_column":"z3_ust"}
```
→
```json
{"ok":true,"result":{"table":{"columns":["yas","dinlenik","z3_alt","z3_ust"],"rows":[]}}}
```

Geçersiz örnekler (her biri INVALID_INPUT): yaş `"9"`, `"101"`, `"40.0"` ya da `""`; dinlenik `"29"`, `"121"` ya da `"72 "`; yaş 100 ve dinlenik 120 (dinlenik = M); `lower_percent` 0; `upper_percent` 101; `lower_percent` = `upper_percent`; `lower_percent` > `upper_percent`; `lower_percent` `60.0` ya da `"60"`; `lower_column` tabloda zaten var; `lower_column` = `upper_column`; `age_column` = `resting_hr_column`; `age_column` `"Yas"` iken tablo sütunu `yas`; `upper_column` `" "`; eksik `upper_column`; fazladan `"decimals"`, `"method"` ya da `"mode"` alanı; adı geçmeyen sütunda sayı türünde (dizgi olmayan) hücre.

- Tam sayı metni deseni `^[0-9]{1,32}$`; ondalık metin deseni burada kullanılmaz (yaş ve nabız kesir alamaz).
- Belirlenimlilik: aynı girdi her işletim sisteminde bayt bayt aynı çıktıyı verir; kayan nokta, yerel ayar ve saat kullanılmaz.
- Kurala uymayan tek bir hücre ya da alan bütün girdiyi INVALID_INPUT yapar; kısmi sonuç yazılmaz.
- Hata: şemaya ya da bu koşullara uymayan girdi `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2.
