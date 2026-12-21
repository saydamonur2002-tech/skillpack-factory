# Dynamik taklit 0.2 (önce: kural skillpack'leri), 2026-12-12

15 paket (listedeki 1-15; 6. madde en-buyuk-kucuk tek pakette): selam, kendini-tanit, yuzde, us, karekok,
en-buyuk-kucuk, ortalama, medyan, yuzde-degisim, kesir, standart-sapma, islem-onceligi, birim-donusum, denklem, xox.
Her paket: SKILL.md + paket.json + calistir.sh + src/ (C) [+ hafiza/]. Akış üret → doğrula → kapı, cevap K ya da B
(kökün sor_en biçimi). Tam rasyonel sayı, kayan nokta yok, model yok. src/ortak.h 15 pakette aynı kopya.
0.2: kök-ilke bu paketin parçası (yerinde); kök, bayt.c ve ilke dosyalarına dokunulmadı.

## Denetim
`denetim/denetle.py uret <paket> 500 <klasor>` sualleri ve beklenen cevabı Python Fraction ile üretir;
paket kendi `calistir.sh en`'iyle çalışır; `karsilastir` sayar. Ham: `sonuc/test/<paket>/`.
Toplam 6.657 sual: 5.889 K doğru, yanlış K 0, 768 B (hepsi beklenen B).
Sualler benim şablonlarımdan üretildi, yani paketlerin dilbilgisine uyan cümleler; kapsam ölçüsü değil, doğruluk ölçüsü.

## llm-isleri (115 sual) yeniden
Önce (yalnız kök): 4 K. Şimdi 15 paket: 23 suale en az bir paket K diyor, hepsi elle denetlendi, yanlış yok.
Kökün K'leriyle birlikte 26 sual (kökün is_prime 97, gcd 84 36, divide 100 by 7 cevapları ayrıca).
Ham: `sonuc/llm-isleri/<paket>.txt` (satırlar `hepsi.txt` ile eşleşir).

## Denetimde düzeltilen iki şey (0.1 yayımından önce)
- us: 1.125^11'in tam ondalığı yazıcıda 2^100'ü aşıyordu, sonuç kesir + ≈ yazıldı (değer doğru, biçim farklı). Yazıcı sınırı 2^127 yapıldı.
- yuzde-degisim: "Prices were 40 in 2020 and 50 in 2024" okunmuyordu (zaman yerinde yıl). Zaman yerine yıl eklendi.
