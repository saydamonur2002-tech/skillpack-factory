# text-extract-emails 0.1.0 sözleşmesi

Görev: metindeki e-posta adreslerini bulur ve ortak tablo olarak verir. Kaynak: RFC 5322 §3.2.3 dot-atom ve RFC 1035 alan adı etiketlerinin ASCII alt kümesi, RFC 5321 §4.5.3.1 uzunluk sınırları; özgün uygulama. Adresin varlığı ya da teslim edilebilirliği denetlenmez.

Girdi: `{"text": metin}`; tek alan, zorunlu, boş olabilir.

- Kalıp (Python `re`, harf duyarlı, soldan sağa, örtüşmesiz; `re.finditer`): A = `[A-Za-z0-9!#$%&'*+/=?^_`{|}~-]` olmak üzere
  `(?<![A-Za-z0-9!#$%&'*+/=?^_`{|}~.-])A+(?:\.A+)*@(?:[A-Za-z0-9](?:[A-Za-z0-9-]{0,61}[A-Za-z0-9])?\.)+[A-Za-z]{2,63}(?![A-Za-z0-9-])(?!\.[A-Za-z0-9])`.
- Eşleşmenin `@` öncesi 64 karakteri ya da tamamı 254 karakteri aşıyorsa o eşleşme yazılmaz (tarama ondan sonra sürer).
- ASCII dışı karakter adresin parçası olamaz. Adres olduğu gibi yazılır (küçük harfe çevrilmez). Cümle sonundaki nokta adrese girmez (`a@b.com.` → `a@b.com`).
- Çıktı: `{"ok":true,"result":{"table":{"columns":["email","start"],"rows":[[adres, start], ...]}}}`.
- `start`: bulgunun metindeki ilk karakterinin 0’dan sayılan Unicode kod noktası konumu, ondalık metin (`"0"`, `"17"`). Satırlar metindeki sırayla yazılır; aynı değer birden çok kez geçerse her biri ayrı satırdır.

- Kurala uymayan tek bir alan bütün girdiyi INVALID_INPUT yapar. Başka alan yok. Bulgu yoksa tablo satırsızdır (hata değildir).
- Hata: `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2. JSON düzeyindeki hatalar (bozuk JSON, yinelenen anahtar, 65.536 bayt sınırı) standart §5.2’ye göredir.
- Belirlenimlilik: aynı girdi her işletim sisteminde bayt bayt aynı çıktıyı verir; yerel ayar, saat ve ortam kullanılmaz.

## Elle hesaplanmış örnek

`{"text":"Yaz: ali.veli@ornek.com.tr, (destek@x.io). kotu@ornek ve a..b@c.com"}` → `ali.veli@ornek.com.tr` 5’te; `destek@x.io` 29’da; `kotu@ornek` alan adında nokta olmadığı için yok; `a..b@c.com` içinde ardışık nokta var, ama `b@c.com` öncesinde `.` olduğundan o da yok →
`{"table":{"columns":["email","start"],"rows":[["ali.veli@ornek.com.tr","5"],["destek@x.io","29"]]}}`.

Geçersiz: `text` metin değil (`5`); `text` alanı yok → INVALID_INPUT, çıkış 2.
