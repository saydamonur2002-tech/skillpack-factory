# semver-sort 0.1.0 sözleşmesi

Görev: tablonun bir sütunundaki sürüm dizgilerini Semantic Versioning 2.0.0 öncelik kurallarına göre ayrıştırır ve satırları bu önceliğe göre sıralar. Kaynak: Semantic Versioning 2.0.0 belirtimi (semver.org, metni CC BY 3.0; kurallar burada kendi sözlerimizle yazılmıştır, metin ve kod kopyalanmaz).

Girdi: `{"table": ortak tablo, "column": ad, "direction": "asc" | "desc", "major_column": ad, "minor_column": ad, "patch_column": ad, "prerelease_column": ad, "build_column": ad, "rank_column": ad}`; `table`, `column`, `direction` zorunlu, altı `*_column` alanı isteğe bağlıdır; başka alan yok.

Not: Hiçbir çıktı hukuki lisans görüşü, sözleşme taahhüdü ya da performans değerlendirmesi değildir.

Sürüm sözdizimi (her hücre bütünüyle uymalıdır):

- Çekirdek `ANA.ALT.YAMA`: tam üç sayısal kısım, nokta ile ayrılır. Sayısal kısım `0` ya da `[1-9][0-9]*` biçimindedir (baştaki sıfır yasak: `01.2.3`, `1.02.3` geçersiz) ve en çok 32 basamaktır; daha uzun sayısal kısım geçersizdir (sınırsız tamsayı değil; fabrikanın 32 tam basamak kuralı).
- İsteğe bağlı ön sürüm: çekirdekten hemen sonra `-` ve noktayla ayrılmış bir ya da daha çok tanımlayıcı. Tanımlayıcı boş olamaz ve yalnız ASCII `[0-9A-Za-z-]` karakterlerinden oluşur. Yalnız rakamdan oluşan tanımlayıcı sayısaldır: baştaki sıfır yasaktır (`1.2.3-alpha.01` geçersiz, `0` geçerli) ve en çok 32 basamaktır. En az bir harf ya da `-` içeren tanımlayıcı harf-sayılıdır (`alpha-1`, `-`, `0a` geçerli).
- İsteğe bağlı derleme üst verisi: sonda `+` ve noktayla ayrılmış bir ya da daha çok tanımlayıcı; boş tanımlayıcı yasak, karakterler `[0-9A-Za-z-]`, baştaki sıfır serbesttir (`1.2.3+001` geçerli). İlk `+` derlemeyi başlatır; ön sürüm `+` içeremez.
- Geçersiz örnekler: baştaki `v`/`V` (`v1.2.3`), eksik ya da fazla çekirdek kısmı (`1.2`, `1.2.3.4`), boş tanımlayıcı (`1.2.3-`, `1.2.3-a..b`, `1.2.3+`), izin dışı karakter (boşluk, `_`, ASCII dışı harf), baştaki ya da sondaki boşluk (kırpma yapılmaz), boş hücre `""`, metin olmayan hücre.
- Tek bir geçersiz sürüm bütün girdiyi geçersiz yapar (sıralanamaz).

Öncelik (karşılaştırma):

1. ANA, ALT, YAMA sırayla sayısal değerle karşılaştırılır (`2.10.0` > `2.9.4`).
2. Çekirdek eşitse ön sürümü olan sürüm, olmayandan küçüktür (`2.3.0-rc.1` < `2.3.0`).
3. İki ön sürüm tanımlayıcı tanımlayıcı soldan karşılaştırılır: ikisi sayısalsa sayısal değerle; ikisi harf-sayılıysa ASCII bayt sırasıyla (harf duyarlı: `RC` < `rc`, `-` rakamlardan küçük; biri ötekinin önekiyse kısa olan küçük: `alpha` < `alpha-1`); sayısal tanımlayıcı harf-sayılıdan küçüktür. Ortak öneki eşit olanlardan daha çok tanımlayıcısı olan büyüktür (`alpha` < `alpha.1`).
4. Derleme üst verisi önceliğe katılmaz: `1.4.2`, `1.4.2+a1`, `1.4.2+b7` önceliği eşittir.

Sıralama ve çıkış:

- `asc` öncelik küçükten büyüğe, `desc` büyükten küçüğe sıralar (bu sıralama yönüdür, kip değildir). Önceliği eşit satırlar (aynı dizgi ya da yalnız derlemesi farklı) her iki yönde de girdi sırasını korur (kararlı; `desc`'te eşitler ters çevrilmez).
- Yinelenen sürüm dizgisi hata değildir; her satır ayrı sıralanır.
- Çıkış tablosu girdinin bütün sütunlarını aynı sırayla ve hücreleri değiştirmeden taşır; yalnız satır sırası değişir.
- Verilen isteğe bağlı sütunlar şu sabit sırayla en sona eklenir: `major_column`, `minor_column`, `patch_column` (sayısal kısım, girdideki yazımıyla), `prerelease_column` (`-`'den sonraki ön sürüm metni, `+` öncesine kadar; yoksa `""`), `build_column` (`+`'dan sonraki metin; yoksa `""`), `rank_column` (çıkış tablosundaki sıra: 1'den başlayan ondalıksız tam sayı; eşit öncelikli satırlar da ardışık farklı numara alır).
- `direction` ve sütun adları satır olmasa da doğrulanır. Satırsız tablo: verilen yeni sütun adları eklenir, satır yok.
- Adı geçmeyen sütunların hücreleri denetlenmez ve olduğu gibi taşınır (ortak tablo kuralı gereği her hücre JSON metnidir).
- Sütun adları birebir dizgi eşitliğiyle ve harf duyarlı eşleşir, kırpma yapılmaz. İstekteki her sütun adı boş olmayan ve en az bir boşluk dışı karakter içeren metindir; yalnız boşluk (U+0020), sekme, U+000A ya da U+000D karakterlerinden oluşan ad geçersizdir. `column` tabloda vardır; yeni sütunlar tabloda yoktur ve birbirinden farklıdır.
- Her satır başlık genişliğindedir. Kurala uymayan tek bir hücre bütün girdiyi INVALID_INPUT yapar.
- Başarı: `{"ok":true,"result":{"table":{"columns":[...],"rows":[...]}}}`, çıkış 0.
- Hata: şemaya ya da bu koşullara uymayan girdi `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2.
- Belirlenimli: kayan nokta yok; sayısal kısımlar tamsayı olarak karşılaştırılır, metinler ASCII bayt sırasıyla. Aynı girdi her işletim sisteminde bayt bayt aynı çıktıyı verir.
- Çıktı bir sürüm uyumluluğu ya da sözleşme taahhüdü değildir; yalnız SemVer önceliğine göre sıradır.

## Elle hesaplanmış örnekler

1. Öncelik zinciri, `asc`.
   Girdi: `{"table":{"columns":["kod","surum"],"rows":[["SRV-1","2.3.0"],["SRV-2","2.3.0-beta.11"],["SRV-3","2.3.0-alpha"],["SRV-4","2.3.0-rc.1"],["SRV-5","2.3.0-alpha.beta"],["SRV-6","2.3.0-beta.2"],["SRV-7","2.3.0-alpha.1"],["SRV-8","2.3.0-beta"]]},"column":"surum","direction":"asc"}`
   Hesap: `alpha` < `alpha.1` (daha çok tanımlayıcı) < `alpha.beta` (sayısal `1` < harf-sayılı `beta`) < `beta` (`alpha` < `beta`) < `beta.2` < `beta.11` (2 < 11 sayısal) < `rc.1` (`beta` < `rc`) < `2.3.0` (ön sürümsüz en büyük).
   Çıktı: `{"ok":true,"result":{"table":{"columns":["kod","surum"],"rows":[["SRV-3","2.3.0-alpha"],["SRV-7","2.3.0-alpha.1"],["SRV-5","2.3.0-alpha.beta"],["SRV-8","2.3.0-beta"],["SRV-6","2.3.0-beta.2"],["SRV-2","2.3.0-beta.11"],["SRV-4","2.3.0-rc.1"],["SRV-1","2.3.0"]]}}}`

2. Derleme üst verisi eşitliği ve sayısal çekirdek, `asc`, `"build_column":"derleme","rank_column":"sira"`.
   Girdi: `{"table":{"columns":["kod","surum"],"rows":[["DG-1","1.4.2+b7"],["DG-2","1.12.0"],["DG-3","1.4.10"],["DG-4","1.4.2"],["DG-5","1.4.2+a1"]]},"column":"surum","direction":"asc","build_column":"derleme","rank_column":"sira"}`
   Hesap: üç `1.4.2` önceliği eşit, girdi sırası DG-1, DG-4, DG-5 korunur (`+a1` < `+b7` olsa da derleme katılmaz); `1.4.2` < `1.4.10` (2 < 10) < `1.12.0` (4 < 12).
   Çıktı: `{"ok":true,"result":{"table":{"columns":["kod","surum","derleme","sira"],"rows":[["DG-1","1.4.2+b7","b7","1"],["DG-4","1.4.2","","2"],["DG-5","1.4.2+a1","a1","3"],["DG-3","1.4.10","","4"],["DG-2","1.12.0","","5"]]}}}`

3. `desc` ve ayrıştırma sütunları, `"major_column":"ana","minor_column":"alt","patch_column":"yama","prerelease_column":"on"`.
   Girdi: `{"table":{"columns":["kod","surum"],"rows":[["K-1","3.1.0"],["K-2","3.1.0-rc.2"],["K-3","3.2.0"],["K-4","3.1.0+x"]]},"column":"surum","direction":"desc","major_column":"ana","minor_column":"alt","patch_column":"yama","prerelease_column":"on"}`
   Hesap: `3.2.0` en büyük; `3.1.0` ile `3.1.0+x` eşit, girdi sırası (K-1, K-4) korunur; `3.1.0-rc.2` en küçük.
   Çıktı: `{"ok":true,"result":{"table":{"columns":["kod","surum","ana","alt","yama","on"],"rows":[["K-3","3.2.0","3","2","0",""],["K-1","3.1.0","3","1","0",""],["K-4","3.1.0+x","3","1","0",""],["K-2","3.1.0-rc.2","3","1","0","rc.2"]]}}}`

4. Harf duyarlılığı ve tireli tanımlayıcı, `asc`.
   Girdi: `{"table":{"columns":["kod","surum"],"rows":[["E-1","1.2.3-rc.1"],["E-2","1.2.3-RC.1"],["E-3","1.2.3-alpha-1"],["E-4","1.2.3-alpha.1"]]},"column":"surum","direction":"asc"}`
   Hesap: ilk tanımlayıcılar `rc`, `RC`, `alpha-1`, `alpha`; ASCII sırası `RC` (R kodu 82) < `alpha` < `alpha-1` (önek kısa olan küçük) < `rc` (r kodu 114).
   Çıktı: `{"ok":true,"result":{"table":{"columns":["kod","surum"],"rows":[["E-2","1.2.3-RC.1"],["E-4","1.2.3-alpha.1"],["E-3","1.2.3-alpha-1"],["E-1","1.2.3-rc.1"]]}}}`

5. Geçersiz `v` öneki.
   Girdi: `{"table":{"columns":["kod","surum"],"rows":[["V-1","1.2.3"],["V-2","v1.2.4"]]},"column":"surum","direction":"asc"}`
   Çıktı: `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2.

6. Baştaki sıfır.
   Girdi: `{"table":{"columns":["kod","surum"],"rows":[["Z-1","01.2.3"]]},"column":"surum","direction":"asc"}` → `INVALID_INPUT`, çıkış 2. Aynı sonuç `1.2.3-alpha.01` için de geçerlidir; `1.2.3+001` ise geçerlidir (derlemede baştaki sıfır serbest).

7. Satırsız tablo, `"rank_column":"sira"`.
   Girdi: `{"table":{"columns":["kod","surum"],"rows":[]},"column":"surum","direction":"desc","rank_column":"sira"}`
   Çıktı: `{"ok":true,"result":{"table":{"columns":["kod","surum","sira"],"rows":[]}}}`

8. Geçersiz yön (`"direction":"ASC"`, harf duyarlı): satır olmasa da `INVALID_INPUT`, çıkış 2.
