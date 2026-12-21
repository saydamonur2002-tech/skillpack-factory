# Önceden belirlenmiş beklenen sonuçlar

Elle hesaplandı. PW = W − 80, PH = H − 90, T + PH = H − 50, eksen x2 = W − 20, etiket y = H − 30, başlık x = W/2.
X(i) = 60 + i·PW/(n − 1) (n = 1: 60 + PW/2); Y = T + PH − PH·(v − mn)/(mx − mn) (mx = mn: T + PH/2).
Yuvarlama: ⌊x·100 + ½⌋ / 100, sondaki sıfırlar atılır. Satırlar sözleşmedeki kalıpla birebir; her biri LF ile biter.

Varsayımlar: yok. (Koordinatlar hep T ile T + PH, 60 ile 60 + PW arasında olduğundan `-0` yazımı oluşmaz.)

## mixed-sign
Sözleşme örneği (200×150; Pzt −2, Sal 4, Çar 1): PW 120, PH 60, X 60, 120, 180; mn −2, mx 4; Y 100, 40,
100 − 60·3/6 = 70. Polyline `60,100 120,40 180,70`; eksen y 100, x2 180; etiket y 120; başlık yok.

## positive-values
380×290, ay/gelir/gider, gelir 100, 250, 180, 400: PW 300, PH 200, n 4, X 60, 160, 260, 360; mn 100, mx 400;
Y = 240 − 200·(v − 100)/300: 240, 140, 240 − 53,33… = 186,66… → 186.67, 40. Başlık `Gelir` x 190, eksen y 240,
x2 360, etiket y 260.

## negative-values
200×150, −5, −10, −7.5: X 60, 120, 180; mn −10, mx −5; Y = 100 − 12·(v + 10): 40, 100, 70. Başlık `Eksi` x 100.

## row-count
1 satır (201×151, `t` 5): PW 121, PH 61; X = 60 + 60,5 = 120.5; mx = mn → Y = 40 + 30,5 = 70.5. Polyline
`120.5,70.5`; başlık `Tek` x 100.5; eksen y 101, x2 181; etiket y 121.
200 satır (279×289): PW 199, PH 199; X(i) = 60 + i; değer i − 100, mn −100, mx 99 → Y = 239 − i; etiket `g{i}`,
y 259; eksen y 239, x2 259; başlık yok.

## equal-values
200×150, `-3`, `-3.00000000`, `-003` (hepsi −3): Y = 40 + 30 = 70; X 60, 120, 180.

## size-range
En küçük: sözleşme örneği (200×150). En büyük: 2000×2000, a 1, b −1: PW 1920, PH 1910; X 60, 1980; Y 40, 1950.
Eksen y 1950, x2 1980, etiket y 1970, başlık x 1000.

## title-empty
Sözleşme örneği ve 200 satırlık, eşit değerli, 6799/6801 ve büyük ondalıklı vektörler: başlık satırı yok.

## title-length
2000×2000 vektöründe başlık 200 × `T`.

## rounding-half-up
201×151, 9 satır `p0`…`p8`, değerler −0.75, 0.75, −0.25, 0.25, −1, 1, −0.5, 0.5, 0 (k = 4·(v + 1): 1, 7, 3, 5, 0,
8, 2, 6, 4). PW 121, PH 61; X(i) = 60 + 15,125·i: 60, 75,125 → 75.13, 90.25, 105,375 → 105.38, 120.5,
135,625 → 135.63, 150.75, 165,875 → 165.88, 181. Y = 101 − 7,625·k: k1 93,375 → 93.38, k7 47,625 → 47.63,
k3 78,125 → 78.13, k5 62,875 → 62.88, k0 101, k8 40, k2 85.75, k6 55.25, k4 70.5. Başlık `Y` x 100.5, eksen y 101,
x2 181, etiket y 121.

## trailing-zeros
Aynı vektör: 85,750 → `85.75`, 120,50 → `120.5`, 181,00 → `181`, 70,50 → `70.5`.

## rounding-carry
200×151, değerler 0, 6799, 6801, 12200: n 4, X 60, 100, 140, 180; mn 0, mx 12200, PH 61.
Y1 = 101 − 61·6799/12200 = 101 − 33,995 = 67,005 → `67.01`; Y2 = 101 − 34,005 = 66,995 → ⌊6699,5 + 0,5⌋ = 6700 →
`67`; Y0 101, Y3 40. Eksen y 101, x2 180, etiket y 121.

## large-decimals
200×150, −999999999999999, 999999999999999, 000.00000001: mn −M, mx M (M = 999999999999999); Y0 100, Y1 40,
Y2 = 100 − 60·(M + 10⁻⁸)/(2M) = 70 − 3·10⁻²³ → `70`. X 60, 120, 180.

## escape
200×150, başlık `A & B <C> "q" 'x'` → `A &amp; B &lt;C&gt; &quot;q&quot; 'x'`; etiketler `<b>` → `&lt;b&gt;`,
`&amp;` → `&amp;amp;`, `` (boş). Değerler 1, 2, 3: X 60, 120, 180; Y 100, 70, 40.

## empty-label
Aynı vektörün üçüncü satırı: `<text x="180" y="120" …></text>`.
