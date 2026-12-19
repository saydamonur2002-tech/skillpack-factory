# Sektör 52: Kurye ve son mil

Tarih: 2026-12-18. Dal: katalog-100-sektor. Roller: Tasarım → KUDÜS ve BABİL (birbirini görmeden) → YAHVE hakem. Usta onayı ayrıca (Sektör 1–13 onayı bu sektörü kapsamaz). Paketler imzasız (usta kararı, 2026-12-15).

## Yeni beceriler (0.1.0, hakem PASS ilk koşuda, üretim 0, pytest 39 passed, `uret.py --denetle` ayni)

| Beceri | Vektör | Not |
|---|---|---|
| point-in-polygon | 39 | Bölgeler istekte (1–20 çokgen, 3–50 köşe); düzlem koordinatı (enlem/boylam doğrudan x/y, küre ve ±180 yok); kenar ya da köşe üzerindeki nokta içeride; değilse çift-tek (ışın atma, yarı açık kural); kendini kesen çokgen çift-tek sonucuyla; örtüşmede istekteki ilk bölge; hiçbirinde değilse outside_label. Kesin Fraction. Kaynak: genel hesaplamalı geometri (Jordan eğri teoremi, Shimrat 1962 CACM Algorithm 112, W3C SVG evenodd tanımı); kod ya da metin alınmadı |

## Zincirler

052-01 teslimat SLA, 052-02 teslimat ücreti, 052-03 kurye yönetimi, 052-04 rota sırası, 052-05 başarısız teslim nedenleri, 052-06 kapıda ödeme mutabakatı,
052-07 teslimat bölgesi, 052-08 kurye km tazminatı, 052-09 son mil rotası, 052-10 teslimat süresi dağılımı: GEÇERLİ, completed, xlsx beklenenle ESIT (10/10).

Taramadan sapma: 052-06'da table-group-sum ile table-join yer değiştirdi (önce birleştirince kurye başına tek teslim tutarı her gönderi satırına tekrarlanıp toplamda katlanıyordu); iki girdi için iki csv-table-read adımı var. 052-01 zinciri bölme becerisi içermediği için başarı oranını hesaplamıyor, yalnız ok/high sayıyor.

## Bozuk veri durdurma

- 052-01 takvimde olmayan tarih 2026-13-02 → `sure` (date-diff-days).
- 052-07 koordinat "350m" → `bolgele` (point-in-polygon).
- 052-08 km "42.5km" → `topla` (table-group-sum).

Kalite kapısı GECTI (runs/052-kapi). Açık iki orta bulgu (titration-calc telefon deseni) önceki sektörden.

## Açık noktalar (usta kararı)

- 052-06 kapıda ödeme mutabakatında teslim kaydı olmayan kurye (K-9, 150.00 TL açık) iç birleştirmede sessizce düşüyor; mutabakatta açığın görünmez olması demek. Sol birleştirme / eşleşmeyeni bildirme becerisi yok (051-04 ile aynı konu).
- 052-02 ücret yuvarlanmış mesafeden hesaplanıyor (4.995988 → 5.00 km, ücret 20.00; kesin mesafeyle 19.98).
- point-in-polygon düzlem yaklaşımıdır; büyük bölgelerde ve ±180 yakınında yanlış sonuç verir. outside_label bir bölge adıyla aynı olamaz (Tasarım kararı).
- table-bucketize negatif gün farkını (teslim alımdan önce) en alt sınıfa koyar; veride yok.
- table-threshold-flag / table-group-count sözleşmelerinde "kurala uymayan tek bir hücre" ifadesinin yalnız adı geçen sütuna mı uygulandığı açık değil; zincirler adı geçen sütuna dayanıyor.
- Bütün gönderi, kurye, koordinat ve tutar verileri uydurmadır.
