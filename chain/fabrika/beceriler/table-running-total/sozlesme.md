# table-running-total 0.1.0 sözleşmesi

Görev: `value_column` değerlerinin satır sırasıyla birikimli toplamını `output_column` adıyla tablonun sonuna ekler; `group_column` verilirse toplam her grupta ayrı birikir. Diğer sütunlar ve satır sırası değişmez.

Girdi: `{"table": ortak tablo, "value_column": ad, "output_column": ad, "group_column": ad}`; `group_column` isteğe bağlıdır; başka alan yok; `group_column` `value_column` ile aynı olamaz.

- Bir satırın sonucu: aynı seriden (grup yoksa bütün tablo; varsa aynı grup hücresi, birebir dizgi eşitliği) o satıra kadar, o satır dahil, gelen bütün değerlerin kesin toplamı. Gruplar araya karışabilir; her grup kendi ilk satırında sıfırdan başlar. Sıralama yapılmaz.
- Negatif değerler kabul edilir; yuvarlama yoktur.
- Yazım: toplam, o satıra kadar toplanan aynı seri hücrelerinin (o satır dahil) yazılı kesir basamağı sayısının en büyüğü kadar kesir basamağıyla yazılır (`1.5`, `2` → `1.5`, `3.5`; `2`, `1.25`, `1` → `2`, `3.25`, `4.25`). Negatif sıfır yazılmaz (`1.0`, `-1.0` → `1.0`, `0.0`).
- Bir ara toplam 32 tam basamağı aşarsa girdi geçersizdir.
- Satırsız tablo: yalnız sütun adı eklenir.
- Ondalık metin deseni `^-?[0-9]{1,32}(\.[0-9]{1,8})?$` (nokta ayraç; `-0` sıfırdır ve çıkışta `-0` yazılmaz).
- Her satır başlık genişliğindedir; adı geçen sütunlar tabloda vardır; `output_column` tabloda yoktur.
- Kurala uymayan tek bir hücre bütün girdiyi INVALID_INPUT yapar.
- Hata: şemaya ya da bu koşullara uymayan girdi `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2.
