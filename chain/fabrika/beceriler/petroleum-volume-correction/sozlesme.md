# petroleum-volume-correction 0.1.0 sözleşmesi

**Uyarı (kapsam):** Bu beceri resmî ölçü, gümrük, vergi ya da ticari teslim hesabının yerine geçmez. ASTM D1250 / API MPMS Bölüm 11.1 hacim düzeltme tabloları KULLANILMAZ; bu standart telifli olduğu için tabloları, katsayı sabitleri, örnekleri ve metni bu sözleşmeye, koda, teste ya da pakete kopyalanmaz. Beceri yalnız genel doğrusal ısıl genleşme modelini uygular; aynı ürün ve sıcaklık için sonuçlar resmî tabloyla bulunan değerden farklı olur.

Görev: her satırda gözlenen hacmi, gözlenen sıcaklık ve satırın hacimsel genleşme katsayısıyla referans sıcaklıktaki hacme çevirir ve sonucu tek yeni sütun olarak en sona ekler. Kaynak: hacimsel ısıl genleşmenin genel fizik tanımı (sabit katsayıyla doğrusal yaklaşım, V_T = V_ref · (1 + α · (T − T_ref)); kamuya açık ders kitabı tanımı, ör. OpenStax University Physics Volume 2, "Thermal Expansion" bölümü). Formül bu tanımdan kendi sözlerimizle türetilmiştir; hiçbir kaynaktan kod ya da tablo alınmaz.

Girdi: `{"table": ortak tablo, "volume_column": ad, "temperature_column": ad, "coefficient_column": ad, "reference_temperature": ondalık metin, "output_column": ad, "decimals": 0–8 tam sayı}`; yedi alanın hepsi zorunludur, başka alan yok.

- Ortak tablo: `{"columns": [ad, ...], "rows": [[hücre, ...], ...]}`, başka alan yok. `columns` en az bir öğe; her ad boş olmayan JSON dizgisi ve adlar birbirinden farklı. `rows` boş olabilir; her satır başlık genişliğinde bir dizi, her hücre JSON dizgisi.
- Ad eşleşmesi birebir dizgi eşitliğidir: harf duyarlı (`Hacim` ≠ `hacim`), kırpma ya da Unicode normalleştirme yok. Yalnız boşluktan oluşan ad (ör. `" "`) geçerli bir addır ve yalnız aynı dizgiyle eşleşir; boş ad `""` her yerde geçersizdir.
- `volume_column`, `temperature_column`, `coefficient_column` tabloda bulunur ve üçü birbirinden farklıdır. `output_column` boş olmayan dizgidir ve tabloda yoktur.
- Hücre değerleri (yalnız adı geçen üç sütunda): ondalık metin. Boş hücre, boşluklu hücre (`" 12"`), `+5`, `1e3`, virgül ayraç geçersizdir.
  - Gözlenen hacim V (litre): ≥ 0.
  - Gözlenen sıcaklık T (°C): −50 ≤ T ≤ 100 (sınırlar dahil).
  - Katsayı α (1/°C): 0 ≤ α ≤ 0.01 (sınırlar dahil). Katsayıyı kullanıcı ürününe göre her satırda verir; beceri varsayılan katsayı koymaz, ürün adından katsayı türetmez.
- `reference_temperature` T_ref: JSON dizgisi olarak ondalık metin (JSON sayısı `15` geçersiz, `"15"` geçerli), −50 ≤ T_ref ≤ 100; satır olmasa da doğrulanır.
- `decimals`: JSON tam sayısı 0–8 (`2.0`, `"2"`, `true` geçersiz); satır olmasa da doğrulanır.
- Adı geçmeyen sütunlar denetlenmez: içerikleri boş, boşluklu ya da sayı dışı olabilir ve birebir kopyalanır.
- Ondalık metin deseni `^-?[0-9]{1,32}(\.[0-9]{1,8})?$` (nokta ayraç; baştaki sıfırlar kabul, `-0` sıfırdır).

Hesap (her satır):

- payda = 1 + α · (T − T_ref); V_ref = V / payda. Bütün adımlar kesin kesirle (Fraction) yapılır; ara yuvarlama yoktur.
- payda ≤ 0 ise (ör. α = 0.01, T = −50, T_ref = 50 → payda 0) bütün girdi geçersizdir.
- Sonuç yalnız son adımda `decimals` kesir basamağına `half_up` ile yuvarlanır (tam yarıda sıfırdan uzağa: `100.5` → `101`, `2986.25` → `2986.3`) ve her zaman tam `decimals` kesir basamağıyla yazılır (`decimals` 0 ise nokta yazılmaz; `2000` ve `decimals` 2 → `2000.00`). Sonuç negatif olamaz; sıfır `0`, `0.00` biçiminde yazılır, `-0` yazılmaz.
- Yuvarlanmış sonucun tam kısmı 32 basamağı aşarsa (payda çok küçük ya da hacim çok büyük) bütün girdi geçersizdir.

Çıkış: başarı satırı `{"ok":true,"result":{"table":{"columns":[...],"rows":[...]}}}`. Sütunlar: girdi sütunları aynı sırayla, sonra `output_column`. Satırlar girdi sırasıyla; girdi hücreleri hiç değiştirilmeden kopyalanır (`010` olduğu gibi kalır), her satırın sonuna V_ref metni eklenir. Satırsız tablo: yalnız sütun adı eklenir, `rows` `[]`.

Kapsam dışı (beceri yapmaz): yoğunluk düzeltmesi ve yoğunluktan katsayı türetme, basınç düzeltmesi (CPL), API gravite, kütle ya da ağırlık hesabı, resmî tablo yuvarlama ve kesme kuralları, °F ya da varil gibi birim dönüşümü, ürün sınıfı seçimi. Yoğunluk sütunu tabloda bulunabilir; adı geçmeyen sütun olarak kopyalanır.

Örnek 1 (elle hesap, `decimals` 2):

Girdi:
```json
{"table":{"columns":["tank","hacim","sicaklik","alfa"],"rows":[["T1","10000","25","0.00095"],["T2","5000","5","0.0012"],["T3","0","40","0.0007"],["T4","2000","15","0.00095"],["T5","31234.5","-12.5","0.00085"]]},"volume_column":"hacim","temperature_column":"sicaklik","coefficient_column":"alfa","reference_temperature":"15","output_column":"hacim_15","decimals":2}
```
Hesap: T1 payda = 1 + 0.00095 · 10 = 1.0095, 10000 / 1.0095 = 9905.8940… → `9905.89`. T2 payda = 1 + 0.0012 · (−10) = 0.988, 5000 / 0.988 = 5060.7287… → `5060.73`. T3 0 / payda = 0 → `0.00`. T4 T = T_ref, payda 1 → `2000.00`. T5 payda = 1 + 0.00085 · (−27.5) = 0.976625, 31234.5 / 0.976625 = 31982.0811… → `31982.08`.

Çıktı:
```json
{"ok":true,"result":{"table":{"columns":["tank","hacim","sicaklik","alfa","hacim_15"],"rows":[["T1","10000","25","0.00095","9905.89"],["T2","5000","5","0.0012","5060.73"],["T3","0","40","0.0007","0.00"],["T4","2000","15","0.00095","2000.00"],["T5","31234.5","-12.5","0.00085","31982.08"]]}}}
```

Örnek 2 (elle hesap, `decimals` 0, yarım değerler ve denetlenmeyen sütun):

Girdi:
```json
{"table":{"columns":["V","T","a","not"],"rows":[["101.505","25","0.001",""],["1000.5","30","0","x"],["2500","-50","0.0004"," "]]},"volume_column":"V","temperature_column":"T","coefficient_column":"a","reference_temperature":"15","output_column":"V15","decimals":0}
```
Hesap: 1. satır payda = 1 + 0.001 · 10 = 1.01, 101.505 / 1.01 = 100.5 (tam yarı) → `101`. 2. satır α = 0, payda 1, 1000.5 → `1001`. 3. satır payda = 1 + 0.0004 · (−65) = 0.974, 2500 / 0.974 = 2566.7351… → `2567`. `not` sütunundaki boş ve boşluklu hücreler denetlenmez, aynen kalır.

Çıktı:
```json
{"ok":true,"result":{"table":{"columns":["V","T","a","not","V15"],"rows":[["101.505","25","0.001","","101"],["1000.5","30","0","x","1001"],["2500","-50","0.0004"," ","2567"]]}}}
```

Örnek 3 (satırsız tablo): `{"table":{"columns":["V","T","a"],"rows":[]},"volume_column":"V","temperature_column":"T","coefficient_column":"a","reference_temperature":"15","output_column":"V15","decimals":2}` → `{"ok":true,"result":{"table":{"columns":["V","T","a","V15"],"rows":[]}}}`.

Geçersiz örnekler (hepsi INVALID_INPUT): `reference_temperature` `"-50.01"` ya da `15` (sayı); T `"100.01"`; α `"0.01000001"` ya da `"-0.0001"`; V `"-1"`; adı geçen sütunda boş hücre `""`; `volume_column` ile `temperature_column` aynı; `output_column` tabloda var ya da `""`; `decimals` 9 ya da `2.0`; payda 0 (α `"0.01"`, T `"-50"`, T_ref `"50"`); V 32 dokuzlu `99999999999999999999999999999999`, T `"5"`, α `"0.001"`, T_ref `"15"` (payda 0.99, sonuç 33 tam basamak); bilinmeyen alan; eksik alan.

Ortak kurallar:

- Belirlenimli: kayan nokta kullanılmaz; aynı girdi her işletim sisteminde bayt bayt aynı çıktıyı verir.
- Kurala uymayan tek bir hücre ya da alan bütün girdiyi INVALID_INPUT yapar; kısmi sonuç yazılmaz.
- Yinelenen JSON anahtarı ve bozuk JSON standart §5.2 gereği `INVALID_JSON` olur (bu becerinin kuralı değildir); yinelenen sütun adı INVALID_INPUT'tur.
- Hata: şemaya ya da bu koşullara uymayan girdi `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2.
