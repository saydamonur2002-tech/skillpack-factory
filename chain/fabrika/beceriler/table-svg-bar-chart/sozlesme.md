# table-svg-bar-chart 0.1.0 sözleşmesi

Görev: ortak tablonun bir etiket ve bir değer sütunundan sütun grafiği (SVG) çizer. Kaynak: W3C SVG 1.1 (rect, line, text öğeleri); özgün uygulama; yerleşim kuralları aşağıda sabittir.

Girdi: `{"table": ortak tablo, "label_column": ad, "value_column": ad, "title": metin, "width": tam sayı, "height": tam sayı}`; hepsi zorunlu. İki ad tabloda bulunur ve farklıdır. Değerler 0 ya da pozitif olmalıdır (eksi değer geçersiz).

- Sayı yazımı (bütün koordinat ve uzunluklar): değer kesin kesirle hesaplanır, 2 ondalık basamağa yarım yukarı yuvarlanır (⌊x·100 + ½⌋ / 100), kesirli kısmın sondaki sıfırları ve gereksiz nokta atılır, `-0` → `0` (ör. `12.5`, `40`, `33.33`).
- Metin kaçışı: `&` → `&amp;`, `<` → `&lt;`, `>` → `&gt;`, `"` → `&quot;`.
- Değer sütunu hücreleri `-?[0-9]{1,15}(\.[0-9]{1,8})?` ondalık metnidir; etiket sütunu herhangi bir metindir. Satır sayısı 1–200. `width` 200–2000, `height` 150–2000 tam sayı; `title` 0–200 karakter.
- Çizim alanı: sol 60, sağ 20, üst 40, alt 50 boşluk; L = 60, T = 40, PW = width − 80, PH = height − 90.
- Çıktı metni satırlardan oluşur, her satır LF ile biter, girinti yoktur. İlk satır `<svg xmlns="http://www.w3.org/2000/svg" width="W" height="H" viewBox="0 0 W H">`, ikinci satır `<rect x="0" y="0" width="W" height="H" fill="#ffffff"/>`, `title` boş değilse `<text x="W/2" y="24" text-anchor="middle" font-family="sans-serif" font-size="16">başlık</text>`, sonra eksen `<line x1="60" y1="T+PH" x2="60+PW" y2="T+PH" stroke="#333333" stroke-width="1"/>`, sonra veri öğeleri, en son `</svg>`.
- Etiket: her satır için `<text x="X" y="H-30" text-anchor="middle" font-family="sans-serif" font-size="12">etiket</text>` (X aşağıda).
- Sütunlar: n satır, S = PW / n, M = en büyük değer. i’inci satır (0’dan) için genişlik BW = 0,8 · S, x = 60 + i · S + 0,1 · S, yükseklik h = (M = 0 ise 0, değilse PH · v / M), y = T + PH − h; öğe `<rect x="x" y="y" width="BW" height="h" fill="#4c78a8"/>`; etiket X = 60 + i · S + S / 2. Sıra: her satır için önce rect, sonra etiketi.
- Çıktı: `{"ok":true,"result":{"svg": metin}}`.

- Kurala uymayan tek bir alan bütün girdiyi INVALID_INPUT yapar; kısmi sonuç yoktur. Başka alan yok.
- Hata: `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2. JSON düzeyindeki hatalar (bozuk JSON, yinelenen anahtar, 65.536 bayt sınırı) standart §5.2’ye göredir.
- Belirlenimlilik: aynı girdi her işletim sisteminde bayt bayt aynı çıktıyı verir; yerel ayar, saat, ortam ve rastgelelik kullanılmaz.

## Elle hesaplanmış örnek

`{"table":{"columns":["ay","adet"],"rows":[["Oca","10"],["Şub","5"]]},"label_column":"ay","value_column":"adet","title":"Satış","width":200,"height":150}` → PW 120, PH 60, S 60, M 10; Oca: x 66, BW 48, h 60, y 40; Şub: x 126, h 30, y 70 →
satırlar `<svg xmlns="http://www.w3.org/2000/svg" width="200" height="150" viewBox="0 0 200 150">`, `<rect x="0" y="0" width="200" height="150" fill="#ffffff"/>`, `<text x="100" y="24" text-anchor="middle" font-family="sans-serif" font-size="16">Satış</text>`, `<line x1="60" y1="100" x2="180" y2="100" stroke="#333333" stroke-width="1"/>`, `<rect x="66" y="40" width="48" height="60" fill="#4c78a8"/>`, `<text x="90" y="120" text-anchor="middle" font-family="sans-serif" font-size="12">Oca</text>`, `<rect x="126" y="70" width="48" height="30" fill="#4c78a8"/>`, `<text x="150" y="120" text-anchor="middle" font-family="sans-serif" font-size="12">Şub</text>`, `</svg>`, her biri LF ile biter.

Geçersiz: değer `"-1"`; değer `"1,5"`; `width` 199; aynı sütun iki kez → INVALID_INPUT, çıkış 2.
