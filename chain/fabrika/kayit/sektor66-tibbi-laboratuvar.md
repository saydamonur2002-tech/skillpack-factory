# Sektör 66: Tıbbi laboratuvar

Tarih: 2026-12-18. Dal: katalog-100-sektor. Roller: Tasarım → KUDÜS ve BABİL (birbirini görmeden) → YAHVE hakem. Usta onayı ayrıca (Sektör 1–13 onayı bu sektörü kapsamaz). Paketler imzasız (usta kararı, 2026-12-15).

## Yeni beceriler (0.1.0, hakem PASS ilk koşuda, üretim 0, `uret.py --denetle` ayni)

| Beceri | Vektör | Not |
|---|---|---|
| westgard-rules | 40 (pytest 40 passed) | Tek kontrol materyalinin sıralı ölçümlerinde z = (değer − mean)/sd kesin kesirle; 1-2s, 1-3s, 2-2s, R-4s, 4-1s, 10x kuralları kesin z ile ve kesin sınırla (|z| = 2 aşmaz). z = 0 10x dizisini bozar. İhlal diziyi tamamlayan satıra sabit sırayla yazılır; durum accept/warning/reject. R-4s yalnız aynı düzeyin ardışık iki ölçümü; çok düzeyli kurallar ve mean/sd tahmini kapsam dışı. Kaynak: Westgard, Barry, Hunt, Groth çok kurallı şeması (Clinical Chemistry 1981; atıf bellekten, doğrulanmadı); metin alınmadı |
| egfr-ckd-epi | 40 (pytest 40 passed) | CKD-EPI 2021 kreatinin denklemi, ırk katsayısı yok: 142 × min(Scr/κ,1)^α × max(Scr/κ,1)^−1.200 × 0.9938^yaş × (kadında 1.012). Kesirli üsler decimal prec 50 ile exp(y × ln x), işlem sırası sabit; sonuç half_up. Yaş 18–120, cinsiyet etiketleri istekte. Çocuk denklemi, sistatin C, µmol/L ve evreleme kapsam dışı. Kaynak: Inker ve ark., N Engl J Med 2021 (katsayılar olgu; bellekten, makaleyle karşılaştırılmadı) |
| acid-base-interpret | 40 (pytest 40 passed) | pH, pCO2, HCO3 sabit normal aralıklarla (uçlar dahil) 10 satırlık karar tablosundan birincil sınıf; beklenen kompanzasyon kesin kesirle ±2: Winter formülü, metabolik alkalozda 40 + 0.7 × (HCO3 − 24), solunumsal bozuklukta akut/kronik satır sütunundan (asidoz 1 ya da 7/2, alkaloz 2 ya da 5 mmol/L her 10 mmHg). Kompanzasyon expected/below_expected/above_expected; normal ve mixed sınıfta boş. Anyon açığı, delta oranı, oksijenasyon kapsam dışı. Kaynak: genel asit-baz fizyolojisi, Winter formülü (Albert, Dell, Winters 1967); atıf bellekten, doğrulanmadı |

## Zincirler

066-01 referans aralığı, 066-02 Westgard, 066-03 sonuç çıkış süresi, 066-04 eGFR, 066-05 birim dönüşümü,
066-06 kritik değer, 066-07 kan gazı, 066-08 doğrusal kalibrasyon, 066-09 laboratuvar envanteri, 066-10 numune red oranı: GEÇERLİ, completed, xlsx beklenenle ESIT (10/10).

Taramadan sapma: 066-01'de table-threshold-flag satıra bağlı eşik almadığı için iki table-column-subtract (değer − alt, değer − üst) ve iki işaret. 066-06'da aynı nedenle iki çıkarma ve bir bölme (konum = (değer − alt kritik)/(üst − alt), 0–1 eşiği); kesin ve yuvarlanmış oranın aynı yanda kaldığı veri seçildi. 066-03 gün düzeyinde (saat yok). 066-05'te unit-convert tek büyüklük istediği için molar dönüşüm (mg/dL → mmol/L) yerine kütle derişimi (mg/dL → g/L). 066-10'da iki table-group-count (servis; servis + durum) ve table-join; reddi olmayan servis yalnız kabul satırıyla görünür.

## Bozuk veri durdurma

- 066-02 değer "120mg" → `denetle` (westgard-rules).
- 066-04 yaş "17" → `hesapla` (egfr-ckd-epi).
- 066-07 pH "-7.26" → `yorumla` (acid-base-interpret).

Kalite kapısı GECTI (runs/066-kapi; yeni dosyalar git dizinine eklendikten sonra). Açık dört orta bulgu önceki sektörlerden; yeni bulgu yok.

## Açık noktalar (usta kararı)

- table-threshold-flag yalnız sabit eşik alıyor; satıra bağlı referans ve kritik sınırlar için çıkarma ve bölme ekleniyor. Satır bazlı eşik becerisi (ya da mevcut becerinin yeni sürümü) usta kararı.
- table-threshold-flag yuvarlanmış metni karşılaştırıyor; 066-06'da sınıra çok yakın oran yanlış yana düşebilir.
- Laboratuvara özgü molar birim dönüşümü (analite göre mol kütlesi) yok.
- Saat çözünürlüğünde süre (sonuç çıkış süresi) yok.
- westgard-rules: ara değer (değer − mean) için 32 basamak kuralı yok, yalnız yazılan z sınırlı (KUDÜS notu). egfr-ckd-epi ve acid-base-interpret'te 32 basamak taşma kuralına geçerli girdiyle ulaşılamıyor (ölü dal).
- Tasarım rolü yazım kalıbı için diğer sözleşmeler üzerinde bir kez grep çalıştırdı (kod dosyaları açılmadı).
- Bütün kaynak atıfları bellekten; katsayılar yayınla karşılaştırılmadı.
- Hiçbir çıktı tıbbi tanı, klinik karar, sonuç onayı, akreditasyon denetimi ya da tedavi önerisi değildir; sözleşmelerde ve plan açıklamalarında yazılı. Referans, kritik ve stok sınırları uydurmadır.
