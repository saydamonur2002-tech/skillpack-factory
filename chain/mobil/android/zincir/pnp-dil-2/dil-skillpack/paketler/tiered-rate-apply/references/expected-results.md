# Önceden belirlenmiş beklenen sonuçlar

Elle hesaplandı: her satırda q, sınırlara göre kademelere bölündü (mi = max(0, min(q, bi) − b(i−1))), Σ mi × pi
kesin olarak toplandı, sonra `decimals` basamağında kalan kısım yarıyla karşılaştırıldı (tam yarıda sıfırdan uzağa).
Aritmetiğin doğruluğu ayrıca `fractions.Fraction` ile denetlendi.

Varsayımlar ve notlar (sözleşme açıkça söylemiyor ya da çıkarımla bağlanan noktalar):
- `-0` her ondalık metin için sıfırdır (sözleşmenin ortak kuralı); bu yüzden `-0` fiyat ≥ 0 koşulunu sağlar,
  `-0` ilk `up_to` ise > 0 koşulunu sağlamaz. `-0.0`, `-0.00` da sıfır sayıldı.
- Baştaki/sondaki sıfırlı yazımlar (`0100`, `100.000`, `00.8`) desene uyar ve sayısal değeriyle kullanılır.
- `decimals` için JSON `2.0` geçersiz vektörü yazılmadı: vectors.json JCS ile yazıldığından `2.0` `2` olur ve girdi
  geçerli hâle gelir. Sözleşme `2.0`'ı geçersiz sayar; bu yalnız ham JSON düzeyinde sınanabilir.
- Hangi kademeye ait olduğu (sınır kuralı) tutarı değiştirmediğinden çıktıdan ayrıca sınanamaz; yalnız tutarın
  sınırın iki yanında sürekli olduğu sınandı.

## increasing-block
Sözleşme Örnek 1. Kademeler 0–100 × 0.5, 100–300 × 0.8, 300 üstü × 1.2; decimals 2.
A 0 → 0.00. B 100 (sınır) → 100 × 0.5 = 50 → 50.00. C 100.5 → 50 + 0.5 × 0.8 = 50.4 → 50.40.
D 250 → 50 + 150 × 0.8 = 170 → 170.00. E 300 (sınır) → 50 + 200 × 0.8 = 210 → 210.00.
F 450.25 → 210 + 150.25 × 1.2 = 210 + 180.3 = 390.3 → 390.30.

## declining-block
Kademeler 0–50 × 2, 50–150 × 1.5, 150 üstü × 1; decimals 2.
30 → 60 → 60.00. 50 → 100 → 100.00. 120 → 100 + 70 × 1.5 = 205 → 205.00. 150 → 100 + 100 × 1.5 = 250 → 250.00.
200.4 → 250 + 50.4 × 1 = 300.4 → 300.40.

## flat-rate
Sözleşme Örnek 3. Tek kademe {null, 2.5}; decimals 0. 1 → 2.5 → 3; 3 → 7.5 → 8; 0.2 → 0.5 → 1 (tam yarılar
sıfırdan uzağa); -0 → 0 → 0. İki K satırı ayrı ücretlendirilir (toplansaydı 4 × 2.5 = 10 tek değer olurdu).

## tier-boundary
Kademeler 0–100 × 1, 100–300 × 3, 300 üstü × 7; decimals 8.
99.99999999 → 99.99999999. 100 → 100.00000000. 100.00000001 → 100 + 0.00000001 × 3 = 100.00000003.
299.99999999 → 100 + 199.99999999 × 3 = 100 + 599.99999997 = 699.99999997. 300 → 100 + 600 = 700.00000000.
300.00000001 → 700 + 0.00000001 × 7 = 700.00000007.

## decimals-range
Örnek 1 kademeleri, decimals 0: 100.5 → 50.4 → 50; 101 → 50 + 0.8 = 50.8 → 51; 450.25 → 390.3 → 390;
1 → 0.5 → 1 (tam yarı); 3 → 1.5 → 2 (tam yarı). Nokta yazılmaz. decimals 9 ve -1 aralık dışı, decimals alanı
yok → INVALID_INPUT. (decimals 8 tier-boundary ve fraction-digits-max vektörlerinde.)

## integer-digits-max
N = 32 dokuz = 10^32 − 1. Tek kademe {null, 1}, decimals 0: N → N (32 basamak); N.4 → N (0.4 < 0.5).
Geçersiz: N × 10 = 10^33 − 10 (33 basamak); ilk satır 1 geçerli olsa da bütün girdi INVALID_INPUT.
Geçersiz: N.5 × 1 = N.5 → half_up → 10^32 (33 basamak) → INVALID_INPUT.

## fraction-digits-max
Kademeler {0.00000001, 0.00000001}, {null, 2.00000001}; decimals 8. a = 0.00000001.
q 0.00000001 → a × a = 1e-16 → 0.00000000.
q 1.00000001 → 1e-16 + (1.00000001 − a) × 2.00000001 = 2.00000001 + 1e-16 → 2.00000001.
q 0.5 → 1e-16 + 0.49999999 × 2.00000001 = 1e-16 + 0.99999998 + 0.0000000049999999 = 0.999999985 tam yarı →
0.99999999. (1. kademenin 1e-16 payı atlanırsa 0.9999999849999999 → 0.99999998 olurdu; ara yuvarlama yanlış verir.)
İlk up_to 0.00000001 > 0 → geçerli (first-up-to). Miktar 1.000000001 (9 kesir basamağı) → INVALID_INPUT.

## no-rows
Örnek 1, rows [] → columns abone, kwh, tutar; rows []. Satırsız tabloda ortadaki kademe up_to null →
INVALID_INPUT.

## zero-quantity
Örnek 1 kademeleri, decimals 2: 0, -0, 0.00000000, -0.0 → 0.00 (−0.00 değil). 0.01 → 0.005 tam yarı → 0.01.
Miktar -0.00000001 → eksi → INVALID_INPUT.

## zero-price
Kademeler 0–10 × 0, 10–20 × 1.5, 20 üstü × 0.00; decimals 2. 5 → 0 → 0.00; 10 → 0.00; 15 → 5 × 1.5 = 7.5 → 7.50;
20 → 15 → 15.00; 1000 → 15 + 980 × 0 = 15 → 15.00; 10.00000001 → 0.000000015 → 0.00.
Fiyat -0.00000001 → INVALID_INPUT.

## half-up-tie
Sözleşme Örnek 2. Kademeler 0–50 × 0.125, 50 üstü × 0.3333; decimals 2. 1 → 0.125 → 0.13; 50 → 6.25;
51 → 6.25 + 0.3333 = 6.5833 → 6.58; 0.04 → 0.005 → 0.01; 120 → 6.25 + 70 × 0.3333 = 29.581 → 29.58.
not sütunundaki boş hücreler denetlenmez.

## not-a-tie
Tek kademe {null, 1}; decimals 2. 0.12499999 → 0.12; 0.12500001 → 0.13; 0.13499999 → 0.13; 0.00499999 → 0.00.

## strict-increase
Kademeler 0–100 × 1, 100–100.00000001 × 1000, üstü × 2; decimals 8. 100 → 100.00000000 (2. kademeye 0);
100.00000001 → 100 + 0.00000001 × 1000 = 100.00001000; 101 → 100.00001 + 0.99999999 × 2 = 102.00000998.
up_to 300 sonra 100 (azalan) ve 100 sonra 100.0 (eşit değer) → INVALID_INPUT.

## decimal-forms
Kademeler {0100.0, 0.50}, {300.00000000, 00.8}, {null, 1.20} = Örnek 1; decimals 2. q 0100 → 50.00;
100.000 → 50.00; 00.5 → 0.25; 0300.0 → 210.00; 450.250 → 390.30. Miktar hücreleri olduğu gibi kalır.

## negative-zero
Kademeler 0–10 × -0 (= 0), 10 üstü × 2; decimals 2. -0 → 0.00; -0.00 → 0.00; 5 → 5 × 0 → 0.00; 12 → 2 × 2 =
4 → 4.00. İlk up_to -0 (= 0, > 0 değil) → INVALID_INPUT.

## independent-rows
Sütunlar " " (miktar), tutar, abone; output_column Tutar (tutar'dan farklı, harf duyarlı). Örnek 1 kademeleri,
decimals 2. A 200 → 50 + 100 × 0.8 = 130 → 130.00; A 200 → 130.00 (ayrı; toplu 400 olsaydı 330); B 50 → 25.00.
tutar ve abone sütunlarındaki x, boş, abc denetlenmez.
