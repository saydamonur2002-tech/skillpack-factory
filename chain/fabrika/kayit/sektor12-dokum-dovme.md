# Sektör 12: Döküm ve dövme

Tarih: 2026-12-13. Dal: katalog-100-sektor. Roller: Tasarım → KUDÜS ve BABİL (birbirini görmeden) → YAHVE hakem. Usta onayı toplu, en sonda.

## Yeni beceriler (0.1.0, ilk hakem koşusunda PASS, `uret.py --denetle` ayni)

| Beceri | Vektör | Not |
|---|---|---|
| casting-pour-weight | 40 | P = W·100/Y, besleyici+yolluk = P − W, ergitilen = P·100/(100 − L); her sonuç kesin P'den ayrı yuvarlanır |
| chvorinov-solidification | 39 | t = B·(V/A)^n, n varsayılan 2; tam sayı n kesin, kesirli n Decimal prec 50 (divide → ln → multiply → exp → multiply) |
| forging-force-estimate | 37 | F = k·σf·A (MPa, mm², çapak dahil alan); N ve kN; k tablosu gömülü değil |
| hardness-convert | 40 | HB/HRC/HV arası doğrusal aradeğerleme, YALNIZ istekte verilen dönüşüm tablosu üzerinde; ASTM E140 gömülmedi; tablo dışı → boş hücre |
| heat-treatment-time | 40 | süre = max(minimum, base + rate·t); parametreler istekte, gömülü varsayılan yok; saat kesin dakikadan |

## Zincirler (hepsi GEÇERLİ, completed, xlsx beklenenle ESIT)

012-01 döküm ağırlığı, 012-02 metal ağırlık, 012-03 ısıl işlem süresi, 012-04 döküm hata analizi, 012-05 döküm maliyeti,
012-06 döküm kalitesi, 012-07 dövme kuvveti, 012-08 Chvorinov, 012-09 sertlik dönüşümü, 012-10 metal fiyat takibi.

Taramadan sapma: 012-05, 012-09, 012-10'da iki girdi için csv-table-read iki kez. 012-06'da payda için ikinci group-count + table-join eklendi. 012-09'da dönüşüm tablosu ikinci girdi; tablo açıkça "örnek, uydurma, gerçek dönüşüm değil".

## Bozuk veri durdurma

- 012-01 verim 0 → `hesapla`.
- 012-07 şekil faktörü 0 → `kuvvet`.
- 012-09 dönüşüm tablosunun kaynak sütunu tekdüze değil (180, 170) → `cevir`.

Kalite kapısı GECTI: 012-03, 012-08, 012-09.

## Açık noktalar

- chvorinov kesirli üs yolu: sözleşmedeki 50 basamaklı adımlar 1.5·9^1.5 için 40.4999…98 verir (kesin 40.5), decimals 0'da 40 yazılır. Belirlenimli ve sözleşmeye uygun, ama kesin değerden sapabilir; usta görmeli.
- hardness-convert sonuçları yalnız kullanıcının verdiği tablo kadar doğrudur; gerçek dönüşüm tablosu lisanslı kaynaktan gelmeli.
- heat-treatment-time bir talimat değildir; 012-03 parametreleri "25 mm başına 1 saat" pratik kuralı örnek alınarak verildi.
- casting-pour-weight ve forging-force-estimate için kamu malı kaynak doğrulanamadı (genel tanım). Chvorinov 1940 makalesi sayfa numarası olmadan anıldı.
- Kaynaklar ağsız ortamda bellekten yazıldı.
