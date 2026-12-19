# email-syntax-check 0.1.0 sözleşmesi

Görev: bir e-posta adresinin yazımını denetler ve geçersizse ilk bozuk kuralı söyler. Kaynak: RFC 5322 §3.2.3 dot-atom ve RFC 1035 alan adı etiketlerinin ASCII alt kümesi, RFC 5321 §4.5.3.1 uzunluk sınırları (text-extract-emails ile aynı kural); özgün uygulama. Adresin var olup olmadığı denetlenmez.

Girdi: `{"email": metin}`; zorunlu, en çok 1000 karakter.

Denetim sırası (ilk tutmayan kural `reason` olur):
1. `""` → `empty`.
2. `@` hiç yoksa `no_at`, birden çoksa `multiple_at`. Yerel kısım `@` öncesi, alan kısmı sonrasıdır.
3. Adresin tamamı 254 karakteri aşıyorsa `too_long`.
4. Yerel kısım boşsa `local_empty`; 64 karakteri aşıyorsa `local_too_long`; `A+(\.A+)*` kalıbına (A = `[A-Za-z0-9!#$%&'*+/=?^_`{|}~-]`) tam uymuyorsa `local_invalid`.
5. Alan kısmı boşsa `domain_empty`. Alan `.` ile etiketlere bölünür; bir etiket `[A-Za-z0-9]([A-Za-z0-9-]{0,61}[A-Za-z0-9])?` kalıbına tam uymuyorsa ya da etiket sayısı 2’den azsa `domain_invalid`.
6. Son etiket `[A-Za-z]{2,63}` değilse `tld_invalid`.
7. Hepsi tutuyorsa `ok`.

- Çıktı: `{"ok":true,"result":{"valid": mantıksal,"reason": kod}}`; `valid` yalnız `ok` için doğrudur.

- Kurala uymayan tek bir alan bütün girdiyi INVALID_INPUT yapar; kısmi sonuç yoktur. Başka alan yok.
- Hata: `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2. JSON düzeyindeki hatalar (bozuk JSON, yinelenen anahtar, 65.536 bayt sınırı) standart §5.2’ye göredir.
- Belirlenimlilik: aynı girdi her işletim sisteminde bayt bayt aynı çıktıyı verir; yerel ayar, saat, ortam ve rastgelelik kullanılmaz.

## Elle hesaplanmış örnek

`{"email":"ali.veli@ornek.com.tr"}` → `{"valid":true,"reason":"ok"}`.
`{"email":"a..b@ornek.com"}` → `{"valid":false,"reason":"local_invalid"}`; `{"email":"a@ornek"}` → `domain_invalid`; `{"email":"a@ornek.c0m"}` → `tld_invalid`; `{"email":"a@b@c.com"}` → `multiple_at`.

Geçersiz girdi: `email` metin değil (`5`); fazla alan → INVALID_INPUT, çıkış 2.
