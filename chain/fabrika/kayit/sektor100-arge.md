# Sektör 100: Ar-Ge

- Tarih: 2026-12-19
- Dal: katalog-100-sektor
- Roller: Tasarım (sözleşme), KUDÜS (vektör, perform görmeden), BABİL (perform, tanım görmeden), hakem, zincir yazarı (iki ayrı ajan: 01–05, 06–10), kapı.
- Paketler imzasız (usta-1 kararı).

## Yeni beceriler (0.1.0, hakem PASS ilk koşuda, üretim 0, `uret.py --denetle` ayni)

| Beceri | Vektör | Not |
|---|---|---|
| factorial-design | 40 | Katalog sapması: katalog metni iki iş sayıyor (plan üretmek ve ana etkileri hesaplamak). Standart §3 tek görev istediği ve deney sonuçları plan anında olmadığı için beceri yalnız tam faktöriyel planı üretir; ana etki hesabı kapsam dışı (sonuçlar geldiğinde table-column-stats seviye ortalamalarını verebilir). Girdi uzun biçimli (faktör, seviye) tablo; faktörler ve seviyeler ilk görülme sırasıyla, birebir ve harf duyarlı. Standart (Yates) sıra: ilk faktör en hızlı değişir. Rastgele sıra yok. Yinelenen seviye, tek seviyeli faktör, satırsız tablo, boş hücre ve N > 4096 geçersiz. Tasarımın kendi eklediği kural: faktör adı ve seviye en çok 32 kod noktası. Kaynak: NIST/SEMATECH e-Handbook (atıf bellekten, doğrulanmadı). |

## Zincirler

| Uygulama | Zincir | Sonuç |
|---|---|---|
| 100-01 Proje bütçe sapması | oku ×2 → join [proje] → subtract → divide (4 basamak) → xlsx | ESIT |
| 100-02 Ar-Ge personel zaman çizelgesi | oku → group-sum [personel] → divide (4 basamak) → xlsx | ESIT |
| 100-03 Teşvik indirimi | oku → group-sum [proje] → multiply (sabit uydurma 0.35, 2 basamak) → xlsx | ESIT |
| 100-04 Deney tasarımı (tam faktöriyel) | oku → factorial-design (2×3×2 = 12 deney) → xlsx | ESIT |
| 100-05 Ölçüm belirsizliği | oku → uncertainty-budget (özet, k 2.20, 4 basamak) → xlsx | ESIT |
| 100-06 Doğrusal regresyon | oku → linear-regression-baseline → xlsx | ESIT |
| 100-07 TRL takibi | oku ×2 → join [proje] → subtract (trl − hedef) → threshold (alt 0) → xlsx | ESIT |
| 100-08 Proje kritik yolu | oku → critical-path-method → xlsx | ESIT |
| 100-09 Patent süre takibi | oku → date-add-days → filter (≥ 2026-12-19) → filter (≤ 2027-03-19) → sort (text) → xlsx | ESIT |
| 100-10 Kazanılmış değer | oku → earned-value-metrics → xlsx | ESIT |

Sapma ve veri notları:
- 100-01 ve 100-07: iki CSV, iki okuma; karşı tabloda olmayan proje iç birleşimde düşüyor.
- 100-03: uygun harcama süzgeci yok; CSV yalnız uygun satırları taşıyor. Oran sabit, çünkü group-sum oran sütununu düşürürdü. Oran gerçek mevzuat değeri değil.
- 100-07: table-threshold-flag satır başına hedef almıyor; araya subtract eklendi, fark sıfıra göre işaretlendi.
- 100-09: "yaklaşan" iki uçlu bir aralık; table-filter-rows tek koşul aldığı için iki süzme adımı.
- 100-06: beceri yeni x için tahmin vermiyor.
- 100-08: eşit uzunlukta iki kritik yol var; çıktı yolları ayrı göstermiyor.
- 100-10: AC ya da PV sıfır olan satırlarda cpi, spi, eac, vac boş; xlsx'te metin sütunu.
- 100-04: ana etki hesaplanmıyor; seviyeler xlsx'te metin, yalnız deney numarası sayı.
- "100-05" uygulama kimliği kapı desenine düşüyor, kaçınılamaz (önceki sektörlerle aynı not).
- Veriler uydurma. Çıktılar istatistik danışmanlığı, onaylı deney protokolü, teşvik başvurusu, resmî rapor, kalibrasyon sertifikası ya da patent görüşü değildir.

## Bozuk veri durdurma

Bozuk dosyalar `--input ad=@dosya` ile verildi.

| Uygulama | Bozulan hücre | Durduğu adım |
|---|---|---|
| 100-04 | sicaklik ikinci seviyesi 80 → 60 (aynı faktörde yinelenen seviye) | plan (factorial-design) |
| 100-05 | OL-1 cozunurluk dağılımı rectangular → ucgen (bilinmeyen dağılım) | butce (uncertainty-budget) |
| 100-08 | IP-2 öncülü IP-1 → IP-99 (bilinmeyen iş) | kritik_yol (critical-path-method) |

Kapı: GECTI, orta açık 4 (taban: titration-calc ×2, benford-first-digit ×2), yeni bulgu yok (erken kapı ve son kapı).

## Açık noktalar (usta kararı)

- Katalog düzeltmesi: factorial-design'ın katalog tanımı (plan + ana etki) tek göreve indirildi; usta onayı gerekiyor.
- factorial-design: Tasarım'ın kendi eklediği 32 kod noktası sınırı yanıt boyutunu güvenceye almıyor. KUDÜS hesabına göre 12 faktör × 4096 satır × 32 karakterlik seviyelerle yanıt yaklaşık 1,7 MB, 524288 baytlık yanıt sınırını aşıyor; bu durumda ne olacağı tanımsız.
- table-filter-rows tek koşul alıyor; aralık süzmesi için iki adım gerekiyor.
- table-threshold-flag satır başına eşik almıyor.
- Önceki sektörlerden süren: join sessiz düşürme, sort-rows tarih türü yok, xlsx boş hücre ve sondaki sıfır kuralı.
