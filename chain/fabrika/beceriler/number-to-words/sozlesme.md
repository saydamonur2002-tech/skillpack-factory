# number-to-words 0.1.0 sözleşmesi

Görev: tam sayıyı Türkçe ya da İngilizce yazıyla yazar. Kaynak: Türk Dil Kurumu yazım kuralları (sayıların yazılışı, ayrı yazım; "bir bin" denmez) ve İngilizce kısa ölçek (short scale) sayı adları; özgün uygulama.

Girdi: `{"number": metin, "language": "tr"|"en"}`; ikisi zorunlu.

- `number`: `0` ya da `-?[1-9][0-9]{0,20}` (en çok 21 basamak; `-0` ve baştaki sıfır geçersiz).
- Türkçe: birler `bir iki üç dört beş altı yedi sekiz dokuz`, onlar `on yirmi otuz kırk elli altmış yetmiş seksen doksan`, `yüz`, ölçekler `bin milyon milyar trilyon katrilyon kentilyon` (10³…10¹⁸). Üçlük grup: yüzler (1 için yalnız `yüz`), onlar, birler. Binler grubu 1 ise yalnız `bin` yazılır (1200 → `bin iki yüz`, `bir bin iki yüz` değil); öteki ölçeklerde `bir` yazılır (`bir milyon`). Sözcükler tek U+0020 ile ayrılır; sıfır olan gruplar yazılmaz. 0 → `sıfır`; eksi → `eksi ` öneki.
- İngilizce: `one … nine`, `ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen`, `twenty thirty forty fifty sixty seventy eighty ninety`, onlar ve birler kısa çizgiyle (`forty-two`), `hundred`, ölçekler `thousand million billion trillion quadrillion quintillion`; `and` kullanılmaz; her grup `one hundred twenty-three` biçiminde. 0 → `zero`; eksi → `minus `.
- Çıktı: `{"ok":true,"result":{"words": metin}}`.

- Kurala uymayan tek bir alan bütün girdiyi INVALID_INPUT yapar; kısmi sonuç yoktur. Başka alan yok.
- Hata: `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2. JSON düzeyindeki hatalar (bozuk JSON, yinelenen anahtar, 65.536 bayt sınırı) standart §5.2’ye göredir.
- Belirlenimlilik: aynı girdi her işletim sisteminde bayt bayt aynı çıktıyı verir; yerel ayar, saat, ortam ve rastgelelik kullanılmaz.

## Elle hesaplanmış örnek

`{"number":"1001250","language":"tr"}` → 1 milyon, 1 bin, 250 → `{"words":"bir milyon bin iki yüz elli"}`.
`{"number":"-1001250","language":"en"}` → `{"words":"minus one million one thousand two hundred fifty"}`.
`{"number":"1000","language":"tr"}` → `bin`; `{"number":"100","language":"tr"}` → `yüz`.

Geçersiz: `007`; `-0`; `1.5`; 22 basamak; `language` `"de"` → INVALID_INPUT, çıkış 2.
