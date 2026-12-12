# temperature-excursion-duration 0.1.0 sözleşmesi

Görev: zaman sıralı ölçümlerde, grup başına eşik dışına çıkma olayı sayısını ve eşik dışında geçen toplam dakikayı hesaplar.

Girdi: `{"table": ortak tablo, "group_column": ad, "time_column": ad, "value_column": ad, "lower": ondalık metin, "upper": ondalık metin, "count_column": ad, "minutes_column": ad}`; `lower` ve `upper`'dan en az biri bulunur; başka alan yok.

- Zaman biçimi `YYYY-MM-DD HH:MM` (takvimde var olan gün, proleptik Gregoryen; saat 00–23, dakika 00–59). Değerler ondalık metin.
- Eşik dışı: değer < `lower` ya da değer > `upper` (eşikler dahil değil, eşitlik eşik içidir). İkisi de verilmişse `lower` ≤ `upper`.
- Bir grubun satırları tablodaki sırayla zamanca kesin artan olmalıdır (eşit ya da geri giden zaman → geçersiz); gruplar araya karışabilir.
- Süre: grubun her ölçümü bir sonraki ölçüme kadar geçerli sayılır; eşik dışı bir ölçümden sonraki ölçüme kadar geçen dakikalar toplanır. Grubun son ölçümü süreye 0 katar.
- Olay sayısı: grubun ardışık eşik dışı ölçüm dizilerinin sayısı (son ölçümde başlayan dizi de 1 olaydır).
- Çıkış sütunları: `group_column`, `count_column`, `minutes_column`; gruplar ilk görüldükleri sırayla; sayılar ondalıksız tam sayı metni. Satırsız tablo: satırsız sonuç.
- Ondalık metin deseni `^-?[0-9]{1,32}(\.[0-9]{1,8})?$` (nokta ayraç; `-0` sıfırdır).
- Her satır başlık genişliğindedir; adı geçen sütunlar tabloda vardır, yeni yazılacak sütunlar tabloda yoktur ve birbirinden farklıdır.
- Kurala uymayan tek bir hücre bütün girdiyi INVALID_INPUT yapar.
- Hata: şemaya ya da bu koşullara uymayan girdi `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2.
