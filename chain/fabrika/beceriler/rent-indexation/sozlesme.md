# rent-indexation 0.1.0 sözleşmesi

Görev: her satırda mevcut kiraya, endeks oranı ile tavan oranının küçüğünü uygulayarak yeni kirayı hesaplar ve uygulanan oranla yeni kirayı iki yeni sütun olarak en sona ekler. Kaynak: endekse bağlı ayarlamanın genel tanımı, yeni tutar = taban tutar × (1 + endeks değişim oranı); kamu malı dayanak: ABD Çalışma İstatistikleri Bürosu (BLS) "How to Use the Consumer Price Index for Escalation" (federal hükümet yayını, kamu malı). Tavan kuralı (artış, yasal ya da sözleşmesel üst oranı geçemez; ör. Türk Borçlar Kanunu md. 344'teki genel ilke, resmî mevzuat metni, FSEK md. 31 gereği üzerinde fikrî hak yoktur) yalnız tanım olarak alınır: uygulanan oran = min(endeks, tavan). Hiçbir endeks değeri, tavan değeri ya da resmî tablo beceriye gömülmez; hepsi girdidir.

Girdi: `{"table": ortak tablo, "rent_column": ad, "index_rate_column": ad, "cap_rate_column": ad, "decimals": 0–8 tam sayı}`; beş alanın hepsi zorunludur, başka alan yok; üç sütun adı birbirinden farklıdır.

- Bir satır = bir kira sözleşmesi (ya da bir artış durumu). Tek işlev: yalnız tek dönemlik bir artış uygulanır; kademeli, birikimli (birden çok dönem art arda), aylık bölüştürülmüş ya da geriye dönük artış, endeksin kendisini hesaplama (ör. 12 aylık ortalama), depozito ve gider hesabı yoktur. Bunlar zincirde ayrı adımdır.
- Oranlar **oran olarak verilir, yüzde değil**: %25 → `0.25`, `1` = %100. Yüzde biçimindeki veri zincirde önceden `table-column-divide` ile 100'e bölünür. `%` işareti geçersizdir.
- Tavan sabit parametre değil, **satır başına sütundur** (`cap_rate_column`); bütün sözleşmeler aynı tavana tabiyse aynı değer her satıra yazılır. Tavan sütunu zorunludur; "tavansız" seçeneği yoktur (tavan uygulanmayacaksa endeksten büyük ya da ona eşit bir değer yazılır).
- Hücre kuralları:
  - `rent_column` (mevcut kira): ondalık metin, > 0 (`0`, `-0` ve negatif geçersiz). Kiranın `decimals`'tan fazla kesir basamağı taşıması serbesttir; yuvarlama yalnız sonuçta yapılır.
  - `index_rate_column` (endeks oranı): ondalık metin, ≥ −1. **Negatif endeks (düşüş) geçerlidir** ve olduğu gibi uygulanır: kira düşer. Sıfıra kırpma (artış yoksa kira aynı kalsın kuralı) bu becerinin işi değildir. −1'den küçük değer geçersizdir. Üst sınır yoktur (yalnız desen ve 32 tam basamak sınırı).
  - `cap_rate_column` (tavan oranı): ondalık metin, ≥ 0 (negatif tavan geçersiz; `0` geçerlidir ve artışı sıfırlar, ama negatif endeksi engellemez).
- Hesap (kesin; kayan nokta yok; Fraction ya da tablo.py bağlamı):
  - uygulanan oran a = min(endeks, tavan), sayısal değerle karşılaştırılır (`0.250` = `0.25`). Tavan ≥ 0 olduğundan negatif endeks her zaman olduğu gibi uygulanır.
  - yeni kira = kira × (1 + a), kesin çarpım; ara yuvarlama yoktur. a ≥ −1 ve kira > 0 olduğundan yeni kira ≥ 0'dır (a = −1 ise `0`).
- Yazım:
  - `applied_rate`: a, yuvarlanmadan (değer zaten iki girdi oranından biridir) en kısa biçimde yazılır: sondaki kesir sıfırları ve boş kalan nokta atılır, tam kısımda baştaki sıfırlar atılır (`0` dışında), negatif sıfır yazılmaz (`0.250`→`0.25`, `00.5`→`0.5`, `0.0`→`0`, `-0`→`0`, `-0.020`→`-0.02`).
  - `new_rent`: `decimals` kesir basamağına `half_up` ile yuvarlanır (tam yarıda sıfırdan uzağa: `105.105`→`105.11`) ve her zaman tam `decimals` kesir basamağıyla yazılır (`decimals` 0 ise nokta yazılmaz; `12500`→`12500.00`); tam kısımda baştaki sıfır yazılmaz (`0` dışında: `0.50`); negatif sıfır yazılmaz (`0.00`).
- `decimals` JSON tam sayısıdır (`2.0`, `"2"`, `true` geçersiz), 0–8, ve satır olmasa da doğrulanır.
- Çıkış: girdi tablosunun bütün sütunları ve satırları aynı sırayla ve aynen kalır; sonuna sırasıyla `applied_rate`, `new_rent` sütunları eklenir. Bu iki addan biri girdi tablosunda zaten varsa girdi geçersizdir. Başarı: `{"ok":true,"result":{"table":{"columns":[...],"rows":[...]}}}`, çıkış 0.
- Satırsız tablo: `decimals` doğrulanır, adı geçen üç sütunun varlığı denetlenir, yalnız iki sütun adı eklenir, satır yoktur.
- Sütun adları birebir dizgi eşitliğiyle eşlenir: harf duyarlıdır (`Kira` ≠ `kira`), kırpma yapılmaz (`"kira "` ≠ `"kira"`); yalnız boşluktan oluşan ad (ör. `" "`) boş sayılmaz, tabloda birebir varsa geçerlidir. Boş ad (`""`) geçersizdir. `applied_rate`/`new_rent` denetimi de birebir yapılır (`New_Rent` tabloda olabilir).
- Adı geçmeyen sütunlar denetlenmez: içerikleri (boş hücre, sayı olmayan metin dahil) olduğu gibi taşınır; yalnız ortak tablo şeması gereği her hücre JSON metnidir. Aynı değerli satırlar (yinelenen sözleşme kimliği dahil) ayrı ayrı işlenir; tekillik denetlenmez.
- Ondalık metin deseni `^-?[0-9]{1,32}(\.[0-9]{1,8})?$` (nokta ayraç; `-0` sıfırdır ve çıkışta `-0` yazılmaz; baştaki sıfırlar geçerlidir, `010000` = 10000). Boş hücre (`""`), yalnız boşluk, baştaki/sondaki boşluk, `+` işareti, virgül (`0,25`), binlik ayraç, `%` işareti ve üslü gösterim (`1e3`) desene uymaz ve geçersizdir.
- 32 tam basamak sınırı: yuvarlanmış `new_rent` 32'den fazla tam basamak taşıyorsa bütün girdi geçersizdir.
- Her satır başlık genişliğindedir; adı geçen üç sütun tabloda vardır.
- Kurala uymayan tek bir hücre bütün girdiyi INVALID_INPUT yapar; kısmi sonuç yazılmaz.
- Hata: şemaya ya da bu koşullara uymayan girdi `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2. (JSON'da yinelenen anahtar standart §5.2 gereği `INVALID_JSON`'dur.)
- Belirlenimlilik: aynı girdi her işletim sisteminde bayt bayt aynı çıktıyı verir; kayan nokta, yerel ayar ve saat kullanılmaz.

## Elle hesaplanmış örnekler

Örnek 1 — `decimals` 2 (oranlar yalnız örnek değerleridir, resmî veri değildir):

```json
{"table":{"columns":["sozlesme","kira","endeks","tavan"],
 "rows":[["D1","10000","0.6477","0.25"],
         ["D2","8500.50","0.0312","0.25"],
         ["D3","7000","-0.02","0.25"],
         ["D4","12000","0.250","0.25"]]},
 "rent_column":"kira","index_rate_column":"endeks","cap_rate_column":"tavan","decimals":2}
```

Hesap:
- `D1`: a = min(0.6477, 0.25) = 0.25 → `0.25`; 10000 × 1.25 = 12500 → `12500.00`.
- `D2`: a = min(0.0312, 0.25) = 0.0312 → `0.0312`; 8500.50 × 1.0312 = 8500.50 + 265.2156 = 8765.7156 → `8765.72`.
- `D3`: a = min(−0.02, 0.25) = −0.02 → `-0.02` (düşüş uygulanır); 7000 × 0.98 = 6860 → `6860.00`.
- `D4`: endeks `0.250` ile tavan `0.25` sayısal olarak eşit; a = 0.25 → en kısa biçim `0.25`; 12000 × 1.25 = 15000 → `15000.00`.

Çıktı (çıkış 0):

```json
{"ok":true,"result":{"table":{"columns":["sozlesme","kira","endeks","tavan","applied_rate","new_rent"],
 "rows":[["D1","10000","0.6477","0.25","0.25","12500.00"],
         ["D2","8500.50","0.0312","0.25","0.0312","8765.72"],
         ["D3","7000","-0.02","0.25","-0.02","6860.00"],
         ["D4","12000","0.250","0.25","0.25","15000.00"]]}}}
```

Örnek 2 — tam yarı yuvarlama, sıfır tavan ve −1 endeks; `decimals` 2:

```json
{"table":{"columns":["k","r","e","t"],
 "rows":[["A","100.1","0.05","0.050"],["B","100","0.30","0"],["C","2500","-1","0.25"]]},
 "rent_column":"r","index_rate_column":"e","cap_rate_column":"t","decimals":2}
```

Hesap:
- `A`: a = 0.05 (endeks ile tavan eşit) → `0.05`; 100.1 × 1.05 = 105.105 → tam yarı, `half_up` → `105.11` (`half_even` olsaydı `105.10`; bu beceri `half_up` kullanır).
- `B`: a = min(0.30, 0) = 0 → `0`; 100 × 1 = 100 → `100.00`.
- `C`: a = min(−1, 0.25) = −1 → `-1`; 2500 × 0 = 0 → `0.00`.

Çıktı (çıkış 0):

```json
{"ok":true,"result":{"table":{"columns":["k","r","e","t","applied_rate","new_rent"],
 "rows":[["A","100.1","0.05","0.050","0.05","105.11"],
         ["B","100","0.30","0","0","100.00"],
         ["C","2500","-1","0.25","-1","0.00"]]}}}
```

Örnek 3 — `decimals` 0: tablo `{"columns":["r","e","t"],"rows":[["1001","0.0005","0.1"]]}`, sütunlar `r`/`e`/`t`. a = 0.0005 → `0.0005`; 1001 × 1.0005 = 1001.5005 → `1002` (yarıdan büyük). Çıktı:

```json
{"ok":true,"result":{"table":{"columns":["r","e","t","applied_rate","new_rent"],"rows":[["1001","0.0005","0.1","0.0005","1002"]]}}}
```

Örnek 4 — satırsız tablo `{"columns":["r","e","t"],"rows":[]}`, `decimals` 2 → `{"ok":true,"result":{"table":{"columns":["r","e","t","applied_rate","new_rent"],"rows":[]}}}`.

Geçersiz örnekler (her biri ortak hata, çıkış 2): kira `"0"`, `"-100"`, `""` ya da `"10.000,50"`; endeks `"-1.01"`, `"25%"`, `" 0.25"` ya da `"2.5e-1"`; tavan `"-0.01"`; `decimals` `9`, `-1`, `2.0` ya da `"2"` (satırsız tabloda da); `decimals` alanının eksik olması; tabloda zaten `new_rent` ya da `applied_rate` adlı sütun bulunması; `index_rate_column` ile `cap_rate_column` aynı ad; tabloda olmayan sütun adı; fazladan alan (ör. `"cap_rate"` ya da `"floor_rate"`).
