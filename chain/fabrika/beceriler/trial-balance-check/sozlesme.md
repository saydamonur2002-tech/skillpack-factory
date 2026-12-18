# trial-balance-check 0.1.0 sözleşmesi

Görev: hesap satırlarının borç ve alacak tutarlarından her hesabın bakiyesini ve yönünü yazar, en sona toplam borç ile toplam alacağın verilen tolerans içinde eşit olup olmadığını gösteren tek bir özet satırı ekler. Kaynak: çift taraflı kayıt ilkesi (her kayıtta borç toplamı alacak toplamına eşittir, dolayısıyla bütün hesapların borç toplamı alacak toplamına eşit olmalıdır); kamu malı tanım Luca Pacioli, *Summa de arithmetica*, "Particularis de computis et scripturis" bölümü (1494). Tanım ve formül bu sözleşmenin kendi sözleridir; hesap planı, mevzuat ya da standart metni kullanılmaz.

Girdi: `{"table": ortak tablo, "account_column": ad, "debit_column": ad, "credit_column": ad, "tolerance": ondalık metin, "balance_column": ad, "side_column": ad, "total_label": metin, "decimals": 0–8 tam sayı}`; başka alan yok, eksik alan yok.

- Bir satır = bir hesap (önceki adım, ör. table-group-sum, hesap bazında toplamış olabilir). Hesap kodu tekrar edebilir: toplama yapılmaz, satırlar ayrı kalır ve ayrı ayrı yazılır.
- `account_column`, `debit_column`, `credit_column` tabloda vardır ve üçü birbirinden farklıdır. `balance_column` ve `side_column` tabloda yoktur, boş değildir, yalnız boşluktan oluşmaz ve birbirinden farklıdır. Sütun adı eşleşmesi birebir dizgi eşitliğidir (harf duyarlı, kırpma yok). "Yalnız boşluk": boş olmayan ve Python `str.isspace()` sonucu doğru olan dizge.
- Hesap hücresi boş (`""`) olamaz ve yalnız boşluktan oluşamaz; başka bir biçim denetimi yoktur (hesap planı doğrulaması yapılmaz).
- Borç ve alacak hücreleri ondalık metin ve ≥ 0'dır (`-0` sıfırdır ve kabul edilir). Boş hücre geçersizdir.
- `tolerance` JSON dizgisi, ondalık metin ve ≥ 0'dır (ör. `"0.00"`); JSON sayısı geçersizdir.
- `total_label` JSON dizgisidir, boş değildir, yalnız boşluktan oluşmaz ve hesap sütunundaki hiçbir hücreye birebir eşit değildir (harf duyarlı: `TOPLAM` varken `toplam` kabul edilir).
- `decimals` JSON tam sayısıdır (`2.0`, `"2"`, `true` geçersiz), 0 ≤ `decimals` ≤ 8.
- `tolerance`, `total_label`, `decimals` ve yeni sütun adları satır olmasa da doğrulanır.
- Hesap satırı: bakiye = borç − alacak kesin (Fraction) hesaplanır. `balance_column` = bakiyenin `decimals` kesir basamağına `half_up` (tam yarıda sıfırdan uzağa: `2.125`→`2.13`, `-2.125`→`-2.13`) yuvarlanmış hali, her zaman tam `decimals` kesir basamağıyla (`decimals` 0 ise nokta yazılmaz). `side_column` kesin (yuvarlanmamış) bakiyeye göre: > 0 ise `borc`, < 0 ise `alacak`, = 0 ise `sifir`. Bu yüzden yuvarlanmış bakiye `0.00` görünürken yön `borc` ya da `alacak` olabilir (bakiye `0.004`, `decimals` 2 → `0.00`, `borc`).
- Hesap satırlarının girdi hücreleri değiştirilmeden korunur (borç ve alacak hücreleri yeniden biçimlenmez); iki yeni hücre satırın sonuna eklenir.
- Özet satırı (her zaman tam bir tane, en sonda): `account_column` = `total_label`; `debit_column` = bütün borçların kesin toplamı, `credit_column` = bütün alacakların kesin toplamı, ikisi de `decimals` basamağına `half_up` yuvarlanıp tam `decimals` kesir basamağıyla; `balance_column` = kesin toplam borç − kesin toplam alacak, aynı kuralla yuvarlanır (yuvarlanmış toplamların farkı değildir); `side_column` = |kesin toplam borç − kesin toplam alacak| ≤ `tolerance` ise `denge`, değilse `dengesiz` (karşılaştırma kesin değerlerle, yuvarlamadan önce). Girdi tablosunun diğer bütün sütunları özet satırında `""` olur.
- Çıkış sütunları: girdi sütunları girdi sırasıyla, sonra `balance_column`, sonra `side_column`. Satırlar: hesap satırları girdi sırasıyla, sonra özet satırı.
- Satırsız tablo: yalnız özet satırı; toplamlar ve fark sıfırdır (`decimals` 2 → `0.00`), yön `denge`.
- Yazılan her sayı ondalık metin desenine sığmalıdır: tam kısmı 32 basamağı aşan toplam ya da bakiye girdiyi INVALID_INPUT yapar. Negatif sıfır yazılmaz (`-0.004`, `decimals` 2 → `0.00`).
- Adı geçmeyen sütunların hücreleri denetlenmez (yalnız ortak tablo kuralı: her hücre JSON dizgisidir).
- Kapsam dışı: hesap planı doğrulaması, hesap türüne göre normal bakiye yönü, kapanış ve düzeltme kayıtları, fiş bazında denge. Beceri denetim görüşü, hile tespiti, vergi ya da hukuki görüş vermez; `denge` yalnız iki toplamın tolerans içinde eşit olduğunu söyler.
- Ondalık metin deseni `^-?[0-9]{1,32}(\.[0-9]{1,8})?$` (nokta ayraç; `-0` sıfırdır ve çıkışta `-0` yazılmaz).
- Her satır başlık genişliğindedir. Kurala uymayan tek bir hücre bütün girdiyi INVALID_INPUT yapar.
- Başarı: `{"ok":true,"result":{"table":{"columns":[...],"rows":[...]}}}`.
- Hata: şemaya ya da bu koşullara uymayan girdi `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2.

## Örnekler (elle hesaplanmış)

Örnek 1 (dengede). Girdi:

```json
{"table":{"columns":["hesap","ad","borc","alacak"],"rows":[["100","Kasa","1500.00","0"],["120","Alicilar","2500.5","500.25"],["320","Saticilar","0","3500.25"]]},"account_column":"hesap","debit_column":"borc","credit_column":"alacak","tolerance":"0.00","balance_column":"bakiye","side_column":"yon","total_label":"TOPLAM","decimals":2}
```

Hesap: 1500.00 − 0 = 1500.00 (`borc`); 2500.5 − 500.25 = 2000.25 (`borc`); 0 − 3500.25 = −3500.25 (`alacak`). Toplam borç 1500 + 2500.5 + 0 = 4000.5; toplam alacak 0 + 500.25 + 3500.25 = 4000.5; fark 0 ≤ 0.00 → `denge`. Çıktı (çıkış 0):

```json
{"ok":true,"result":{"table":{"columns":["hesap","ad","borc","alacak","bakiye","yon"],"rows":[["100","Kasa","1500.00","0","1500.00","borc"],["120","Alicilar","2500.5","500.25","2000.25","borc"],["320","Saticilar","0","3500.25","-3500.25","alacak"],["TOPLAM","","4000.50","4000.50","0.00","denge"]]}}}
```

Örnek 2 (tekrar eden hesap, yuvarlama, tolerans). Girdi:

```json
{"table":{"columns":["hesap","borc","alacak"],"rows":[["600","100.04","0"],["600","0","100"],["770","0.04","0.04"]]},"account_column":"hesap","debit_column":"borc","credit_column":"alacak","tolerance":"0.05","balance_column":"bakiye","side_column":"yon","total_label":"TOPLAM","decimals":1}
```

Hesap: 100.04 → `100.0` (`borc`); −100 → `-100.0` (`alacak`); 0 → `0.0` (`sifir`). Kesin toplam borç 100.08 → `100.1`; kesin toplam alacak 100.04 → `100.0`; kesin fark 0.04 → `0.0` (yuvarlanmış toplamların farkı 0.1 değil); |0.04| ≤ 0.05 → `denge`. Çıktı (çıkış 0):

```json
{"ok":true,"result":{"table":{"columns":["hesap","borc","alacak","bakiye","yon"],"rows":[["600","100.04","0","100.0","borc"],["600","0","100","-100.0","alacak"],["770","0.04","0.04","0.0","sifir"],["TOPLAM","100.1","100.0","0.0","denge"]]}}}
```

Aynı girdi `"tolerance":"0.00"` ile verilirse yalnız özet satırının yönü değişir: 0.04 > 0.00 → `dengesiz`.

Örnek 3 (satırsız tablo). Girdi `{"table":{"columns":["hesap","borc","alacak"],"rows":[]},"account_column":"hesap","debit_column":"borc","credit_column":"alacak","tolerance":"0","balance_column":"bakiye","side_column":"yon","total_label":"TOPLAM","decimals":0}` → `{"ok":true,"result":{"table":{"columns":["hesap","borc","alacak","bakiye","yon"],"rows":[["TOPLAM","0","0","0","denge"]]}}}`, çıkış 0.

Örnek 4 (geçersiz). Örnek 1'in girdisinde `"total_label":"100"` (hesap sütununda zaten var) → `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2.
