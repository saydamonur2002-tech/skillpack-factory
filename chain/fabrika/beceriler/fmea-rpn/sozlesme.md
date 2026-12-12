# fmea-rpn 0.1.0 sözleşmesi

Görev: her satırda şiddet (S), olasılık (O) ve saptanabilirlik (D) puanlarından risk öncelik sayısını RPN = S × O × D hesaplar ve tek yeni sütun olarak en sona ekler. Kaynak: AIAG FMEA el kitabı 4. baskı RPN tanımı; AIAG-VDA 2019 Eylem Önceliği (AP) tablosu kapsam dışıdır.

Girdi: `{"table": ortak tablo, "severity_column": ad, "occurrence_column": ad, "detection_column": ad, "output_column": ad}`; başka alan yok; üç puan sütunu birbirinden farklıdır.

- Puan 1–10 arası tam sayıdır (1 ve 10 dahil), desen `^(10|[1-9])$`. `0`, `11`, `07`, `7.0`, `-1`, `+7` ve boş hücre geçersizdir: genel ondalık desenine uysa da `7.0` bu becerede kabul edilmez.
- RPN tam çarpımdır, 1–1000 arası, ondalıksız tam sayı metni olarak yazılır (`252`); ondalık metin desenine (`^-?[0-9]{1,32}(\.[0-9]{1,8})?$`) uyar, `-0` olmaz.
- Sıralama yapılmaz; satır sırası korunur (sıralama table-sort-rows'un işidir).
- Satırsız tablo: yalnız sütun adı eklenir.
- Her satır başlık genişliğindedir; adı geçen sütunlar tabloda vardır; `output_column` tabloda yoktur.
- Kurala uymayan tek bir hücre bütün girdiyi INVALID_INPUT yapar.
- Hata: şemaya ya da bu koşullara uymayan girdi `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2.
