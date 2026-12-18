# Sektör 57: Mevduat

Tarih: 2026-12-18. Dal: katalog-100-sektor. Roller: Tasarım → KUDÜS ve BABİL (birbirini görmeden) → YAHVE hakem. Usta onayı ayrıca (Sektör 1–13 onayı bu sektörü kapsamaz). Paketler imzasız (usta kararı, 2026-12-15).

## Yeni beceriler (0.1.0, hakem PASS ilk koşuda, üretim 0, `uret.py --denetle` ayni)

| Beceri | Vektör | Not |
|---|---|---|
| compound-interest | 40 (pytest 40 passed) | Dönemsel bileşik faizle vade sonu değeri, toplam faiz ve efektif yıllık oran; isteğe bağlı dönem sonu katkı (sıradan anüite). Sıklık istekte ya da sütunda (1–365), yıl 0–100 tam sayı. Faiz kesin vade sonundan bulunur. BABİL büyük üsler için 1 + i'yi tam sayı çifti olarak tutuyor (en kötü satır yaklaşık 0,1 s). Kaynak: bileşik faiz ve anüite gelecek değer tanımları; Investor.gov açıklaması ve 12 CFR Part 1030 Ek A (kamu malı); metin alınmadı |
| deposit-interest-net | 40 (pytest 40 passed) | Basit faizle brüt faiz (360 ya da 365 gün tabanı), stopaj (oran istekte ya da sütunda) ve net faiz; üçü ayrı yuvarlanır, net kesin brütten bulunur. Gerçek stopaj tarifesi kodda yok. Kaynak: basit faiz tanımı; 12 CFR Part 1030 Ek A (kamu malı); metin alınmadı |

## Zincirler

057-01 net faiz getirisi, 057-02 mevduat faiz hesaplayıcı, 057-03 bileşik faiz hesabı, 057-04 banka ekstresi analizi, 057-05 birikim hedefi,
057-06 enflasyona göre reel getiri, 057-07 kişisel bütçe, 057-08 günlük faiz tahakkuku, 057-09 sigorta kapsamı, 057-10 faiz oranı karşılaştırması: GEÇERLİ, completed, xlsx beklenenle ESIT (10/10).

Taramadan sapma: 057-06'da iki girdi için iki csv-table-read adımı; büyüme çarpanları (1 + oran) veride hazır, sabit 1 table-column-subtract'ın sabit çıkanıyla. 057-08'de yil_kesri 10 kesirli olduğu için xlsx'te metin hücresi. 057-05 hedef tutarla karşılaştırmıyor (taramada eşik becerisi yok).

## Bozuk veri durdurma

- 057-01 gün "32 gün" → `hesapla` (deposit-interest-net).
- 057-03 sıklık "üç aylık" → `hesapla` (compound-interest).
- 057-05 katkı "1000TL" → `hesapla` (compound-interest).

Kalite kapısı GECTI (runs/057-kapi). Açık iki orta bulgu (titration-calc telefon deseni) önceki sektörden.

## Açık noktalar (usta kararı)

- deposit-interest-net'te yuvarlanmış brüt − yuvarlanmış stopaj, yuvarlanmış netten 0.01 farklı olabiliyor (057-01 MV-02 ve MV-04). Bu sözleşmede bilerek seçildi; muhasebe tutarlılığı mı kesin değer mi, usta kararı.
- compound-interest'te ara değerler için boyut ya da süre sınırı yok; 64 KB'lık çok satırlı bir girdide (m = 365, 100 yıl) toplam süre dakikalara çıkabilir (BABİL ölçümü). Sözleşmeye performans kuralı eklenmedi.
- compound-interest katkı sıklığını bileşik sıklığına eşit sayıyor; aylık katkı ile üç aylık bileşik gibi karışık durumlar kapsam dışı.
- İç birleştirme sessiz düşürme: 057-06'da enflasyon tablosunda olmayan 2026 dönemi düşüyor (051-04, 052-06, 053-08, 054, 056-06 ile aynı konu).
- table-group-sum toplanan sütunda boş hücreye izin vermiyor; ekstre ve bütçede "boş taraf" 0.00 ile dolduruldu. Kesir basamağı kuralının sütun başına mı grup başına mı olduğu sözleşmede açık değil.
- day-count-accrual yıl kesri (10 kesir) ile table-xlsx-write sayı deseni (8 kesir) zincirde uyumsuz (056-08 ile aynı).
- table-sort-rows'ta 0.45 ve 0.4500 eşit sayılıp girdi sırası korunuyor; bu sözleşmede açıkça yazılı değil, "1.0 = 1" ve kararlılık kurallarından çıkıyor.
- Sondaki satır sonu ("0.15\n") için şemanın `$` deseni satır sonundan önce eşleşebiliyor; KUDÜS bunu vektörsüz not etti.
- Bütün mevduat, oran, stopaj, enflasyon, bütçe ve eşik verileri uydurmadır, BDDK, TCMB, TMSF ya da vergi mevzuatından alınmadı; hiçbir çıktı yatırım, vergi ya da hukuki görüş değildir.
