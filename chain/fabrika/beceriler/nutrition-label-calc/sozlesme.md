# nutrition-label-calc 0.1.0 sözleşmesi

Görev: reçete satırlarından (ürün, bileşen miktarı gram, bileşenin 100 g'daki besin değerleri) her ürünün 100 g'daki besin değerlerini hesaplar.

Girdi: `{"table": ortak tablo, "product_column": ad, "amount_column": ad, "nutrient_columns": [ad, ...]}`; başka alan yok. `nutrient_columns` en az 1 ad, tekrar yok; ürün ve miktar sütunlarıyla çakışmaz.

- Bir satır = bir üründe bir bileşen. Miktar ve besin değerleri ondalık metin ve ≥ 0.
- Ürün başına: toplam = Σ miktar; her besin için değer = Σ(miktar × besin) / toplam (100 g ürün başına). Toplam 0 olan ürün girdiyi geçersiz yapar.
- Çıkış sütunları: `product_column`, `amount_column` (ürünün toplam miktarı), ardından `nutrient_columns` verilen sırayla. Diğer sütunlar düşer. Ürünler ilk görüldükleri sırayla; ürün eşitliği birebir dizgi eşitliğidir.
- Toplam miktar kesin yazılır, kesir basamağı o ürünün miktar hücrelerindeki en uzun kesir basamağıdır. Besin değerleri kesin hesaplanır, 2 kesir basamağına `half_up`: tam yarıda sıfırdan uzağa yuvarlama ile yuvarlanır ve her zaman 2 kesir basamağıyla yazılır. Mevzuattaki etiket yuvarlama kuralları bu becerinin işi değildir.
- Satırsız tablo: satırsız sonuç.
- Ondalık metin deseni `^-?[0-9]{1,32}(\.[0-9]{1,8})?$` (nokta ayraç; `-0` sıfırdır).
- Her satır başlık genişliğindedir; adı geçen sütunlar tabloda vardır, yeni yazılacak sütunlar tabloda yoktur ve birbirinden farklıdır.
- Kurala uymayan tek bir hücre bütün girdiyi INVALID_INPUT yapar.
- Hata: şemaya ya da bu koşullara uymayan girdi `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2.
