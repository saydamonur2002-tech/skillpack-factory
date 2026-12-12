# takt-time-calc 0.1.0 sözleşmesi

Görev: her satırda net çalışma süresini talebe bölerek takt süresini (adet başına süre) hesaplar ve tek yeni sütun olarak en sona ekler. Kaynak: yalın üretim takt tanımı, takt = net kullanılabilir süre / müşteri talebi.

Girdi: `{"table": ortak tablo, "available_time_column": ad, "demand_column": ad, "output_column": ad, "decimals": 0–8 tam sayı}`; başka alan yok; iki girdi sütunu farklıdır.

- Net süre, molalar ve planlı duruşlar düşülmüş süredir; beceri düşme yapmaz. Birim girdideki birimdir (saniye verilirse sonuç saniye/adet); birim dönüşümü yoktur.
- Net süre ondalık metin ve > 0. Talep ondalık metin, tam sayı değerli (`10.0` tam sayıdır ve 10 sayılır, `10.5` geçersiz) ve > 0.
- takt = net süre / talep kesin hesaplanır, `decimals` kesir basamağına `half_up` ile yuvarlanır (tam yarıda sıfırdan uzağa: `2.125`→`2.13`) ve her zaman tam `decimals` kesir basamağıyla yazılır (`decimals` 0 ise nokta yazılmaz; `27000`/`450`, `decimals` 2 → `60.00`).
- `decimals` JSON tam sayısıdır (`2.0`, `"2"`, `true` geçersiz) ve satır olmasa da doğrulanır.
- Satırsız tablo: yalnız sütun adı eklenir.
- Ondalık metin deseni `^-?[0-9]{1,32}(\.[0-9]{1,8})?$` (nokta ayraç; `-0` sıfırdır ve çıkışta `-0` yazılmaz).
- Her satır başlık genişliğindedir; adı geçen sütunlar tabloda vardır; `output_column` tabloda yoktur.
- Kurala uymayan tek bir hücre bütün girdiyi INVALID_INPUT yapar.
- Hata: şemaya ya da bu koşullara uymayan girdi `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2.
