# titration-calc 0.1.0 sözleşmesi

Görev: her satırda dönüm noktasına kadar harcanan titrant hacmi, titrant derişimi, numune hacmi ve tepkimedeki stokiyometrik katsayılardan numunedeki analitin molar derişimini hesaplar ve tek yeni sütun olarak en sona ekler. Kaynak: madde miktarı ve derişim tanımları (n = c × V, c = n / V; SI, NIST SP 811 (2008), ABD hükümeti belgesi, kamu malı) ve tepkime stokiyometrisi: a A + b T → ürünler tepkimesinde n_A / n_T = a / b. Kamu malı uygulama örneği: ABD EPA Method 310.1 "Alkalinity (Titrimetric, pH 4.5)" (1978) hesabı aynı bağıntının (titrant hacmi × derişim / numune hacmi) bir halidir. Kod alınmamıştır; yalnız tanım ve formül.

Girdi: `{"table": ortak tablo, "titrant_volume_column": ad, "titrant_concentration": {"column": ad} | {"constant": ondalık metin}, "sample_volume": {"column": ad} | {"constant": ondalık metin}, "analyte_coefficient": {"column": ad} | {"constant": ondalık metin}, "titrant_coefficient": {"column": ad} | {"constant": ondalık metin}, "output_column": ad, "decimals": 0–8 tam sayı}`; yedi alanın hepsi zorunlu, başka alan yok; dört nesnenin her birinde tam olarak bir alan (`column` ya da `constant`). Sütun olarak verilen bütün adlar (`titrant_volume_column` ve `column` biçimindekiler) birbirinden farklıdır; aynı sütun iki rolde kullanılamaz.

Kapsam: yalnız doğrudan titrasyonda bilinmeyen molar derişim. Kör (blank) düzeltmesi (ör. table-column-subtract ile önceden yapılır), geri titrasyon, normalite/eşdeğer hesabı, saflık, kütle derişimine (g/L, mg/L) ya da yüzdeye çevirme, dönüm noktası bulma ve birden çok dönüm noktası kapsam dışıdır.

## Değerler ve birimler

- Bir satır = bir titrasyon. Değişkenler: V_T titrant hacmi, c_T titrant derişimi, V_S numune (analit) hacmi, a analit katsayısı, b titrant katsayısı (a A + b T tepkimesindeki katsayılar; ör. H2SO4 + 2NaOH için a = 1, b = 2; 5Fe²⁺ + MnO4⁻ için a = 5, b = 1).
- Birimler: V_T ve V_S aynı hacim birimindedir (ikisi de mL ya da ikisi de L); beceri birim dönüşümü yapmaz ve birimi denetleyemez. Sonuç c_T'nin birimindedir (c_T mol/L ise sonuç mol/L).
- Değer kuralları (her satırda): V_T ≥ 0 (`0` ve `-0` geçerli, sonuç 0); c_T > 0; V_S > 0; a ve b tam sayı değerli (`2.0` = 2 geçerli, `2.5` geçersiz) ve ≥ 1. a ve b için desen dışında üst sınır yoktur.
- `constant` olarak verilen değerler satır olmasa da desene ve değer kurallarına uymalıdır; sabit JSON metni olmalıdır (`{"constant": 1}`, `{"constant": null}` geçersiz).

## Hesap ve yazım

- c_A = c_T × V_T × a / (b × V_S); kesin kesirle (Fraction) hesaplanır, kayan nokta ve ara yuvarlama yoktur.
- Yazım: c_A, `decimals` kesir basamağına `half_up` (tam yarıda sıfırdan uzağa: `0.05325`→`0.0533`) yuvarlanır ve her zaman tam `decimals` kesir basamağıyla yazılır (`decimals` 0 ise nokta yazılmaz). Yuvarlanınca sıfır kalırsa `0` / `0.0000` vb. yazılır; `-0` yazılmaz (V_T = `-0` ise sonuç `0.0000`).
- Yuvarlanmış sonucun tam kısmı 32 basamağı aşarsa (yuvarlamayla 10^32'ye ulaşma dahil) girdi geçersizdir.
- `decimals` JSON tam sayısıdır, 0 ≤ decimals ≤ 8 (`2.0`, `"2"`, `true`, `9`, `-1` geçersiz) ve satır olmasa da doğrulanır.

## Çıkış ve ortak tablo kuralları

- Çıkış: girdi sütunları kendi sırasıyla ve hücreleri değiştirilmeden, ardından `output_column`. Satır sayısı ve sırası değişmez. `output_column` girdi tablosunda zaten varsa girdi geçersizdir.
- Satırlar bağımsızdır: aynı numune birden çok satırda (tekrarlı titrasyon) gelirse her biri ayrı hesaplanır; ortalama alınmaz, birleştirme yapılmaz (ortalama ayrı adımdır).
- Satırsız tablo: yalnız `output_column` adı eklenir, `rows` boş kalır.
- Ondalık metin deseni `^-?[0-9]{1,32}(\.[0-9]{1,8})?$` (nokta ayraç; `-0` sıfırdır ve çıkışta `-0` yazılmaz). Adı geçen sayısal sütunlarda ve sabitlerde boş hücre (`""`), yalnız boşluklu ya da başı/sonu boşluklu hücre, `+2`, `.5`, `2.`, `2,5`, `1e2`, `25 mL` desene uymaz ve geçersizdir.
- Ortak tablo: `{"columns": [ad, ...], "rows": [[metin, ...], ...]}`; en az bir sütun; sütun adları boş olmayan ve birbirinden farklı metinlerdir; her hücre JSON metnidir (sayı, `null` geçersiz); her satır başlık genişliğindedir. Ad eşleşmesi birebir dizgi eşitliğidir: kırpma yok, harf duyarlı; yalnız boşluktan oluşan ad (`" "`) geçerli bir addır ve olduğu gibi eşlenir (`output_column` dahil). Adı geçen sütunlar tabloda vardır.
- Adı geçmeyen sütunların hücreleri (ör. numune adı) denetlenmez (boş olabilir) ve aynen taşınır.
- Yinelenen JSON anahtarı §5.2 gereği `INVALID_JSON`'dur; yinelenen sütun adı geçersizdir.
- Başarı: `{"ok":true,"result":{"table": çıkış tablosu}}`, çıkış 0.
- Adı geçen sütunlarda kurala uymayan tek bir hücre bütün girdiyi INVALID_INPUT yapar.
- Hata: şemaya ya da bu koşullara uymayan girdi `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2.
- Belirlenimli: kayan nokta yok; aynı girdi her ortamda bayt bayt aynı çıktıyı verir.

## Elle hesaplanmış örnekler

Örnek 1 (hepsi sütundan, `decimals` 4; mL):

Girdi: `{"table":{"columns":["numune","vt_ml","ct","vs_ml","a","b"],"rows":[["HCl-1","23.45","0.1000","25.00","1","1"],["Na2CO3-1","21.30","0.1250","25.00","1","2"],["Fe-1","15.00","0.02000","10.00","5","1"],["HCl-2","10","0.1","30","1","1"],["kor","0","0.1000","25.00","1.0","1"]]},"titrant_volume_column":"vt_ml","titrant_concentration":{"column":"ct"},"sample_volume":{"column":"vs_ml"},"analyte_coefficient":{"column":"a"},"titrant_coefficient":{"column":"b"},"output_column":"c_analit","decimals":4}`

Hesap:
- HCl-1: 0.1000 × 23.45 × 1 / (1 × 25.00) = 2.345 / 25 = 0.0938 → `0.0938`.
- Na2CO3-1 (Na2CO3 + 2HCl): 0.1250 × 21.30 × 1 / (2 × 25.00) = 2.6625 / 50 = 0.05325 → `0.0533` (tam yarı, sıfırdan uzağa).
- Fe-1 (5Fe²⁺ + MnO4⁻): 0.02000 × 15.00 × 5 / (1 × 10.00) = 1.5 / 10 = 0.15 → `0.1500`.
- HCl-2: 0.1 × 10 / 30 = 1/30 = 0.03333… → `0.0333`.
- kor: V_T = 0 → 0 → `0.0000`; a = `1.0` tam sayı değerlidir.

Çıktı: `{"ok":true,"result":{"table":{"columns":["numune","vt_ml","ct","vs_ml","a","b","c_analit"],"rows":[["HCl-1","23.45","0.1000","25.00","1","1","0.0938"],["Na2CO3-1","21.30","0.1250","25.00","1","2","0.0533"],["Fe-1","15.00","0.02000","10.00","5","1","0.1500"],["HCl-2","10","0.1","30","1","1","0.0333"],["kor","0","0.1000","25.00","1.0","1","0.0000"]]}}}`

Örnek 2 (sabitlerle, H2SO4 + 2NaOH, `decimals` 5):

Girdi: `{"table":{"columns":["numune","vt"],"rows":[["A","18.75"],["B","18.80"]]},"titrant_volume_column":"vt","titrant_concentration":{"constant":"0.1"},"sample_volume":{"constant":"20"},"analyte_coefficient":{"constant":"1"},"titrant_coefficient":{"constant":"2"},"output_column":"c_H2SO4","decimals":5}`

Hesap: A: 0.1 × 18.75 / (2 × 20) = 1.875 / 40 = 0.046875 → `0.04688` (tam yarı). B: 0.1 × 18.80 / 40 = 1.88 / 40 = 0.047 → `0.04700`.

Çıktı: `{"ok":true,"result":{"table":{"columns":["numune","vt","c_H2SO4"],"rows":[["A","18.75","0.04688"],["B","18.80","0.04700"]]}}}`

Örnek 3 (geçersiz): Örnek 2'de `"sample_volume":{"constant":"0"}`, ya da `"titrant_coefficient":{"constant":"0.5"}`, ya da `"analyte_coefficient":{"column":"vt"}` (aynı sütun iki rolde), ya da bir `vt` hücresi `"-1"` ya da `"18,75"`, ya da `"output_column":"vt"` ise çıktı `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2.
