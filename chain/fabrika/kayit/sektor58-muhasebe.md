# Sektör 58: Muhasebe

Tarih: 2026-12-18. Dal: katalog-100-sektor. Roller: Tasarım → KUDÜS ve BABİL (birbirini görmeden) → YAHVE hakem. Usta onayı ayrıca (Sektör 1–13 onayı bu sektörü kapsamaz). Paketler imzasız (usta kararı, 2026-12-15).

## Yeni beceriler (0.1.0, hakem PASS ilk koşuda, üretim 0, `uret.py --denetle` ayni)

| Beceri | Vektör | Not |
|---|---|---|
| trial-balance-check | 40 (pytest 40 passed) | Hesap satırlarına bakiye (borç − alacak) ve yön ekler, sona tek özet satırı koyar: kesin toplamlar, fark ve tolerans içinde "denge" ya da "dengesiz". Yön ve özet farkı yuvarlanmamış kesin değerden. Hesap planı ve normal bakiye yönü kapsam dışı. Kaynak: çift taraflı kayıt ilkesi; Pacioli, Summa (1494, kamu malı) |
| bank-reconciliation-match | 39 (pytest 39 passed) | Banka ve defter tablolarını (iki tablo) tam tutar eşitliği ve en çok gün farkıyla birebir eşleştirir; banka sırasıyla açgözlü, eşitlikte defterde önce gelen; açık kalemleri listeler. Açıklama metniyle bulanık eşleştirme, kısmi ödeme ve bir-çok eşleştirme kapsam dışı. Kaynak: genel banka mutabakatı tanımı; ABD Hazinesi Treasury Financial Manual (kamu malı, bölüm numarası doğrulanmadı) |
| benford-first-digit | 36 (pytest 36 passed) | İlk anlamlı hane dağılımı (9 satır), gözlenen oran, beklenen oran log10(1 + 1/d) (decimal prec 50) ve fark; sıfır tutarlar ayrı sayılır. Ki-kare, MAD ve uygunluk kararı kapsam dışı; çıktı denetim görüşü değil. Kaynak: Newcomb, American Journal of Mathematics 4 (1881, kamu malı) |

## Zincirler

058-01 mizan denetimi, 058-02 banka mutabakatı, 058-03 sabit kıymet amortismanı, 058-04 kur farkı değerlemesi, 058-05 cari hesap yaşlandırma,
058-06 fiş bazında borç-alacak dengesi, 058-07 fatura oluşturucu, 058-08 gider takibi, 058-09 KDV beyan özeti, 058-10 Benford ilk hane analizi: GEÇERLİ, completed, xlsx beklenenle ESIT (10/10).

Taramadan sapma: 058-02 ve 058-04'te iki girdi için iki csv-table-read adımı (058-02'de bank ve book alanlarına bağlanıyor). 058-02'de gun_farki açık kalemlerde boş olduğu için xlsx'te metin hücresi.

## Bozuk veri durdurma

- 058-01 borç "5000.00TL" → `topla` (table-group-sum).
- 058-02 takvimde olmayan tarih 2026-11-31 → `eslestir` (bank-reconciliation-match).
- 058-10 tutar "184.90 TL" → `benford` (benford-first-digit).

Kalite kapısı GECTI (runs/058-kapi). Açık iki orta bulgu (titration-calc telefon deseni) önceki sektörden.

## Açık noktalar (usta kararı)

- bank-reconciliation-match açgözlü ve geri almıyor; bir banka satırı, sonraki bir banka satırına daha iyi uyan defter satırını alabilir (sözleşme örneğinde gösterildi). En iyi toplam eşleştirme isteniyorsa ayrı karar.
- bank-reconciliation-match açıklama alanını kullanmıyor (görev tanımında "açıklamaya göre" yazıyordu); bulanık metin eşleştirme belirlenimli olmadığı için dışarıda bırakıldı.
- Baştaki sıfırlı tutarların (007) eşleşen satırda nasıl yazılacağı sözleşmede açık değil; KUDÜS vektör yazmadı, BABİL banka tutarını en kısa biçimde yazıyor.
- trial-balance-check'te yuvarlanmış bakiye 0.00 görünürken yön "borc" olabiliyor (kesin değerden belirleniyor); sözleşmede açık.
- Treasury Financial Manual bölüm numarası ağsız doğrulanamadığı için verilmedi.
- İç birleştirme sessiz düşürme: 058-04'te kur tablosunda olmayan CHF kalemi düşüyor (önceki sektörlerle aynı konu).
- table-group-sum yuvarlanmış satırları topluyor: 058-07'de F-12 toplamı 317.01, kesin çarpımlar toplansaydı 317.00.
- table-group-sum anahtarları metin olarak karşılaştırıyor ("5" ile "05" ayrı grup); kesir basamağı kuralı sütun başına mı belirsiz.
- Ondalık desenindeki `$` sondaki satır sonunu Python'da kabul edebiliyor; BABİL bank-reconciliation-match'te fullmatch kullandı, diğer becerilerde tutarlılık denetlenmedi.
- Bütün yevmiye, hesap, banka, kur, KDV, fatura ve gider verileri uydurmadır, mevzuattan ve Tek Düzen Hesap Planı'ndan alınmadı; hiçbir çıktı denetim görüşü, hile tespiti, vergi ya da hukuki görüş değildir.
