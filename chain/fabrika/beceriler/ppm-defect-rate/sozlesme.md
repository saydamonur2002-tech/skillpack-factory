# ppm-defect-rate 0.1.0 sözleşmesi

Görev: ortak tablonun her satırı için milyonda hatalı parça oranını (PPM) hesaplar ve tek yeni sütun olarak en sona ekler.

Girdi: `{"table": ortak tablo, "inspected_column": ad, "defect_column": ad, "output_column": ad}`; başka alan yok.

- PPM = hatalı_adet / muayene_adet × 1 000 000, kesin kesirle hesaplanır, 2 kesir basamağına yarım yukarı yuvarlanır, her zaman 2 kesir basamağıyla yazılır (`1234.57`, `0.00`, `1000000.00`).
- Adetler ondalık metin desenine uyar (`^-?[0-9]{1,32}(\.[0-9]{1,8})?$`) ve tam sayıdır (`10.0` tam sayıdır, `10.5` değildir).
- Koşullar: muayene > 0; 0 ≤ hatalı ≤ muayene. Bir satır uymazsa bütün girdi INVALID_INPUT.
- Kullanılan sütunlar tabloda var; `output_column` tabloda yok. Satırsız tablo: yalnız sütun adı eklenir.
- Hata: şemaya ya da bu koşullara uymayan girdi `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2.
