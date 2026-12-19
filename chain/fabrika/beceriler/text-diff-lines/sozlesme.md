# text-diff-lines 0.1.0 sözleşmesi

Görev: iki metni satır satır karşılaştırır, en uzun ortak alt dizi (LCS) üzerinden en kısa düzenleme dizisini verir. Kaynak: Wagner ve Fischer (1974) / Hirschberg (1975) LCS tanımı; özgün uygulama.

Girdi: `{"old": metin, "new": metin}`; ikisi zorunlu.

- Satır bölme: satır sonu LF, CRLF ya da CR’dir (CRLF tek satır sonu, LF+CR iki). Satır sonu satıra dahil değildir. Metin bir satır sonuyla bitiyorsa ondan sonra boş satır başlamaz: `""` 0 satır, `"a"` 1, `"a\n"` 1, `"a\nb"` 2, `"\n"` 1 (boş satır), `"\n\n"` 2.
- Her taraf en çok 2000 satır; fazlası INVALID_INPUT. Satırlar birebir karşılaştırılır (harf duyarlı, kırpmasız, normalleştirmesiz). Satır sonunun türü karşılaştırmaya girmez: `"a\r\n"` ile `"a\n"` ve `"a"` aynı tek satırdır.
- Tanım: o = eski satırlar (m tane), y = yeni satırlar (n tane). L[i][j] = o[i:] ile y[j:] arasındaki LCS uzunluğu (L[m][j] = L[i][n] = 0).
- Yürüyüş (i = j = 0’dan): ikisi de bitmediyse ve o[i] = y[j] ise `equal` (i, j bir artar); değilse L[i+1][j] ≥ L[i][j+1] ise `delete` o[i] (i artar), yoksa `insert` y[j] (j artar). Eski bitince kalan yeniler `insert`, yeni bitince kalan eskiler `delete`. Eşitlikte silme eklemeden önce gelir.
- Çıktı: `{"ok":true,"result":{"ops":[{"op":"equal"|"delete"|"insert","line": metin}, ...],"unchanged":n,"removed":n,"added":n}}`; sayılar işlem türlerinin adedidir.

- Kurala uymayan tek bir alan bütün girdiyi INVALID_INPUT yapar; kısmi sonuç yoktur. Başka alan yok.
- Hata: `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2. JSON düzeyindeki hatalar (bozuk JSON, yinelenen anahtar, 65.536 bayt sınırı) standart §5.2’ye göredir.
- Belirlenimlilik: aynı girdi her işletim sisteminde bayt bayt aynı çıktıyı verir; yerel ayar, saat ve ortam kullanılmaz. Unicode işlemleri işçi ortamının Python 3.12 sürümüne (Unicode 15.0.0) göredir.

## Elle hesaplanmış örnek

`{"old":"a\nb\nc\n","new":"a\nc\nd\n"}`: o=[a,b,c], y=[a,c,d]. a=a equal; b≠c, L[2][1]=1 ≥ L[1][2]=0 → delete b; c=c equal; eski bitti → insert d.
→ `{"ops":[{"op":"equal","line":"a"},{"op":"delete","line":"b"},{"op":"equal","line":"c"},{"op":"insert","line":"d"}],"unchanged":2,"removed":1,"added":1}`.
`{"old":"x","new":"y"}` → delete x, insert y.

Geçersiz: `new` alanı yok; `old` `null`; 2001 satırlı taraf → INVALID_INPUT, çıkış 2.
