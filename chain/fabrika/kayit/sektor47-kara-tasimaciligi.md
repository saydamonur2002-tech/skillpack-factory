# Sektör 47: Kara taşımacılığı

Tarih: 2026-12-18. Dal: katalog-100-sektor. Roller: Tasarım → KUDÜS ve BABİL (birbirini görmeden) → YAHVE hakem. Usta onayı ayrıca (Sektör 1–13 onayı bu sektörü kapsamaz). Paketler imzasız (usta kararı, 2026-12-15).

## Yeni beceriler (0.1.0, hakem PASS ilk koşuda, üretim 0, pytest 40 passed, `uret.py --denetle` ayni)

| Beceri | Vektör | Not |
|---|---|---|
| driving-time-compliance | 40 | Sürüş ve mola sınırları istekte tam sayı dakika (kodda sabit yok). Kesintisiz sürüş sayacı tarih değişse de birikir; tek parça mola, her rest ya da sırasıyla iki parçalı mola sıfırlar; ihlal dönem başına bir kez, ilk aşılan kaydın tarihine. Günlük sınır, ISO haftada sırayla sayılan uzatmalar, haftalık ve önceki ISO haftayla iki haftalık sınır. Çıkış sürücü-tarih başına dokuz sabit sütun. Kaynak: AB 561/2006 Madde 4, 6, 7 (2011/833/AB ile yeniden kullanım), ISO 8601 hafta; yorum aracı değildir |

Katalogdaki loading-meter-calc bu sektörün uygulamalarında kullanılmıyor; üretilmedi.

## Zincirler

047-01 desi ücreti, 047-02 kuşuçuşu navlun, 047-03 sürüş ve dinlenme, 047-04 yük faktörü, 047-05 teslim gecikmesi, 047-06 yakıt maliyet payı,
047-07 sefer kârlılığı, 047-08 en yakın komşu rota, 047-09 taşıma maliyeti, 047-10 takograf analizi: GEÇERLİ, completed, xlsx beklenenle ESIT (10/10).

Taramadan sapma: yok. 047-07 iki girdi tablosu için iki csv-table-read adımı kullanıyor. 047-10'da haftalık ve iki haftalık sınırlar gösterim için küçültülmüş uydurma değerler (açıklamada yazılı).

## Bozuk veri durdurma

- 047-03 etkinlik "surus" (drive yerine) → `denetle` (driving-time-compliance).
- 047-05 takvimde olmayan teslim tarihi 2026-12-32 → `fark` (date-diff-days).
- 047-08 koordinat "yok" → `rota` (route-nearest-neighbor).

Kalite kapısı GECTI (runs/047-kapi). Açık iki orta bulgu (titration-calc telefon deseni) önceki sektörden.

## Açık noktalar (usta kararı)

- 561/2006'daki 24 saatlik dönem takvim günüyle yaklaşıklandı; günlük ve haftalık dinlenme denetlenmiyor.
- Kesintisiz dönem iki güne yayılırsa ihlal yalnız ilk aşılan günün satırına yazılır, ikinci gün "ok" kalır (sözleşme örneği 2). Farklı istenirse sözleşmede değişecek yer burası.
- Bir dakikalık "rest" kaydı da sayacı sıfırlar; rest süresi denetlenmiyor.
- 047-07 table-join sağ tabloda yinelenen sefer kodu sol satırı çoğaltır; plan açıklamasına "her sefer en çok bir maliyet satırı" önkoşulu yazıldı.
- csv-table-read, table-group-sum, table-column-multiply ve table-xlsx-write sözleşmeleri sozlesme.md'de değil yalnız tanim.py'de (eski sektörlerden).
- Bütün sürücü, araç, koordinat, süre ve fiyat verileri uydurmadır.
