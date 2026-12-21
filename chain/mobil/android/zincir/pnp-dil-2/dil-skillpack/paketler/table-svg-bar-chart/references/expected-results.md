# Önceden belirlenmiş beklenen sonuçlar

Elle hesaplandı. PW = W − 80, PH = H − 90, T + PH = H − 50, eksen x2 = W − 20, etiket y = H − 30, başlık x = W/2.
S = PW/n, BW = 0,8·S, x = 60 + i·S + 0,1·S, h = PH·v/M, y = T + PH − h, etiket X = 60 + i·S + S/2.
Yuvarlama: ⌊x·100 + ½⌋ / 100, sondaki sıfırlar atılır. Satırlar sözleşmedeki kalıpla birebir; her biri LF ile biter.

Varsayımlar ve notlar (sözleşme açıkça söylemiyor; vektöre konmadı):
- `-0` ya da `-0.0` değer hücresi: sayıca 0, ama eksi işaretli; "eksi değer geçersiz" kuralına girip girmediği
  yazılı değil.
- Etiket ya da başlıkta satır sonu: kaçırılmaz, çıktı satır yapısını bozar; sınanmadı.

## integer-values
Sözleşme örneği (200×150, Oca 10, Şub 5): PW 120, PH 60, S 60, M 10; Oca x 66, BW 48, h 60, y 40, X 90; Şub x 126,
h 30, y 70, X 150; başlık x 100, eksen y 100, x2 180, etiket y 120.
380×290, kod/adet/ürün, adet 30, 15, 45: PW 300, PH 200, S 100, BW 80, M 45. A: x 70, h 200·30/45 = 133,33…
→ 133.33, y 240 − 133,33… = 106,66… → 106.67, X 110. B: x 170, h 66,66… → 66.67, y 173,33… → 173.33, X 210.
C: x 270, h 200, y 40, X 310. Başlık x 190, eksen y 240, x2 360, etiket y 260.

## other-columns
Yukarıdaki 380×290 vektörü: `kod` sütunu kullanılmaz, değer sütunu (`adet`) etiket sütunundan (`ürün`) önce.

## decimal-values
200×150, değerler 2.5, 10, 7.25: n 3, S 40, BW 32, x 64, 104, 144, X 80, 120, 160; M 10, h = 6v: 15, 60, 43.5;
y = 100 − h: 85, 40, 56.5. Başlık `Ondalık` x 100.

## row-count
1 satır (200×150, `Tek` 7): S 120, BW 96, x 72, h 60, y 40, X 120.
200 satır (280×289): PW 200, PH 199, S 1, BW 0.8, M 199; satır i (etiket `r{i}`, değer i): x = 60,1 + i, h = i,
y = 239 − i, X = 60,5 + i; eksen y 239, x2 260, etiket y 259, başlık `200` x 140.

## size-range
En küçük boyut: sözleşme örneği (200×150). En büyük: 2000×2000, a 3, b 1: PW 1920, PH 1910, S 960, BW 768;
a x 156, h 1910, y 40, X 540; b x 1116, h 1910/3 = 636,66… → 636.67, y 1950 − 636,66… = 1313,33… → 1313.33,
X 1500. Eksen y 1950, x2 1980, etiket y 1970, başlık x 1000.

## title-empty
Boş başlıkta başlık satırı yok (1 satırlık vektör, 33.995 vektörü, 0.0000…1 vektörü).

## title-length
2000×2000 vektöründe başlık 200 × `T`.

## zero-max
200×150, değerler `0` ve `000.00000000`: M = 0 → h 0, y 100; x 66, 126, BW 48, X 90, 150; başlık `Sıfır`.

## rounding-half-up
201×151, değerler 0.125, 0.25, 0.5, 1: PW 121, PH 61, S 30,25, BW 24,2, M 1. x0 = 60 + 3,025 = 63,025 →
⌊6302,5 + 0,5⌋ = 6303 → 63.03; x1 = 93,275 → 93.28; x2 = 123,525 → 123.53; x3 = 153,775 → 153.78.
X = 75,125 → 75.13; 105,375 → 105.38; 135,625 → 135.63; 165,875 → 165.88.
h = 61·v: 7,625 → 7.63 (y 93,375 → 93.38); 15.25 (y 85.75); 30.5 (y 70.5); 61 (y 40).
Başlık `Yuvarlama` x 100.5, eksen y 101, x2 181, etiket y 121.

## trailing-zeros
Aynı vektör: BW 24,20 → `24.2`, h 30,50 → `30.5`, y 40,00 → `40`.

## rounding-carry
200×151, değerler 6799 ve 12200: PW 120, PH 61, S 60, BW 48, x 66, 126, X 90, 150. h0 = 61·6799/12200 =
414739/12200 = 33,995 → ⌊3399,5 + 0,5⌋ = 3400 → `34`; y0 = 101 − 33,995 = 67,005 → `67.01`. h1 61, y1 40.
Başlık boş; eksen y 101, x2 180, etiket y 121.

## tiny-ratio
200×150, değerler 999999999999999, 1, 007.50000000: M = 999999999999999; a h 60, y 40; b h = 60/M ≈ 6·10⁻¹⁴ →
`0`, y = 100 − 6·10⁻¹⁴ → ⌊9999,99… + 0,5⌋ = 10000 → `100`; c h = 450/M → `0`, y `100`. x 64, 104, 144, BW 32,
X 80, 120, 160.

## escape
200×150, başlık `A & B <C> "q" 'x'` → `A &amp; B &lt;C&gt; &quot;q&quot; 'x'`; etiketler `<b>` → `&lt;b&gt;`,
`&amp;` → `&amp;amp;`, `` (boş). Değerler 1, 1, 0: n 3, S 40, BW 32, x 64, 104, 144, h 60, 60, 0,
y 40, 40, 100, X 80, 120, 160.

## empty-label
Aynı vektörün üçüncü satırı: `<text x="160" y="120" …></text>`.
