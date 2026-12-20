# extractive-summary 0.1.0 sözleşmesi

Görev: metinden en yüksek puanlı cümleleri seçerek çıkarımsal özet verir; metni yeniden yazmaz. Kaynak: H. P. Luhn (1958) "The Automatic Creation of Literature Abstracts" sözcük sıklığı yöntemi; cümle bölme sentence-split sözleşmesiyle aynı; özgün uygulama.

Girdi: `{"text": metin, "language": "tr"|"en", "count": 1–20 tam sayı}`; hepsi zorunlu.

Cümle bölme (sentence-split ile aynı):
- Boşluk karakteri: Python 3.12 `str.isspace()` kümesi. Satır sonu LF, CRLF, CR.
- Bitiş işaretleri `.`, `!`, `?`, `…`. Bir bitiş işaretleri dizisi (art arda bir ya da daha çok) ve hemen ardından gelen kapanış karakterleri (`"`, `'`, `)`, `]`, `»`, `”`, `’`) bir aday sınırdır; aday sınırın hemen ardından boşluk karakteri ya da metin sonu gelmelidir.
- Dizide `!`, `?` ya da `…` varsa sınır kesindir. Dizi yalnız `.`’lardan oluşuyorsa: (a) noktadan hemen önceki sözcük (boşluk karakteri olmayan en uzun dizi, baştaki açılış karakterleri `"'([«“‘` atılmış) dilin kısaltma listesindeyse (harf duyarlı, noktasız yazım) ya da tek bir harfse (Unicode L) sınır yoktur; (b) değilse, sınırdan sonraki ilk boşluk olmayan karakter küçük harfse (Unicode Ll) sınır yoktur; (c) öteki durumlarda (metin sonu dahil) sınır vardır.
- Kısaltmalar — tr: `Dr Prof Doç Av Bkz vb vs Sn Yrd Alb No Tel örn St Cad Sok Mah`; en: `Mr Mrs Ms Dr Prof Sr Jr St vs etc e.g i.e No Inc Ltd Co Mt`. Kısaltma hiçbir zaman cümle bitirmez.
- Ayrıca bir boşluk dizisi içinde iki ya da daha çok satır sonu varsa (paragraf arası) orada her zaman sınır vardır.
- Cümle: iki sınır arasındaki metin, baştaki ve sondaki boşluk karakterleri atılmış; içteki boşluklar (satır sonları dahil) korunur. Boş kalan cümle yazılmaz. `start`: cümlenin ilk karakterinin 0’dan kod noktası konumu.

- Sözcükleme: metin, Unicode 15.0.0 genel kategorisi L (harf) ya da N (rakam/sayı) olan karakterlerin en uzun kesintisiz dizilerine bölünür; her sözcüğe Python 3.12 `str.casefold()` uygulanır (yerel ayara bağlı değil).
- Durak sözcükleri — tr: `ve veya ile bir bu şu o da de ki için gibi çok daha en ama ancak mi mı mu mü ne her ya olarak olan sonra kadar`; en: `a an the and or of to in on for with is are was were be it this that as at by from but not`. Bu sözcükler sayıma girmez.
- Sıklık: durak dışı her sözcüğün bütün metindeki geçiş sayısı. Cümle puanı: cümledeki durak dışı sözcüklerin sıklıkları toplamı ÷ cümledeki durak dışı sözcük sayısı (kesin kesir); hiç yoksa 0.
- Seçim: puana göre büyükten küçüğe, eşitlikte metinde önce gelen; ilk `count` cümle (cümle sayısı azsa hepsi). Seçilenler metin sırasıyla yazılır.
- Çıktı: `{"ok":true,"result":{"summary": seçilen cümleler tek U+0020 ile birleşik,"selected":[cümle sırası (0’dan), ...]}}`.

- Kurala uymayan tek bir alan bütün girdiyi INVALID_INPUT yapar; kısmi sonuç yoktur. Başka alan yok.
- Hata: `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2. JSON düzeyindeki hatalar (bozuk JSON, yinelenen anahtar, 65.536 bayt sınırı) standart §5.2’ye göredir.
- Belirlenimlilik: aynı girdi her işletim sisteminde bayt bayt aynı çıktıyı verir; yerel ayar, saat, ortam ve rastgelelik kullanılmaz.

## Elle hesaplanmış örnek

`{"text":"Kedi süt içti. Kedi uyudu. Hava güzel.","language":"tr","count":1}` → sıklıklar kedi 2, süt 1, içti 1, uyudu 1, hava 1, güzel 1; puanlar (2+1+1)/3 = 4/3, (2+1)/2 = 3/2, (1+1)/2 = 1 → en yüksek 2. cümle →
`{"summary":"Kedi uyudu.","selected":[1]}`.

Geçersiz: `count` 0 ya da 21; `language` eksik → INVALID_INPUT, çıkış 2.
