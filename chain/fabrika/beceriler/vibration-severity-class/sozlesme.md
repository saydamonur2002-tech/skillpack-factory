# vibration-severity-class 0.1.0 sözleşmesi

Görev: her satırda titreşim hız RMS değerini aynı satırda verilen üç bölge sınırıyla (A/B, B/C, C/D) karşılaştırıp bölge harfini (`A`, `B`, `C`, `D`) tek yeni sütun olarak en sona ekler. Kaynak: ISO 20816-1 (eski ISO 10816-1) değerlendirme bölgesi kavramının kamuya açık, yaygın yayımlanmış tanımı: A yeni devreye alınmış makinelerin tipik düzeyi, B sınırsız uzun süreli çalışma için kabul edilebilir, C uzun süreli sürekli çalışma için yetersiz (sınırlı süre çalışılabilir), D hasar verecek kadar şiddetli. ISO 10816 / ISO 20816 bölge sınır değeri tabloları telifli olduğundan sözleşmeye ve beceriye alınmamıştır; beceri içinde hiçbir sınır değeri yoktur, üç sınır her satırda girdi sütunlarından gelir. Bu tanımın kamu malı bir eşdeğer belgesi bu sözleşme için doğrulanmadı.

**Doğruluk sınırı:** sonuç yalnız verilen sınırlar kadar doğrudur. Beceri sınırların doğru makine sınıfına, ölçüm noktasına, standardın doğru bölümüne ya da birime ait olduğunu denetleyemez; çıktı ISO uygunluk kanıtı değildir. Bölge harfleri dışındaki açıklamalar (A–D anlamları) bilgi içindir, çıktıya yazılmaz.

Girdi: `{"table": ortak tablo, "velocity_column": ad, "ab_column": ad, "bc_column": ad, "cd_column": ad, "output_column": ad}`; beş alan da zorunludur; başka alan yok. Ortak tablo `{"columns": [ad, ...], "rows": [[metin, ...], ...]}` biçimindedir. Başarı yanıtı `{"ok":true,"result":{"table": ortak tablo}}`.

- Bir satır = bir ölçüm. Satırlar birbirinden bağımsızdır; anahtar sütunu yoktur, yinelenen satırlar (aynı makine, aynı değer) olduğu gibi ayrı ayrı işlenir.
- Sınırların yeri (tasarım kararı): sınırlar istekte sabit değil, satır başına sütunlarda verilir; böylece aynı tabloda farklı makine sınıfları (farklı sınırlar) bulunabilir. Bütün satırlar aynı sınıftansa aynı değerler her satıra yazılır. Sınır sütunlarını doldurmak (ör. makine sınıfı tablosuyla `table-join`) bu becerinin işi değildir.
- `velocity_column` hücresi v: hız RMS, ondalık metin, v ≥ 0 (`0` ve `-0` geçerli ve sıfırdır; `-0.1` geçersiz).
- `ab_column`, `bc_column`, `cd_column` hücreleri b1, b2, b3: ondalık metin; her satırda kesin artan: 0 < b1 < b2 < b3. Karşılaştırma sayısal değerle yapılır, eşitlik ihlaldir (`2` ile `2.0` eşittir → geçersiz). b1 = 0 ya da negatif sınır geçersizdir.
- Birim: dört değer aynı birimde verilir (olağan birim mm/s); beceri birim dönüşümü yapmaz ve birimi denetleyemez.
- Bölge kuralı (sınır değer, altındaki bölgeye aittir; bu sözleşmenin kararıdır, standart metniyle karşılaştırılmadı):
  - `A`: v ≤ b1
  - `B`: b1 < v ≤ b2
  - `C`: b2 < v ≤ b3
  - `D`: v > b3
  Aralıklar boşluksuz ve örtüşmesizdir; her geçerli satır tam bir bölgeye düşer. Bu kural `table-bucketize`'dan farklıdır (orada alt sınır dahildir); iki beceri birbirinin yerine kullanılamaz.
- Karşılaştırma kesindir (Decimal ya da Fraction, sayısal değerle; `1.50` = `1.5`). Hesap, yuvarlama ve kayan nokta yoktur; çıktı hücresi tam olarak tek büyük harf `A`, `B`, `C` ya da `D` metnidir.
- Sütun sırası: girdi sütunları aynen, sonra `output_column`. Satır sırası girdiyle aynıdır. Girdi hücreleri (v ve sınırlar dahil) değiştirilmeden kopyalanır (`3.0` `3.0` olarak kalır).
- Adı geçen beş sütun adı (`velocity_column`, `ab_column`, `bc_column`, `cd_column`, `output_column`) birbirinden farklıdır. Dört girdi sütunu tabloda vardır; `output_column` tabloda yoktur. Bu koşullar satır olmasa da denetlenir.
- Satırsız tablo: yalnız `output_column` adı eklenir, satırsız sonuç.
- Sütun adları birebir dizgi eşitliğiyle eşleşir: harf duyarlıdır (`V` ile `v` farklı sütundur), kırpma yoktur. Boş ad (`""`) geçersizdir; yalnız boşluktan oluşan ad (`" "`) geçerli ve kendisinden başka hiçbir adla eşleşmeyen bir addır (`output_column` için de).
- Ondalık metin deseni `^-?[0-9]{1,32}(\.[0-9]{1,8})?$` (nokta ayraç; baştaki sıfırlar geçerlidir, `007` = 7; `-0` sıfırdır). Adı geçen dört girdi sütununda boş hücre (`""`), yalnız boşluklu ya da başı/sonu boşluklu hücre (`" 2.8"`), `+2`, `.5`, `2.`, `2,8`, `1e1`, `2.8mm/s` desene uymaz ve geçersizdir; varsayılan değer yoktur.
- Adı geçmeyen sütunların hücreleri (ör. makine adı, tarih) denetlenmez (boş ya da sayı olmayan olabilir; yalnız ortak tablo gereği JSON metnidir) ve aynen kopyalanır.
- Her satır başlık genişliğindedir; başlık adları boş değil ve benzersizdir; her hücre JSON metnidir (sayı, `null`, `true` geçersiz).
- Kurala uymayan tek bir hücre ya da tek bir satırdaki sınır sırası ihlali bütün girdiyi INVALID_INPUT yapar (kısmi sonuç yoktur).
- Hata: şemaya ya da bu koşullara uymayan girdi `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2.

## Elle hesaplanmış örnekler

Aşağıdaki sınır değerleri yalnız örnek içindir (yuvarlak, uydurma sayılar); hiçbir ISO tablosundan alınmamıştır.

Örnek 1 (tek sınır takımı; sınıra eşit değerler alttaki bölgeye düşer):

Girdi: `{"table":{"columns":["nokta","v","ab","bc","cd"],"rows":[["P1","0","1.5","3","6"],["P2","1.5","1.5","3","6"],["P3","1.50000001","1.5","3","6"],["P4","3.0","1.5","3","6"],["P5","4.2","1.5","3","6"],["P6","6","1.5","3","6"],["P7","6.01","1.5","3","6"]]},"velocity_column":"v","ab_column":"ab","bc_column":"bc","cd_column":"cd","output_column":"bolge"}`

- P1: 0 ≤ 1.5 → `A`. P2: 1.5 ≤ 1.5 → `A`. P3: 1.5 < 1.50000001 ≤ 3 → `B`. P4: 3.0 = 3 → 1.5 < 3 ≤ 3 → `B`. P5: 3 < 4.2 ≤ 6 → `C`. P6: 6 ≤ 6 → `C`. P7: 6.01 > 6 → `D`.

Çıktı: `{"ok":true,"result":{"table":{"columns":["nokta","v","ab","bc","cd","bolge"],"rows":[["P1","0","1.5","3","6","A"],["P2","1.5","1.5","3","6","A"],["P3","1.50000001","1.5","3","6","B"],["P4","3.0","1.5","3","6","B"],["P5","4.2","1.5","3","6","C"],["P6","6","1.5","3","6","C"],["P7","6.01","1.5","3","6","D"]]}}}`

Örnek 2 (satır başına farklı sınırlar; adı geçmeyen sütunda boş hücre; `-0`):

Girdi: `{"table":{"columns":["makine","not","hiz","s1","s2","s3"],"rows":[["K1","","2.5","2","5","10"],["K2","x","2.5","3","6","12"],["K1","","10.5","2","5","10"],["K2","","-0","3","6","12"]]},"velocity_column":"hiz","ab_column":"s1","bc_column":"s2","cd_column":"s3","output_column":"sinif"}`

- 1. satır: 2 < 2.5 ≤ 5 → `B`. 2. satır: aynı hız, farklı sınırlar: 2.5 ≤ 3 → `A`. 3. satır: 10.5 > 10 → `D`. 4. satır: −0 = 0 ≤ 3 → `A` (hücre `-0` olarak kopyalanır). `not` sütunundaki `""` denetlenmez.

Çıktı: `{"ok":true,"result":{"table":{"columns":["makine","not","hiz","s1","s2","s3","sinif"],"rows":[["K1","","2.5","2","5","10","B"],["K2","x","2.5","3","6","12","A"],["K1","","10.5","2","5","10","D"],["K2","","-0","3","6","12","A"]]}}}`

Örnek 3 (satırsız tablo): `{"table":{"columns":["v","a","b","c"],"rows":[]},"velocity_column":"v","ab_column":"a","bc_column":"b","cd_column":"c","output_column":"z"}` → `{"ok":true,"result":{"table":{"columns":["v","a","b","c","z"],"rows":[]}}}`.

Örnek 4 (geçersiz, her biri tek başına INVALID_INPUT, çıkış 2): v `"-0.1"`; v `""`; v `" 2.5"`; sınırlar `"0","3","6"` (b1 = 0); `"3","3","6"` (b1 = b2); `"2","5","4"` (b3 < b2); `"2","5.0","5"` (b2 = b3); `output_column` tabloda zaten var; `ab_column` ile `bc_column` aynı ad; `output_column` ile `velocity_column` aynı ad; `cd_column` eksik; fazla alan (ör. `"machine_class"`); `velocity_column` tabloda yok (satırsız tabloda da).
