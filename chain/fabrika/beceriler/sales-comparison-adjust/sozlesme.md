# sales-comparison-adjust 0.1.0 sözleşmesi

Görev: her satırda emsal fiyatına yüzdelik düzeltme kalemlerinin toplamını uygulayarak düzeltilmiş fiyatı (ve miktar verilmişse birim değeri) hesaplar ve yeni sütunlar olarak en sona ekler. Kaynak: ABD Gelir İdaresi IRS Publication 561 "Determining the Value of Donated Property", karşılaştırmalı satışlar (comparable sales) yöntemi: benzer malların satış fiyatları, değerlenen malla aralarındaki farklar için düzeltilerek karşılaştırılır (ABD devlet eseri, kamu malı). Tanım kendi sözlerimizle yazılmıştır; düzeltmelerin toplamsal yüzde olarak uygulanması bu sözleşmenin seçimidir. Telifli bir ekspertiz kitabının ya da fiyat rehberinin düzeltme tablosu kullanılmaz.

Girdi: `{"table": ortak tablo, "price_column": ad, "adjustment_columns": [ad, ...], "quantity_column": ad, "adjusted_column": ad, "unit_value_column": ad, "decimals": 0–8 tam sayı}`; `quantity_column` ve `unit_value_column` isteğe bağlıdır ve ikisi birlikte verilir ya da ikisi birlikte verilmez (yalnız biri verilirse geçersiz); diğer alanlar zorunlu; başka alan yok.

## Ad kuralları

- `adjustment_columns` 1–10 öğeli dizidir; öğeler birbirinden farklıdır. `price_column`, `adjustment_columns` öğeleri ve (verilmişse) `quantity_column` birbirinden farklıdır ve hepsi tabloda vardır.
- `adjusted_column` ve (verilmişse) `unit_value_column` boş olmayan dizgilerdir, tabloda yoktur ve birbirinden farklıdır.
- Sütun adları birebir, harf duyarlı ve kırpılmadan eşleşir (`Fiyat` ile `fiyat` farklı). Yalnız boşluktan oluşan bir ad (`" "`) boş sayılmaz; geçerli bir addır ve yalnız kendisiyle eşleşir.

## Hücre kuralları (her satır bir emsal)

- Fiyat P: ondalık metin, P > 0.
- Her düzeltme aᵢ: yüzde olarak ondalık metin (`5` = %5, `-3.5` = −%3,5; `%` işareti yazılmaz), −100 < aᵢ ≤ 100.
- Toplam düzeltme T = Σaᵢ (satır içindeki bütün düzeltme sütunları): T ≤ −100 ise bütün girdi geçersizdir. T > −100 olduğu sürece tek tek kalemler ve toplam başka sınıra bağlı değildir (10 kalemle T en çok 1000 olabilir).
- Miktar Q (verilmişse): ondalık metin, Q > 0 (ör. alan, adet).
- Boş hücre hiçbir hesap sütununda varsayılan değer almaz: boş düzeltme hücresi 0 sayılmaz, geçersizdir (düzeltmesiz kalem `0` yazılır).
- Adı geçmeyen sütunlar denetlenmez ve olduğu gibi kalır. Satırlar birbirinden bağımsızdır; aynı emsalin iki kez yer alması (yinelenen satır) denetlenmez, her satır ayrı hesaplanır.

## Hesap

- Kesin kesirle (Fraction); kayan nokta yok.
- Düzeltilmiş fiyat A = P × (1 + T/100) (toplamsal düzeltme; kalemler birbirinin üzerine bileşik uygulanmaz).
- Birim değer U = A / Q; yuvarlanmamış kesin A'dan hesaplanır (yazılmış A'dan değil).
- A ve U, `decimals` kesir basamağına `half_up` (tam yarıda sıfırdan uzağa: `2.125`→`2.13`) yuvarlanır ve her zaman tam `decimals` kesir basamağıyla yazılır (`decimals` 0 ise nokta yazılmaz). A > 0 olduğundan sonuç negatif değildir; yuvarlamayla sıfıra inen değer `0.00` biçiminde yazılır (negatif sıfır yok).
- Yazılan her değer en çok 32 tam basamaklı olmalıdır; aşan tek bir sonuç bütün girdiyi geçersiz yapar.
- Çarpımsal (ardışık) düzeltme, emsallerin ağırlıklı ortalaması ya da uzlaştırılması, emsal seçimi ve değer aralığı üretimi kapsam dışıdır; bunlar ayrı adımlardır (ör. ortalama için table-group-sum ve table-column-divide).

## Çıkış

- Girdi sütunları, sırası ve bütün hücreleri değişmeden kalır; satır sırası korunur. Yeni sütunlar en sona: `adjusted_column`, sonra (verilmişse) `unit_value_column`.
- `quantity_column` verilmezse birim değer sütunu üretilmez.
- Satırsız tablo: yalnız yeni sütun adları eklenir, `rows` boş kalır. `decimals` ve ad kuralları satır olmasa da doğrulanır.
- Başarı satırı: `{"ok":true,"result":{"table":{"columns":[...],"rows":[...]}}}`, çıkış 0.

## Ortak kurallar

- Ondalık metin deseni `^-?[0-9]{1,32}(\.[0-9]{1,8})?$` (nokta ayraç; `-0` sıfırdır ve çıkışta `-0` yazılmaz).
- `decimals` JSON tam sayısıdır (`2.0`, `"2"`, `true` geçersiz), 0–8.
- Ortak tablo: sütun adları boş olmayan, benzersiz dizgilerdir; her satır başlık genişliğindedir, her hücre dizgidir.
- Kurala uymayan tek bir hücre bütün girdiyi INVALID_INPUT yapar; kısmi sonuç yoktur.
- Hata: şemaya ya da bu koşullara uymayan girdi `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2.
- Belirlenimli: aynı girdi her işletim sisteminde bayt bayt aynı çıktıyı verir.

## Elle hesaplanmış örnekler

Örnek 1 — miktarsız (ikinci el araç emsalleri).

Girdi:
```json
{"table":{"columns":["emsal","fiyat","km","hasar","donanim"],"rows":[["E1","250000","-5","-3.5","2"],["E2","199999","3.333","-1.111","0"]]},"price_column":"fiyat","adjustment_columns":["km","hasar","donanim"],"adjusted_column":"duzeltilmis","decimals":2}
```
Hesap: E1: T = −6.5; 250000 × 0.935 = 233750 → `233750.00`. E2: T = 2.222; 199999 × 1.02222 = 204442.97778 → `204442.98`.

Çıktı:
```json
{"ok":true,"result":{"table":{"columns":["emsal","fiyat","km","hasar","donanim","duzeltilmis"],"rows":[["E1","250000","-5","-3.5","2","233750.00"],["E2","199999","3.333","-1.111","0","204442.98"]]}}}
```

Örnek 2 — miktarlı; birim değer kesin A'dan.

Girdi:
```json
{"table":{"columns":["emsal","fiyat","konum","yas","alan"],"rows":[["S1","1200000","10","-7.25","150"],["S2","10","0.06","0","2"]]},"price_column":"fiyat","adjustment_columns":["konum","yas"],"quantity_column":"alan","adjusted_column":"duzeltilmis","unit_value_column":"birim","decimals":2}
```
Hesap: S1: T = 2.75; 1200000 × 1.0275 = 1233000 → `1233000.00`; 1233000 / 150 = 8220 → `8220.00`. S2: T = 0.06; 10 × 1.0006 = 10.006 → `10.01`; birim kesin 10.006 / 2 = 5.003 → `5.00` (yazılmış 10.01'den hesaplansaydı 5.005 → 5.01 olurdu; bu yanlıştır).

Çıktı:
```json
{"ok":true,"result":{"table":{"columns":["emsal","fiyat","konum","yas","alan","duzeltilmis","birim"],"rows":[["S1","1200000","10","-7.25","150","1233000.00","8220.00"],["S2","10","0.06","0","2","10.01","5.00"]]}}}
```

Geçersiz örnekler (hepsi `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2): düzeltmeler `-60` ve `-40` (T = −100); tek düzeltme `-100` ya da `100.5`; boş düzeltme hücresi; fiyat `0`; miktar `0`; `quantity_column` var ama `unit_value_column` yok; `adjusted_column` tabloda zaten var; `adjustment_columns` boş dizi ya da 11 öğe ya da aynı ad iki kez; `adjustment_columns` içinde `price_column`; fazla alan (ör. `"mode":"multiplicative"`).
