# allergen-matrix 0.1.0 sözleşmesi

Görev: ürün–alerjen satırlarından ürün × alerjen işaret tablosu çıkarır.

Girdi: `{"table": ortak tablo, "product_column": ad, "allergen_column": ad}`; başka alan yok; iki ad farklıdır.

- Bir satır = bir üründe bulunan bir alerjen. Alerjen hücresi boş (`""`) ise o satır yalnız ürünü listeye ekler, alerjen eklemez.
- Çıkış sütunları: `product_column`, ardından boş olmayan farklı alerjen adları Unicode kod noktası sırasıyla. Bir alerjen adı `product_column` ile aynıysa girdi geçersizdir.
- Çıkış satırları: her farklı ürün bir kez, ilk görüldüğü sırayla. Hücre, ürün o alerjeni içeriyorsa `X`, içermiyorsa `""`. Ürün ve alerjen eşitliği birebir dizgi eşitliğidir; tekrar eden çiftler bir kez sayılır.
- Satırsız tablo: yalnız `product_column` sütunlu satırsız sonuç.
- Ondalık metin deseni `^-?[0-9]{1,32}(\.[0-9]{1,8})?$` (nokta ayraç; `-0` sıfırdır).
- Her satır başlık genişliğindedir; adı geçen sütunlar tabloda vardır, yeni yazılacak sütunlar tabloda yoktur ve birbirinden farklıdır.
- Kurala uymayan tek bir hücre bütün girdiyi INVALID_INPUT yapar.
- Hata: şemaya ya da bu koşullara uymayan girdi `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2.
