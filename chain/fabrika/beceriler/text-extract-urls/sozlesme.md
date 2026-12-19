# text-extract-urls 0.1.0 sözleşmesi

Görev: metindeki `http` ve `https` adreslerini bulur ve ortak tablo olarak verir. Kaynak: RFC 3986 karakter kümesi; özgün uygulama. Adres açılmaz, varlığı denetlenmez.

Girdi: `{"text": metin}`; tek alan, zorunlu, boş olabilir.

- Aday kalıbı (Python `re`, soldan sağa, örtüşmesiz): `(?<![A-Za-z0-9+.-])[Hh][Tt][Tt][Pp][Ss]?://[A-Za-z0-9._~:/?#\[\]@!$&'()*+,;=%-]+`. ASCII dışı karakter, boşluk karakterleri, `<`, `>`, `"`, `{`, `}`, `|`, ters eğik çizgi, `^` ve ters tırnak (U+0060) adresi bitirir.
- Sondan kırpma (adaydan, tekrar tekrar): son karakter `.`, `,`, `;`, `:`, `!`, `?`, `'` ya da `*` ise silinir; `)` ise ve adaydaki `)` sayısı `(` sayısından çoksa silinir; `]` ise ve `]` sayısı `[` sayısından çoksa silinir; değilse kırpma biter.
- Kırpmadan sonra `://` ile ilk `/`, `?` ya da `#` (yoksa sonu) arasındaki kısım (yetki kısmı) boşsa aday yazılmaz.
- Adres olduğu gibi yazılır (şema büyük/küçük harfi korunur, yüzde kodları çözülmez).
- Çıktı: `{"ok":true,"result":{"table":{"columns":["url","start"],"rows":[[adres, start], ...]}}}`.
- `start`: bulgunun metindeki ilk karakterinin 0’dan sayılan Unicode kod noktası konumu, ondalık metin (`"0"`, `"17"`). Satırlar metindeki sırayla yazılır; aynı değer birden çok kez geçerse her biri ayrı satırdır.

- Kurala uymayan tek bir alan bütün girdiyi INVALID_INPUT yapar. Başka alan yok. Bulgu yoksa tablo satırsızdır (hata değildir).
- Hata: `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2. JSON düzeyindeki hatalar (bozuk JSON, yinelenen anahtar, 65.536 bayt sınırı) standart §5.2’ye göredir.
- Belirlenimlilik: aynı girdi her işletim sisteminde bayt bayt aynı çıktıyı verir; yerel ayar, saat ve ortam kullanılmaz.

## Elle hesaplanmış örnek

`{"text":"Bak: https://ornek.com/a_(b)?x=1. Ve (http://x.io/yol), ftp://y.z, https:///bos"}` → `https://ornek.com/a_(b)?x=1` 5’te (sondaki `.` kırpıldı, parantezler dengeli); `http://x.io/yol` 38’de (sondaki `)` fazla olduğu için kırpıldı); `ftp` şeması yok; `https:///bos` yetki kısmı boş →
`{"table":{"columns":["url","start"],"rows":[["https://ornek.com/a_(b)?x=1","5"],["http://x.io/yol","38"]]}}`.

Geçersiz: `text` metin değil (`null`); fazla alan → INVALID_INPUT, çıkış 2.
