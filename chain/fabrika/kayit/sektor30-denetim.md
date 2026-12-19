# Sektör 30: Asansör ve teknik denetim

Tarih: 2026-12-13. Dal: katalog-100-sektor. Roller: Tasarım → KUDÜS ve BABİL (birbirini görmeden) → YAHVE hakem. Usta onayı ayrıca (Sektör 1–13 onayı bu sektörü kapsamaz).

## Yeni beceriler (0.1.0, hakem PASS ilk koşuda, `uret.py --denetle` ayni)

| Beceri | Vektör | Not |
|---|---|---|
| elevator-handling-capacity | 40 | Yükselişte tepe trafik: olası durak S (Bassett Jones), en yüksek dönüş katı H, RTT = 2·H·(kat yüksekliği/hız) + (S+1)·t_s + 2·P·t_p, aralık = RTT/L, HC5 = 300·P·L/RTT; kesin kesir, üç çıktı ayrı ayrı half_up; P 1–100, N 1–200 tam sayı (hesap süresi için konan sınır, mühendislik sınırı değil); hızlanma ve kapı süreleri t_s içinde |
| pressure-test-value | 40 | P_t = max(k1·P_d·S_t/S_d, k2·P_d); governing 'oran' ya da 'taban', eşitlik 'taban'; k1, k2 girdi (gömülü katsayı yok); birim dönüşümü yok; half_up |

Katalogda bu sektöre yeni beceri olarak yazılan table-interpolate-linear hiçbir app'te kullanılmadığı için üretilmedi.

## Zincirler (hepsi GEÇERLİ, completed, xlsx beklenenle ESIT)

030-01 periyodik kontrol takvimi, 030-02 denetim yönetimi, 030-03 asansör kapasitesi, 030-04 hidrostatik test, 030-05 topraklama direnci (join),
030-06 uygunsuzluk kapanış süresi, 030-07 denetçi iş yükü, 030-08 basınçlı kap, 030-09 denetim ücreti, 030-10 sertifika geçerliliği.

Taramadan sapma:
- 030-05: iki csv girdisi; join'den sonra table-column-subtract eklendi (fark = ölçülen − sınır), çünkü threshold-flag tesisata göre değişen sınırı alamıyor; eşik 0, eşit ok.
- 030-07: bölme 20 iş gününe (uydurma sabit), günlük ortalama denetim.

## Bozuk veri durdurma

- 030-03 hız 0 → `hesapla`.
- 030-04 S_d 0 → `hesapla`.
- 030-10 tarih 2026-02-30 → `kalan`.

Kalite kapısı GECTI: 030-03, 030-04, 030-10.

## Açık noktalar (usta kararı)

- table-interpolate-linear katalogda var ama kullanan app yok; ileride gerekirse üretilir.
- 030-05: threshold-flag sabit eşik alıyor; satır başına eşik için subtract ara adımı kullanıldı. Sütun eşikli bir sürüm istenir mi?
- table-group-count ilk görülme sırasıyla grup veriyor (030-06'da aralıklar etiket sırasında değil).
- elevator-handling-capacity P ≤ 100, N ≤ 200 üst sınırı hesap süresi için konuldu.
- table-join, threshold-flag, group-count: ondalık desen kuralının hangi hücrelere uygulandığı sözleşmede açık değil (veriler buna dayanmıyor).
- Bütün kat, hız, süre, basınç, gerilme, katsayı, direnç, ücret ve tarih verileri uydurma örnektir; standart değeri kullanılmadı; kişi adı yerine kod kullanıldı.
