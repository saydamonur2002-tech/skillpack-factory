# Sektör 61: Finansal kiralama (leasing)

Tarih: 2026-12-18. Dal: katalog-100-sektor. Roller: Tasarım → KUDÜS ve BABİL (birbirini görmeden) → YAHVE hakem. Usta onayı ayrıca (Sektör 1–13 onayı bu sektörü kapsamaz). Paketler imzasız (usta kararı, 2026-12-15).

## Yeni beceri (0.1.0, hakem PASS ilk koşuda, üretim 0, `uret.py --denetle` ayni)

| Beceri | Vektör | Not |
|---|---|---|
| ifrs16-lease-liability | 39 (pytest 39 passed) | Dönemlik ödeme planı ve dönemlik iskonto oranından başlangıç kira yükümlülüğü L0 (ilk satırın açılışı) ve itfa tablosu (açılış, faiz, kapanış, iskonto faktörü); ödeme dönem sonu ("end") ya da dönem başı ("start"), aynı işin parametresi. Her sütun kesin değerden ayrı yuvarlanır; bir satırda bir birimlik fark olabilir. Kullanım hakkı varlığı, doğrudan maliyet, teşvik, değişken kira, yeniden ölçüm, muafiyetler, kalıntı değer garantisi ve vergi kapsam dışı. Kaynak: genel bugünkü değer ve itfa tanımları; OMB Circular A-94; 12 CFR 1026 Ek J (kamu malı). IFRS 16/TFRS 16 metni kullanılmadı |

Katalogda bu sektör için ayrılan lease-balloon-payment hiçbir zincirde kullanılmadı.

## Zincirler

061-01 kira ödeme planı, 061-02 leasing hesaplayıcı, 061-03 IFRS 16 kira yükümlülüğü, 061-04 kira gecikme faizi, 061-05 sözleşme bitiş takvimi,
061-06 sektör yoğunlaşması, 061-07 ekipman değer kaybı, 061-08 kiralama mı satın alma mı, 061-09 sözleşme iç verim oranı, 061-10 sigorta yenileme takvimi: GEÇERLİ, completed, xlsx beklenenle ESIT (10/10; 061-08'in iki kitabı da eşit).

Taramadan sapma: 061-01'de girdi tek satır (tek sözleşme), 4–12 satır kuralı tutmuyor; çıktı 6 satır. 061-08'de npv-irr-calc tek nakit akışı sütunu aldığı için iki npv-irr-calc ve iki table-xlsx-write adımı, iki kitap (048-08 örneği gibi). 061-05 ve 061-10'da table-sort-rows'ta tarih türü olmadığından ISO tarih metin olarak sıralandı. 061-06'da group-sum diğer sütunları düşürdüğü için portföy toplamı veride hazır sütun ve ikinci gruplama anahtarı olarak taşındı.

## Bozuk veri durdurma

- 061-03 ödeme "45000TL" → `yukumluluk` (ifrs16-lease-liability).
- 061-04 kira "18000TL" → `faiz` (late-interest-simple).
- 061-07 maliyet "120000TL" → `amortisman` (depreciation-schedule).

Kalite kapısı GECTI (runs/061-kapi; yeni dosyalar git dizinine eklendikten sonra). Açık dört orta bulgu önceki sektörlerden; yeni bulgu yok.

## Açık noktalar (usta kararı)

- Son kapanışın kesin olarak 0 olmaması matematiksel olarak olanaksız; BABİL yine de ArithmeticError koydu, bu INVALID_INPUT değil INTERNAL_ERROR olur.
- Oran dönemlik; yıllıktan çevirme kullanıcının işi. Yanlış oran girilirse beceri bunu fark edemez.
- 061-06: toplam sütununun metni satırlar arasında farklı yazılırsa (200000 ile 200000.00) group-sum grupları böler.
- 061-08: npv-irr-calc boş irr/payback döndürebildiği için xlsx sayı sütunları elle daraltıldı; veriye bağlı kırılganlık.
- table-sort-rows'ta tarih türü yok (061-05, 061-10); ISO biçim dışı tarih yanlış sıralanır.
- 061-10'da 365 gün ekleme takvim yılı yenilemesiyle aynı değil (artık yıl); açıklamada yazılı.
- Kaynak atıfları (OMB A-94, 12 CFR 1026 Ek J) ağsız doğrulanmadı.
- Bütün sözleşme, kira, oran, ekipman, nakit akışı ve tarih verileri uydurmadır; hiçbir çıktı muhasebe, denetim, vergi ya da hukuki görüş değildir; kiralama/satın alma kararı yazılmadı.
