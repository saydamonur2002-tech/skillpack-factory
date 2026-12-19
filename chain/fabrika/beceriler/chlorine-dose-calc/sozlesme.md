# chlorine-dose-calc 0.1.0 sözleşmesi

Görev: her satırda debi ve hedef dozdan saf klor ihtiyacını (kg/gün), istekte ürün etkin madde oranı ve yoğunluğu verilmişse ürün besleme debisini (L/saat) hesaplar ve yeni sütunlar olarak en sona ekler. Kaynak: kütle dengesi genel tanımı, kütle debisi = hacim debisi × derişim; 1 mg/L = 1 g/m³ birim eşdeğerliğinden kg/gün = Q (m³/gün) × doz (mg/L) / 1000 (SI birim tanımları, NIST SP 811, ABD hükümeti belgesi, kamu malı; ABD birimli yaygın eşdeğeri lb/gün = MGD × mg/L × 8.34 aynı dengedir). Ürün debisi, etkin madde kütle oranı ve yoğunluk tanımlarından türetilir: ürün kütlesi = saf kütle / (p/100), ürün hacmi = ürün kütlesi / yoğunluk. Sodyum hipoklorit gibi ürünlerin oranı ve yoğunluğu bu beceride sabit değildir, kullanıcıdan gelir. Kod alınmamıştır; yalnız tanım ve formül.

Girdi: `{"table": ortak tablo, "flow_column": ad, "flow_unit": "m3/h" | "m3/d", "dose_column": ad, "product_percent": ondalık metin, "product_density": ondalık metin, "decimals": 0–8 tam sayı}`; `product_percent` ve `product_density` isteğe bağlıdır ama ya ikisi birlikte verilir ya hiçbiri (yalnız biri verilirse girdi geçersizdir); diğer dört alan zorunludur; başka alan yok; `flow_column` ile `dose_column` farklıdır.

Kapsam: yalnız doz × debi kütle dengesi ve ürün hacmine çevirme. Klor talebi (demand), kalıntı klor hedefi, temas süresi (CT), pH/sıcaklık etkisi, ürünün zamanla bozunması, pompa kalibrasyonu ve toplamlar kapsam dışıdır (toplam table-group-sum'ın, hedefe göre işaretleme table-threshold-flag'in işidir). Doz, uygulanacak dozdur; beceri talep ya da kalıntıdan doz türetmez.

## Girdi değerleri ve birimler

- Debi Q (`flow_column`): ondalık metin, Q ≥ 0 (`0` geçerlidir, sonuç sıfır). Birimi `flow_unit` ile bütün satırlar için tek bir değerdir.
- `flow_unit`: JSON metni, tam olarak `"m3/h"` (m³/saat) ya da `"m3/d"` (m³/gün); birebir dizgi eşitliği, harf duyarlı, kırpma yok (`"M3/h"`, `"m³/h"`, `" m3/h"`, `"m3/day"`, `""` geçersiz). Satır olmasa da doğrulanır.
- Hedef doz (`dose_column`): mg/L (= g/m³), ondalık metin, doz ≥ 0.
- `product_percent` (p): ürünün kütlece etkin (saf klor eşdeğeri) madde oranı, yüzde (`12.5` = %12.5), JSON metni olarak ondalık metin, 0 < p ≤ 100 (`100` dahil; `0`, `-0` ve `100.01` geçersiz).
- `product_density`: ürün yoğunluğu, kg/L, JSON metni olarak ondalık metin, > 0 (`0` ve `-0` geçersiz).
- İki ürün alanı bütün satırlara aynı değerle uygulanır; satır olmasa da doğrulanır. Sayı olarak verilen değer (`12.5`) ya da `null` geçersizdir (alan yok sayılmaz).
- `-0` sıfırdır: Q ≥ 0 ve doz ≥ 0 koşullarını sağlar.
- `decimals`: JSON tam sayısı, 0 ≤ `decimals` ≤ 8 (`2.0`, `"2"`, `true`, `null` geçersiz); satır olmasa da doğrulanır.

## Hesap (satır başına)

- Q_gün (m³/gün) = Q × 24 (`flow_unit` `"m3/h"` ise) ya da Q (`"m3/d"` ise).
- `chlorine_kg_per_day` = Q_gün × doz / 1000.
- `product_l_per_h` = (Q_gün × doz / 1000) / (p / 100) / yoğunluk / 24 (yalnız ürün alanları verilmişse).
- Bütün ara adımlar kesin kesirdir (Fraction ya da eşdeğer kesin aritmetik; bölmeler sonlu ondalık bağlamına yapılmaz); kayan nokta ve ara yuvarlama yoktur. `product_l_per_h` yuvarlanmamış kesin kg/gün değerinden hesaplanır, yazılan hücreden değil.

## Yazım

- Her sonuç kendi kesin değerinden bir kez `decimals` kesir basamağına `half_up` ile yuvarlanır (tam yarıda sıfırdan uzağa; tam yarı yalnız kesin değer tam yarıysa olur: `0.405` → 2 basamakta `0.41`, `half_even` olsaydı `0.40`) ve her zaman tam `decimals` kesir basamağıyla yazılır (`decimals` 0 ise nokta yazılmaz; `4` → 4 basamakta `4.0000`). Sonuçlar ≥ 0'dır; sıfır ya da sıfıra yuvarlanan değer `0`, `0.00` vb. yazılır, `-0` yazılmaz.
- Yuvarlanmış sonuçlardan birinin tam kısmı 32 basamağı aşarsa (yuvarlamayla 10^32'ye ulaşma dahil) bütün girdi INVALID_INPUT olur.

## Çıkış

- Başarı: `{"ok":true,"result":{"table": çıkış tablosu}}`, çıkış 0.
- Çıkış tablosu: girdi sütunları kendi sırasıyla ve hücreleri değiştirilmeden (`2.50` yine `2.50`), ardından `chlorine_kg_per_day`, ve ürün alanları verilmişse `product_l_per_h`. Satır sayısı ve sırası değişmez.
- Eklenecek sütun adları girdi tablosunda birebir eşitlikle bulunursa girdi geçersizdir (harf duyarlı). Ürün alanları verilmemişken tabloda `product_l_per_h` adlı sütun bulunması sorun değildir.
- Satırlar bağımsızdır: anahtar ya da gruplama yoktur; aynı nokta adı ya da birebir aynı satır birden çok kez gelirse her biri ayrı hesaplanır, birleştirme ya da toplama yoktur.
- Satırsız tablo: yalnız yeni sütun adları (1 ya da 2) eklenir, `rows` boş dizi kalır. `flow_unit`, ürün alanları (birlikte olma kuralı dahil), `decimals`, adı geçen sütunların varlığı, ad farklılığı ve yeni adların tabloda olmaması yine denetlenir.

## Ortak kurallar ve geçersizlik

- Ondalık metin deseni `^-?[0-9]{1,32}(\.[0-9]{1,8})?$` (nokta ayraç; `-0` sıfırdır ve çıkışta `-0` yazılmaz); hem hücreler hem ürün alanları buna uyar. Boş hücre `""`, yalnız boşluklu ya da başı/sonu boşluklu değer (`" 2"`), `+2`, `.5`, `2.`, `1,5`, `1e2` desene uymaz ve geçersizdir.
- Ortak tablo: `{"columns": [ad, ...], "rows": [[metin, ...], ...]}`; `columns` en az bir öğeli, öğeleri boş olmayan ve birebir eşitlikle benzersiz JSON metinleri (yinelenen başlık geçersiz); her satır başlık genişliğinde; bütün hücreler JSON metnidir.
- Sütun adları birebir dizgi eşitliğiyle eşlenir: harf duyarlıdır (`Doz` ile `doz` farklıdır), kırpma yapılmaz. Yalnız boşluktan oluşan ad (ör. `" "`) boş değildir ve sıradan bir ad gibi kullanılır; boş ad `""` geçersizdir. Adı geçen her sütun tabloda bulunmalıdır.
- Yalnız adı geçen sütunların hücreleri denetlenir; diğer sütunların hücreleri (boş dahil, herhangi bir metin) denetlenmez ve aynen kopyalanır.
- Yinelenen JSON anahtarı standart §5.2 gereği `INVALID_JSON`'dur, bu sözleşmenin INVALID_INPUT kuralına girmez.
- Adı geçen sütunlarda kurala uymayan tek bir hücre bütün girdiyi INVALID_INPUT yapar; kısmi sonuç yazılmaz.
- Hata: şemaya ya da bu koşullara uymayan girdi `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2.
- Belirlenimli: kesin aritmetik, kayan nokta yok; aynı girdi her işletim sisteminde, saat diliminde ve yerel ayarda bayt bayt aynı çıktıyı verir.

## Elle hesaplanmış örnekler

Örneklerdeki ürün değerleri (%12.5 etkin madde, 1.2 kg/L) uydurma örnek değerlerdir; belirli bir ürünün etiketinden ya da bir kaynaktan alınmamıştır. Gerçek kullanımda ürünün kendi değerleri verilir.

Örnek 1 (`flow_unit` `"m3/h"`, ürün alanları var, `decimals` 2; ikinci satırda tam yarı):

```json
{"table":{"columns":["nokta","q","doz"],"rows":[["Giriş","125","2"],["Depo","40.5","1.5"]]},"flow_column":"q","flow_unit":"m3/h","dose_column":"doz","product_percent":"12.5","product_density":"1.2","decimals":2}
```

- Giriş: Q_gün = 125 × 24 = 3000; kg/gün = 3000 × 2 / 1000 = 6 → `6.00`; L/saat = 6 / 0.125 / 1.2 / 24 = 48 / 1.2 / 24 = 40 / 24 = 1.6666… → `1.67`.
- Depo: Q_gün = 40.5 × 24 = 972; kg/gün = 972 × 1.5 / 1000 = 1.458 → `1.46`; L/saat = 1.458 / 0.125 / 1.2 / 24 = 11.664 / 1.2 / 24 = 9.72 / 24 = 0.405 → tam yarı, `half_up` → `0.41`.

```json
{"ok":true,"result":{"table":{"columns":["nokta","q","doz","chlorine_kg_per_day","product_l_per_h"],"rows":[["Giriş","125","2","6.00","1.67"],["Depo","40.5","1.5","1.46","0.41"]]}}}
```

Örnek 2 (`flow_unit` `"m3/d"`, ürün alanları yok → yalnız `chlorine_kg_per_day`; `decimals` 4; tam yarı ve sıfır debi):

```json
{"table":{"columns":["tesis","gunluk","mgL"],"rows":[["A","5000","0.8"],["B","1234.5","2.5"],["C","0","3"]]},"flow_column":"gunluk","flow_unit":"m3/d","dose_column":"mgL","decimals":4}
```

- A: 5000 × 0.8 / 1000 = 4 → `4.0000`.
- B: 1234.5 × 2.5 / 1000 = 3.08625 → tam yarı, `half_up` → `3.0863` (`half_even` olsaydı `3.0862`).
- C: 0 × 3 / 1000 = 0 → `0.0000`.

```json
{"ok":true,"result":{"table":{"columns":["tesis","gunluk","mgL","chlorine_kg_per_day"],"rows":[["A","5000","0.8","4.0000"],["B","1234.5","2.5","3.0863"],["C","0","3","0.0000"]]}}}
```

Örnek 3 (satırsız tablo): Örnek 1'in alanları ve `{"table":{"columns":["nokta","q","doz"],"rows":[]},...}` → `{"ok":true,"result":{"table":{"columns":["nokta","q","doz","chlorine_kg_per_day","product_l_per_h"],"rows":[]}}}`.

Örnek 4 (geçersiz): Örnek 1'de yalnız `product_percent` verilip `product_density` verilmezse (ya da tersi); `"product_percent":"0"` ya da `"100.01"` ise; `"product_density":"0"` ya da `1.2` (JSON sayısı) ise; `"flow_unit":"m3/day"` ya da `"M3/h"` ise; bir `doz` hücresi `"-0.5"` ya da `""` ise; `"dose_column":"q"` ise (aynı sütun iki kez); `"decimals":9` ise; ya da tabloda `chlorine_kg_per_day` adlı bir sütun varsa çıktı `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2.
