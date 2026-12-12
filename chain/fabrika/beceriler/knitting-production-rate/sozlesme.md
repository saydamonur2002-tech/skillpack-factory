# knitting-production-rate 0.1.0 sözleşmesi

Görev: her satırda yuvarlak örme makinesinin devir, sistem (besleyici) sayısı, iğne sayısı, ilmek boyu, iplik numarası ve verimden saatlik kumaş üretimini (kg/saat) hesaplar ve tek yeni sütun olarak en sona ekler. Kaynak: örme üretim tanımı (saatte tüketilen iplik uzunluğu × doğrusal yoğunluk); iplik numarası birimleri kamuya açık tanımlarla: tex = g/1000 m (ISO 1144 tanımı), Nm = m/g, denye = g/9000 m, Ne = 1 librede 840 yardalık çile sayısı; yarda = 0.9144 m ve libre = 0.45359237 kg (1959 uluslararası tanımı, NIST SP 811).

Girdi: `{"table": ortak tablo, "rpm_column": ad, "feeders_column": ad, "needles_column": ad, "stitch_length_column": ad, "count_column": ad, "efficiency_column": ad, "count_unit": "tex" | "Nm" | "Ne" | "den", "output_column": ad, "decimals": 0–8 tam sayı}`; başka alan yok; altı girdi sütun adı birbirinden farklıdır.

Kapsam: yalnız bu hesap. İğne sayısı girdidir (çap × incelikten türetilmez); birim dönüşümü yalnız iplik numarası için `count_unit` ile yapılır; vardiya/gün üretimi, fire ve kumaş eni kapsam dışıdır (gerekirse table-column-multiply ile).

## Girdi değerleri ve birimler

- `rpm`: makine devri, devir/dakika; ondalık metin, > 0 (kesirli olabilir).
- `feeders`: sistem (besleyici) sayısı; ondalık metin, tam sayı değerli (`90.0` = 90, `90.5` geçersiz), > 0.
- `needles`: toplam iğne sayısı (tek yatak; çift yatakta kullanıcı toplam örgüye giren iğne sayısını verir); tam sayı değerli, > 0.
- `stitch_length`: ilmek boyu, milimetre; ondalık metin, > 0.
- `count`: iplik numarası, `count_unit` biriminde; ondalık metin, > 0.
- `efficiency`: verim, yüzde; ondalık metin, 0 < verim ≤ 100 (`100` dahil, `0` ve `100.01` geçersiz).
- `count_unit`: tam olarak `tex`, `Nm`, `Ne`, `den` metinlerinden biri (harf duyarlı: `NE`, `ne`, `Tex` geçersiz); bütün satırlara uygulanır ve satır olmasa da doğrulanır.
- `decimals`: JSON tam sayısı 0–8 (`2.0`, `"2"`, `true` geçersiz); satır olmasa da doğrulanır.

## Hesap

- Numaradan tex (T, g/1000 m), kesin kesirle:
  - `tex`: T = count
  - `Nm`: T = 1000 / count
  - `den`: T = count / 9
  - `Ne`: T = 453592370 / (768096 × count)  (= 1000 × 453.59237 / (840 × 0.9144 × count) ≈ 590.5412 / Ne)
- Saatlik iplik uzunluğu (mm) = rpm × 60 × feeders × needles × stitch_length.
- Üretim (kg/saat) = rpm × 60 × feeders × needles × stitch_length × (efficiency / 100) × T / 10^9 (mm × g/1000 m → g için /10^6, g → kg için /10^3).
- Bütün ara adımlar kesin kesirdir (Fraction); kayan nokta yoktur. Sonuç kesin kesirden bir kez `decimals` kesir basamağına `half_up` ile yuvarlanır (tam yarıda sıfırdan uzağa; tam yarı yalnız kesin değer tam yarıysa olur, `7.775` → `7.78`) ve her zaman tam `decimals` kesir basamağıyla yazılır (`decimals` 0 ise nokta yazılmaz). Yuvarlanınca sıfır kalırsa `0`, `0.00` vb. yazılır; `-0` yazılmaz.
- Yuvarlanmış sonuç 32 tam basamağı aşarsa girdi geçersizdir.

## Çıkış

- Girdi sütunları ve satır sırası aynen korunur; adı geçmeyen sütunlar denetlenmez ve hücreleri aynen taşınır. Sona `output_column` adlı tek sütun eklenir.
- Satırsız tablo: yalnız `output_column` adı eklenir.
- `output_column` girdi tablosunda zaten varsa girdi geçersizdir.

## Örnekler (elle hesap)

Örnek 1 (`count_unit` `tex`, `decimals` 2):

```json
{"table": {"columns": ["mc", "rpm", "fd", "nd", "sl", "cnt", "eff"],
           "rows": [["M1", "25", "60", "1800", "3", "20", "80"]]},
 "rpm_column": "rpm", "feeders_column": "fd", "needles_column": "nd", "stitch_length_column": "sl",
 "count_column": "cnt", "efficiency_column": "eff", "count_unit": "tex", "output_column": "kg_h", "decimals": 2}
```

25 × 60 × 60 × 1800 × 3 = 486 000 000 mm/saat; × 0.80 = 388 800 000; × 20 / 10^9 = 7.776 → `7.78`.
Çıkış satırı: `["M1", "25", "60", "1800", "3", "20", "80", "7.78"]`, sütunlar sona `kg_h` eklenmiş.

Örnek 2 (`count_unit` `Ne`, `decimals` 3): rpm `30`, feeders `90`, needles `2640`, stitch_length `2.8`, count `30`, efficiency `85`.
T = 453592370 / (768096 × 30) = 453592370 / 23042880. Uzunluk × verim = 30 × 60 × 90 × 2640 × 2.8 × 0.85 = 1 017 878 400. Üretim = 1017878400 × 453592370 / (23042880 × 10^9) = 25446531957 / 1270000000 = 20.036639336… → `20.037`.

Örnek 3 (`count_unit` `Nm`, `decimals` 3): aynı makine, count `34`: T = 1000/34; üretim = 1017878400 × 1000 / (34 × 10^9) = 29.9376 → `29.938`.

Örnek 4 (`count_unit` `den`, `decimals` 2): rpm `24`, feeders `48`, needles `1584`, stitch_length `4.5`, count `150`, efficiency `90`: T = 150/9; üretim = 24 × 60 × 48 × 1584 × 4.5 × 0.9 × (150/9) / 10^9 = 7.3903104 → `7.39`.

## Geçersizlik ve ortak kurallar

- Ondalık metin deseni `^-?[0-9]{1,32}(\.[0-9]{1,8})?$` (nokta ayraç; `-0` sıfırdır ve > 0 koşulunu sağlamaz). Boş hücre (`""`), boşluk içeren, virgüllü (`2,8`) ya da üslü (`1e3`) hücre desene uymaz, geçersizdir.
- Her satır başlık genişliğindedir; sütun adları boş değil ve benzersizdir; adı geçen sütunlar tabloda vardır.
- Kurala uymayan tek bir hücre (adı geçen sütunlarda) bütün girdiyi INVALID_INPUT yapar.
- Hata: şemaya ya da bu koşullara uymayan girdi `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2.
- Belirlenimli: kesin aritmetik; aynı girdi her ortamda bayt bayt aynı çıktıyı verir.
