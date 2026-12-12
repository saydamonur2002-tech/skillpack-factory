# yarn-count-convert 0.1.0 sözleşmesi

Görev: her satırda bir sütundaki iplik numarasını verilen birimden (Ne, Nm, tex, denye) istenen diğer birimlere çevirir ve her hedef birimi bir yeni sütun olarak en sona ekler. Kaynak: birim tanımları — tex: 1000 m ipliğin gram kütlesi; denye: 9000 m ipliğin gram kütlesi; Nm (metrik numara): 1 g ipliğin metre uzunluğu; Ne (İngiliz pamuk numarası): 1 libre (lb) ipliğin içerdiği 840 yardlık çile sayısı. Uzunluk/kütle sabitleri NIST SP 811 (2008) Ek B'deki kesin tanımlardır: 1 yd = 0.9144 m, 1 lb = 0.45359237 kg (ABD hükümeti belgesi, kamu malı). Nm ile decitex karşılığı (14 metrik numara = 714.29 decitex) HTSUS 52. fasıl alt başlıklarında da kullanılır (kamu malı). Kod alınmamıştır; yalnız tanım ve formül.

Girdi: `{"table": ortak tablo, "value_column": ad, "from_unit": birim, "to_units": [birim, ...], "decimals": 0–8 tam sayı}`; beş alanın hepsi zorunlu, başka alan yok.

- Birim kodları tam olarak `Ne`, `Nm`, `tex`, `denier` metinleridir (birebir, harf duyarlı; `NE`, `ne`, `Tex`, `den`, `denye`, `dtex`, `Nec` geçersiz).
- `to_units` en az 1 öğe, tekrar yok, `from_unit`'i içermez; öğeler yalnız bu dört koddur. Sıra çıkış sütun sırasını belirler.
- Hücre değeri ondalık metin ve > 0. Katlı iplik gösterimi (`30/1`, `2/40`, `Ne 30`) desene uymaz ve geçersizdir; kat hesabı, kamgarn (560 yd) ve keten (300 yd) numaraları ve dtex kapsam dışıdır.
- Hesap tex üzerinden, kesin kesirle (Fraction); kayan nokta ve yaklaşık katsayı (`590.5`, `0.5905`, `1.693` gibi) kullanılmaz, ara yuvarlama yoktur. K = 1000 × 453.59237 / (840 × 0.9144) = 453592.37 / 768.096 = 32399455 / 54864 (≈ 590.54124745).
  - Girişten tex: tex → v; denier → v / 9; Nm → 1000 / v; Ne → K / v.
  - Tex'ten hedef: tex → t; denier → 9 × t; Nm → 1000 / t; Ne → K / t.
- Yazım: her hedef değer kesin sonuçtan `decimals` kesir basamağına `half_up` (tam yarıda sıfırdan uzağa: `11.1105`→`11.111`) yuvarlanır ve her zaman tam `decimals` kesir basamağıyla yazılır (`decimals` 0 ise nokta yazılmaz: `1000`). Yuvarlanınca sıfır kalırsa `0` (ya da `0.00` vb.) yazılır; `-0` yazılmaz.
- `decimals` JSON tam sayısıdır, 0 ≤ decimals ≤ 8 (`2.0`, `"2"`, `true`, `9`, `-1` geçersiz) ve satır olmasa da doğrulanır; `from_unit` ve `to_units` de satır olmasa da doğrulanır.
- Çıkış: girdi sütunları kendi sırasıyla ve hücreleri değiştirilmeden, ardından `to_units` sırasıyla her hedef için adı birim kodunun kendisi olan bir sütun (`Nm`, `tex`, `denier`, `Ne`). Satır sayısı ve sırası değişmez. Hedef sütun adlarından biri girdi tablosunda zaten varsa girdi geçersizdir.
- Satırlar bağımsızdır: aynı değer ya da aynı iplik kodu birden çok kez gelirse her biri ayrı çevrilir, birleştirme yapılmaz.
- Sonucun tam kısmı 32 basamağı aşarsa girdi geçersizdir (desen gereği değer ≥ 0.00000001 olduğundan en büyük sonuç ≈ 5.3 × 10^11'dir; kural yine de bağlayıcıdır).
- Satırsız tablo: yalnız hedef sütun adları eklenir, `rows` boş kalır.
- Ondalık metin deseni `^-?[0-9]{1,32}(\.[0-9]{1,8})?$` (nokta ayraç; `-0` sıfırdır, > 0 olmadığından geçersizdir). `value_column` hücresinde boş hücre (`""`), yalnız boşluklu ya da başı/sonu boşluklu hücre, `+30`, `.5`, `30.`, `30,5`, `3e1` geçersizdir.
- Ortak tablo: `{"columns": [ad, ...], "rows": [[metin, ...], ...]}`; en az bir sütun; sütun adları boş olmayan ve birbirinden farklı metinlerdir; her hücre JSON metnidir; her satır başlık genişliğindedir. Ad eşleşmesi birebir dizgi eşitliğidir: kırpma yok, harf duyarlı; yalnız boşluktan oluşan ad (`" "`) geçerli bir addır ve olduğu gibi eşlenir. `value_column` tabloda vardır.
- `value_column` dışındaki sütunların hücreleri denetlenmez (boş ya da sayı olmayan olabilir) ve aynen taşınır.
- Yinelenen JSON anahtarı §5.2 gereği `INVALID_JSON`'dur; yinelenen sütun adı geçersizdir.
- Başarı: `{"ok":true,"result":{"table": çıkış tablosu}}`, çıkış 0.
- `value_column`'da kurala uymayan tek bir hücre bütün girdiyi INVALID_INPUT yapar.
- Hata: şemaya ya da bu koşullara uymayan girdi `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2.

## Elle hesaplanmış örnekler

Örnek 1 (Ne 30'dan üç birime):

Girdi: `{"table":{"columns":["iplik","numara"],"rows":[["A","30"]]},"value_column":"numara","from_unit":"Ne","to_units":["Nm","tex","denier"],"decimals":2}`

Hesap: tex = K / 30 = 19.68470825… → `19.68`; Nm = 1000 / tex = 30 × 1000 / K = 50.80085452… → `50.80`; denye = 9 × tex = 177.16237423… → `177.16`.

Çıktı: `{"ok":true,"result":{"table":{"columns":["iplik","numara","Nm","tex","denier"],"rows":[["A","30","50.80","19.68","177.16"]]}}}`

Örnek 2 (denye 150'den):

Girdi: `{"table":{"columns":["iplik","den"],"rows":[["B","150"]]},"value_column":"den","from_unit":"denier","to_units":["Ne","tex"],"decimals":2}`

Hesap: tex = 150 / 9 = 16.6666… → `16.67`; Ne = K / (150/9) = 35.43247485… → `35.43`.

Çıktı: `{"ok":true,"result":{"table":{"columns":["iplik","den","Ne","tex"],"rows":[["B","150","35.43","16.67"]]}}}`

Örnek 3 (tex'ten, tam yarı):

Girdi: `{"table":{"columns":["iplik","tex_no"],"rows":[["C","1.2345"],["D","20"]]},"value_column":"tex_no","from_unit":"tex","to_units":["denier","Nm"],"decimals":3}`

Hesap: C: denye = 9 × 1.2345 = 11.1105 → `11.111` (tam yarı, sıfırdan uzağa); Nm = 1000 / 1.2345 = 810.04455245… → `810.045`. D: denye = 180 → `180.000`; Nm = 50 → `50.000`.

Çıktı: `{"ok":true,"result":{"table":{"columns":["iplik","tex_no","denier","Nm"],"rows":[["C","1.2345","11.111","810.045"],["D","20","180.000","50.000"]]}}}`

Örnek 4 (geçersiz): Örnek 1'de `"from_unit":"ne"`, ya da `"to_units":["Ne"]`, ya da hücre `"30/1"` ise çıktı `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2.
