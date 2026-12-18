# Sektör 51: Hava kargo

Tarih: 2026-12-18. Dal: katalog-100-sektor. Roller: Tasarım → KUDÜS ve BABİL (birbirini görmeden) → YAHVE hakem. Usta onayı ayrıca (Sektör 1–13 onayı bu sektörü kapsamaz). Paketler imzasız (usta kararı, 2026-12-15).

## Yeni beceriler (0.1.0, hakem PASS ilk koşuda, üretim 0, pytest geçti, `uret.py --denetle` ayni)

| Beceri | Vektör | Not |
|---|---|---|
| aircraft-weight-balance | 40 | Grup başına W = boş + Σağırlık, M = boş moment + Σ(ağırlık × kol), CG = M / W; durum kesin değerle, öncelik overweight > forward > aft > ok, sınıra eşit ok. Boş ağırlık/moment ve zarf istekte. Kaynak: FAA-H-8083-1 Aircraft Weight and Balance Handbook genel yöntemi (ABD hükümeti, kamu malı); üretici el kitabı ya da IATA metni yok |
| awb-check-digit | 36 | ddd-dddddddd ya da 11 hane; serinin ilk 7 hanesi mod 7 = 8. hane ise true, son hane 7–9 hep false; bozuk biçim satır hatası değil, seri "" ve false. Önek denetlenmez. Kaynak: genel bilinen mod 7 kuralı, kendi sözlerimizle |

## Zincirler

051-01 ücretlendirilebilir ağırlık, 051-02 yük dengesi, 051-03 AWB takibi, 051-04 UN kontrolü, 051-05 kargo yönetimi, 051-06 uçuş mesafesi,
051-07 teslim süresi, 051-08 yakıt ek ücreti, 051-09 navlun teklifi, 051-10 havalimanı analizi: GEÇERLİ, completed, xlsx beklenenle ESIT (10/10).

Taramadan sapma: 051-04 iki girdi tablosu olduğu için iki csv-table-read adımı kullanıyor. 051-02'de not iki plan diyordu; dört durum (ok, forward, overweight, sınıra eşit) için dört plan kuruldu.

## Bozuk veri durdurma

- 051-02 ağırlık "4000kg" → `denge` (aircraft-weight-balance).
- 051-07 takvimde olmayan tarih 2026-02-30 → `gun` (date-diff-days).
- 051-09 eksi ölçü (en −80) → `hacim` (volumetric-weight).

Kalite kapısı GECTI (runs/051-kapi). Açık iki orta bulgu (titration-calc telefon deseni) önceki sektörden.

## Açık noktalar (usta kararı)

- 051-03 fikstüründe tiresiz geçerli AWB 11 kesintisiz hane (0 ile başlıyor) zorunlu olarak var; kapı bulgu vermedi ama genel 10–15 hane kuralına ters.
- 051-04'te tabloda olmayan UN kodlu gönderi iç birleştirmede sessizce düşüyor; tehlikeli madde kontrolünde bu bir güvenlik açığı. Sol birleştirme ya da eşleşmeyeni bildirme becerisi yok.
- aircraft-weight-balance bütün gruplara tek boş ağırlık ve tek zarf uygular (aynı uçak varsayımı); çokgen zarf, MAC yüzdesi, yakıt yakılması kapsam dışı.
- 051-01'de group-sum yuvarlanmış satırları topluyor (U-102: 168.76, kesin 168.755). 051-09'da iki kez yuvarlama var (hacimsel ağırlık sonra tarife).
- 051-09 tarifesi marjinal blok; gerçek hava kargo "weight break" tarifesi ve 0.5 kg yukarı yuvarlama kapsam dışı.
- Grup hücrelerinde Unicode normalleştirmesi yok; str.strip() Unicode boşlukları da boş sayıyor.
- Bütün AWB, UN, havalimanı, ağırlık ve ücret verileri uydurmadır.
