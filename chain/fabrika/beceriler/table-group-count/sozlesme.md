# table-group-count 0.1.0 sözleşmesi

Görev: ortak tablonun satırlarını anahtar sütunlara göre gruplar ve her grubun satır sayısını yazar.

Girdi: `{"table": ortak tablo, "keys": [ad, ...], "output_column": ad}`; başka alan yok. `keys` en az 1 ad, tekrar yok; `output_column` anahtarlardan biri değildir.

- Çıkış sütunları: `keys` verilen sırayla, ardından `output_column`. Diğer sütunlar düşer.
- Gruplar anahtar hücrelerinin birebir dizgi eşitliğiyle belirlenir; gruplar ilk görüldükleri sırayla gelir.
- Sayı ondalıksız tam sayı metnidir (`3`). Satırsız tablo: satırsız sonuç.
- Ondalık metin deseni `^-?[0-9]{1,32}(\.[0-9]{1,8})?$` (nokta ayraç; `-0` sıfırdır).
- Her satır başlık genişliğindedir; adı geçen sütunlar tabloda vardır, yeni yazılacak sütun tabloda yoktur.
- Kurala uymayan tek bir hücre bütün girdiyi INVALID_INPUT yapar.
- Hata: şemaya ya da bu koşullara uymayan girdi `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2.
