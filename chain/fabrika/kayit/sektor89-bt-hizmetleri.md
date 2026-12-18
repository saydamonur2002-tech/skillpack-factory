# Sektör 89: BT hizmetleri

- Tarih: 2026-12-18
- Dal: katalog-100-sektor
- Roller: Tasarım (sözleşme), KUDÜS (vektör, perform görmeden), BABİL (perform, tanım görmeden), hakem, zincir yazarı (iki ayrı ajan: 01–05, 06–10), kapı.
- Paketler imzasız (usta-1 kararı).

## Yeni beceriler (0.1.0, hakem PASS ilk koşuda, üretim 0, `uret.py --denetle` ayni)

| Beceri | Vektör | Not |
|---|---|---|
| subnet-calc | 39 | Yalnız IPv4; istek alanları table ve cidr_column. Hücre "a.b.c.d/n" tam eşleşmeli: baştaki sıfırlı sekizli ya da önek, boşluk, 256 sekizli, /33 ve IPv6 geçersiz; tek kötü hücre bütün girdiyi geçersiz yapar (hesaplayıcı). Konak bitleri dolu adres geçerli, ağ maskelenerek bulunur. Sona sabit adlı altı sütun: network, broadcast, netmask, first_host, last_host, host_count. /0–/30: 2^(32−n) − 2 konak; /31 (RFC 3021) iki adres, broadcast boş; /32 tek adres, broadcast boş. Yalnız tamsayı; dil kütüphanesinin adres ayrıştırıcısı kullanılmıyor. Kaynak: RFC 4632, RFC 3021, RFC 950 (atıf bellekten, doğrulanmadı). |

## Zincirler

| Uygulama | Zincir | Sonuç |
|---|---|---|
| 089-01 Erişilebilirlik | oku → group-sum [hizmet] (iki toplam) → divide (4 basamak) → xlsx | ESIT |
| 089-02 Destek talebi SLA | oku → date-diff-days → threshold-flag (upper 3) → group-count → xlsx | ESIT |
| 089-03 Yardım masası | oku → group-count [kategori] → sort (decimal, desc) → xlsx | ESIT |
| 089-04 Garanti bitişi | oku → date-diff-days (sabit bugün) → bucketize (0, 30, 90) → xlsx | ESIT |
| 089-05 IP adres planı | oku → subnet-calc → xlsx | ESIT |
| 089-06 Disk doluluk | oku → linear-regression-baseline [sunucu] → xlsx | ESIT |
| 089-07 Yedekleme başarı oranı | oku → (group-count ∥ filter basarili → group-count) → join → divide → threshold-flag (lower 0.75) → xlsx | ESIT |
| 089-08 BT varlık yaşı | oku → date-diff-days → filter (ge 1461) → xlsx | ESIT |
| 089-09 Müşteri başı hizmet tutarı | oku ×2 → join → multiply → group-sum [musteri] → xlsx | ESIT |
| 089-10 Sertifika süresi | oku → date-diff-days → filter (le 30) → sort (decimal) → xlsx | ESIT |

Sapma ve veri notları:
- 089-01: çıktı 0–1 oran, yüzde değil (×100 adımı yok).
- 089-06: beceri yeni gün için tahmin vermiyor; çıktı taban çizgisi, kalıntı ve eğim; "disk ne zaman dolar" hesabı yok. x sayı olmalı, gün numarası girdide hazır.
- 089-07: katalog zinciri tek group-count ile kurulamıyor; iki dal, table-filter-rows ve table-join eklendi. Hiç başarılı yedeği olmayan sistem iç birleşimde düşüyor ve tabloda görünmüyor (en kritik durum kayboluyor).
- 089-08 ve 089-10: "eşikten eski" ve "altında kalan" eşik dahil okundu (ge, le).
- 089-09: fiyatı olmayan hizmet ve tek hizmeti fiyatsız müşteri join'de düşüyor; yuvarlama satır başına.
- Veriler uydurma; adresler yalnız RFC 5737 ve RFC 1918 aralıklarından; çıktılar SLA sözleşmesi, fatura, garanti belgesi, güvenlik denetimi, kapasite planlama ya da ağ yapılandırma onayı değildir.

## Bozuk veri durdurma

| Uygulama | Bozulan hücre | Durduğu adım |
|---|---|---|
| 089-05 | AB-12 192.168.10.77/24 → 192.168.010.77/24 (baştaki sıfırlı sekizli) | hesapla (subnet-calc) |

Kapı: GECTI, orta açık 4 (taban: titration-calc ×2, benford-first-digit ×2), yeni bulgu yok.

## Açık noktalar (usta kararı)

- subnet-calc kaynakları bellekten, doğrulanmadı; IPv6, özel/genel sınıflandırma ve joker maske kapsam dışı; çıktı sütun adları sabit (İngilizce).
- /31 ve /32'de boş broadcast sayı sütunu yapılamıyor; xlsx'te yalnız host_count sayı.
- Join sessiz düşürme yine kritik bir yokluğu gizliyor (089-07 hiç başarısız sistem); dış birleşim yok.
- linear-regression-baseline: tahmin yok; r_squared boş çıkarsa table-xlsx-write sayı sütunu olarak alamıyor (iki sözleşme uyuşmuyor).
- threshold-flag etiketleri sabit (low/ok/high); group-sum kesir basamağı kuralının sütun başına mı grup geneli mi olduğu belirsiz.
