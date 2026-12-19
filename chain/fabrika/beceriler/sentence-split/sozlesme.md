# sentence-split 0.1.0 sözleşmesi

Görev: metni cümlelere böler. Kaynak: noktalama ve kısaltma listesine dayalı kural tabanlı cümle bölme (Grefenstette ve Tapanainen 1994 türü); özgün uygulama. Kısaltma listeleri aşağıda sabittir.

Girdi: `{"text": metin, "language": "tr"|"en"}`; ikisi zorunlu.

- Boşluk karakteri: Python 3.12 `str.isspace()` kümesi. Satır sonu LF, CRLF, CR.
- Bitiş işaretleri `.`, `!`, `?`, `…`. Bir bitiş işaretleri dizisi (art arda bir ya da daha çok) ve hemen ardından gelen kapanış karakterleri (`"`, `'`, `)`, `]`, `»`, `”`, `’`) bir aday sınırdır; aday sınırın hemen ardından boşluk karakteri ya da metin sonu gelmelidir.
- Dizide `!`, `?` ya da `…` varsa sınır kesindir. Dizi yalnız `.`’lardan oluşuyorsa: (a) noktadan hemen önceki sözcük (boşluk karakteri olmayan en uzun dizi, baştaki açılış karakterleri `"'([«“‘` atılmış) dilin kısaltma listesindeyse (harf duyarlı, noktasız yazım) ya da tek bir harfse (Unicode L) sınır yoktur; (b) değilse, sınırdan sonraki ilk boşluk olmayan karakter küçük harfse (Unicode Ll) sınır yoktur; (c) öteki durumlarda (metin sonu dahil) sınır vardır.
- Kısaltmalar — tr: `Dr Prof Doç Av Bkz vb vs Sn Yrd Alb No Tel örn St Cad Sok Mah`; en: `Mr Mrs Ms Dr Prof Sr Jr St vs etc e.g i.e No Inc Ltd Co Mt`. Kısaltma hiçbir zaman cümle bitirmez.
- Ayrıca bir boşluk dizisi içinde iki ya da daha çok satır sonu varsa (paragraf arası) orada her zaman sınır vardır.
- Cümle: iki sınır arasındaki metin, baştaki ve sondaki boşluk karakterleri atılmış; içteki boşluklar (satır sonları dahil) korunur. Boş kalan cümle yazılmaz. `start`: cümlenin ilk karakterinin 0’dan kod noktası konumu.
- Çıktı: `{"ok":true,"result":{"sentences":[{"text": metin,"start": n}, ...]}}`.

- Kurala uymayan tek bir alan bütün girdiyi INVALID_INPUT yapar; kısmi sonuç yoktur. Başka alan yok.
- Hata: `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2. JSON düzeyindeki hatalar (bozuk JSON, yinelenen anahtar, 65.536 bayt sınırı) standart §5.2’ye göredir.
- Belirlenimlilik: aynı girdi her işletim sisteminde bayt bayt aynı çıktıyı verir; yerel ayar, saat, ortam ve rastgelelik kullanılmaz.

## Elle hesaplanmış örnek

`{"text":"Dr. Ayşe geldi. Toplantı 3.5 saat sürdü! Sonra ne oldu? bilmiyorum.","language":"tr"}` →
`Dr.` kısaltma; `geldi.` ardından büyük harf: sınır; `3.5` ardında boşluk yok; `!` kesin; `?` kesin; `bilmiyorum.` metin sonu →
`{"sentences":[{"text":"Dr. Ayşe geldi.","start":0},{"text":"Toplantı 3.5 saat sürdü!","start":16},{"text":"Sonra ne oldu?","start":41},{"text":"bilmiyorum.","start":56}]}`.

Geçersiz: `language` `"de"`; `text` sayı → INVALID_INPUT, çıkış 2.
