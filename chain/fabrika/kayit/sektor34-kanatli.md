# Sektör 34: Kanatlı yetiştiriciliği

Tarih: 2026-12-15. Dal: katalog-100-sektor. Roller: Tasarım → KUDÜS ve BABİL (birbirini görmeden) → YAHVE hakem. Usta onayı ayrıca (Sektör 1–13 onayı bu sektörü kapsamaz).

## Yeni beceriler (0.1.0, hakem PASS ilk koşuda, `uret.py --denetle` ayni)

| Beceri | Vektör | Not |
|---|---|---|
| epef-calc | 40 | Yaşama gücü % = canlı/konulan×100; FCR = yem/(canlı×ağırlık); EPEF = L×ağırlık×100/(yaş×FCR); üçü de kesin kesirden half_up; canlı 0 geçersiz; sabit adlı livability, fcr, epef |
| poultry-ventilation-rate | 40 | Q = N × W^0.75 × (k_min + k_temp × max(0, T − T_base)); k_min, k_temp, t_base metin parametre, gömülü katsayı yok; W^0.75 decimal prec 50 HALF_EVEN, ln/exp ile 10 adımlık sabit işlem sırası; half_up yalnız son adımda; ventilation_m3h |
| thi-index | 40 | THI = (1.8T + 32) − (0.55 − 0.0055·RH)(1.8T − 26) (NRC 1971 genel denklemi); RH yüzde; kesin kesir, half_up; sınıflama zincirde |

Katalogda bu sektör için kullanılmayan yeni beceri yok.

## Tasarım düzeltmesi (kilitten önce)

KUDÜS epef-calc sözleşmesinde bir çelişki bildirdi: "Hesap yolu"ndaki ayraç içi eşitlik canlı × ağırlık² × 10000 / (konulan × yaş × yem) diyordu, bağlayıcı 1–3. adımlar canlı² veriyor. Tasarım yeniden hesaplayıp yalnız o eşitliği düzeltti; adımlar ve örnekler değişmedi. BABİL zaten 1–3. adımları uygulamıştı. Ardından kilit ve hakem.

poultry-ventilation-rate testleri ilk koşuda kota kesintisiyle yarıda kaldı; KUDÜS yeniden koşup bütün beklenenleri baştan hesapladı (değişen beklenen yok), bir vektörü değiştirdi.

## Zincirler (hepsi GEÇERLİ, completed, xlsx beklenenle ESIT)

034-01 FCR ve EPEF, 034-02 kümülatif ölüm, 034-03 ağırlık tahmini, 034-04 kümes performansı, 034-05 aşı takvimi,
034-06 kümes havalandırma, 034-07 büyüme eğrisi sapması, 034-08 karkas randımanı, 034-09 ısı stresi indeksi, 034-10 kümes yönetimi.

Taramadan sapma:
- 034-07: iki girdi olduğu için csv-table-read iki kez.
- 034-10: group-count group-sum çıktısında kümes başına dönem sayısını veriyor; yem ve ölüm toplamları son tabloya ulaşmıyor (group-count yalnız anahtar ve sayımı bırakıyor).

## Bozuk veri durdurma

- 034-01 canlı 0 → `verim`.
- 034-06 ortalama ağırlık 0 → `debi`.
- 034-09 nem %120 → `indeks`.

Kalite kapısı GECTI: 034-01, 034-06, 034-09.

## Açık noktalar (usta kararı)

- 034-10: kümes bazında hem sayım hem toplam isteniyorsa join adımı gerekir (listede yok).
- 034-02: table-running-total satırları sıralamıyor; girdinin kümes içinde gün sırasında olması kullanıcıya bırakılıyor.
- 034-05: tarih türü sıralama yok; YYYY-MM-DD metin sırasıyla doğru sıralanıyor.
- 034-09: THI'nin stres sınıflaması zincirde yok; istenirse bucketize ya da threshold-flag eklenir.
- poultry-ventilation-rate: d = −0 için 5. adımın yazımı ile ayracı farklı (çıkışa etkisi yok); sözleşme 0.1.1'de netleştirilebilir.
- Ajanların bildirdiği sözleşme boşlukları (veri bunlara dayanmıyor): table-xlsx-write sayı hücresi yazımı ("20000.0", "2.40"); join/divide/subtract/group-sum'da adı geçmeyen sütunların denetimi; csv-table-read satır sonu boş alan örneği.
- Bütün parti, kümes, ağırlık, yem, ölüm, aşı, katsayı, sıcaklık ve nem verileri uydurma örnektir; ırk kataloğu ya da üretici kılavuzu değeri kullanılmadı. Kaynaklar ağsız ortamda doğrulanamadı.
