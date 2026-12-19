# table-svg-line-chart 0.1.0 sözleşmesi

Görev: ortak tablonun bir etiket ve bir değer sütunundan çizgi grafiği (SVG) çizer. Kaynak: W3C SVG 1.1 (polyline, circle, line, text öğeleri); özgün uygulama; yerleşim kuralları aşağıda sabittir.

Girdi: `{"table": ortak tablo, "label_column": ad, "value_column": ad, "title": metin, "width": tam sayı, "height": tam sayı}`; hepsi zorunlu. İki ad tabloda bulunur ve farklıdır. Değerler eksi olabilir.

- Sayı yazımı (bütün koordinat ve uzunluklar): değer kesin kesirle hesaplanır, 2 ondalık basamağa yarım yukarı yuvarlanır (⌊x·100 + ½⌋ / 100), kesirli kısmın sondaki sıfırları ve gereksiz nokta atılır, `-0` → `0` (ör. `12.5`, `40`, `33.33`).
- Metin kaçışı: `&` → `&amp;`, `<` → `&lt;`, `>` → `&gt;`, `"` → `&quot;`.
- Değer sütunu hücreleri `-?[0-9]{1,15}(\.[0-9]{1,8})?` ondalık metnidir; etiket sütunu herhangi bir metindir. Satır sayısı 1–200. `width` 200–2000, `height` 150–2000 tam sayı; `title` 0–200 karakter.
- Çizim alanı: sol 60, sağ 20, üst 40, alt 50 boşluk; L = 60, T = 40, PW = width − 80, PH = height − 90.
- Çıktı metni satırlardan oluşur, her satır LF ile biter, girinti yoktur. İlk satır `<svg xmlns="http://www.w3.org/2000/svg" width="W" height="H" viewBox="0 0 W H">`, ikinci satır `<rect x="0" y="0" width="W" height="H" fill="#ffffff"/>`, `title` boş değilse `<text x="W/2" y="24" text-anchor="middle" font-family="sans-serif" font-size="16">başlık</text>`, sonra eksen `<line x1="60" y1="T+PH" x2="60+PW" y2="T+PH" stroke="#333333" stroke-width="1"/>`, sonra veri öğeleri, en son `</svg>`.
- Etiket: her satır için `<text x="X" y="H-30" text-anchor="middle" font-family="sans-serif" font-size="12">etiket</text>` (X aşağıda).
- Noktalar: n satır; X(i) = (n = 1 ise 60 + PW / 2, değilse 60 + i · PW / (n − 1)); mn ve mx en küçük ve en büyük değer; Y(i) = (mx = mn ise T + PH / 2, değilse T + PH − PH · (v − mn) / (mx − mn)).
- Veri öğeleri sırası: önce `<polyline points="X0,Y0 X1,Y1 …" fill="none" stroke="#4c78a8" stroke-width="2"/>` (noktalar tek U+0020 ile ayrılır, n = 1 ise tek nokta), sonra her satır için `<circle cx="X" cy="Y" r="3" fill="#4c78a8"/>` ve hemen ardından etiketi (etiket X = X(i)).
- Çıktı: `{"ok":true,"result":{"svg": metin}}`.

- Kurala uymayan tek bir alan bütün girdiyi INVALID_INPUT yapar; kısmi sonuç yoktur. Başka alan yok.
- Hata: `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2. JSON düzeyindeki hatalar (bozuk JSON, yinelenen anahtar, 65.536 bayt sınırı) standart §5.2’ye göredir.
- Belirlenimlilik: aynı girdi her işletim sisteminde bayt bayt aynı çıktıyı verir; yerel ayar, saat, ortam ve rastgelelik kullanılmaz.

## Elle hesaplanmış örnek

`{"table":{"columns":["gün","°C"],"rows":[["Pzt","-2"],["Sal","4"],["Çar","1"]]},"label_column":"gün","value_column":"°C","title":"","width":200,"height":150}` → PW 120, PH 60, mn −2, mx 4; X 60, 120, 180; Y 100, 40, 70 →
satırlar `<svg …width="200" height="150"…>`, arka plan rect, eksen `<line x1="60" y1="100" x2="180" y2="100" …/>`, `<polyline points="60,100 120,40 180,70" fill="none" stroke="#4c78a8" stroke-width="2"/>`, `<circle cx="60" cy="100" r="3" fill="#4c78a8"/>`, `<text x="60" y="120" …>Pzt</text>`, Sal ve Çar için aynısı, `</svg>`; başlık boş olduğu için başlık satırı yok.

Geçersiz: değer `"abc"`; `height` 2001; `label_column` tabloda yok → INVALID_INPUT, çıkış 2.
