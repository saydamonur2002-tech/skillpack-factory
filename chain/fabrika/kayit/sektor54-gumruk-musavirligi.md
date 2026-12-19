# Sektör 54: Gümrük müşavirliği

Tarih: 2026-12-18. Dal: katalog-100-sektor. Roller: Tasarım → KUDÜS ve BABİL (birbirini görmeden) → YAHVE hakem. Usta onayı ayrıca (Sektör 1–13 onayı bu sektörü kapsamaz). Paketler imzasız (usta kararı, 2026-12-15).

## Yeni beceriler (0.1.0, hakem PASS ilk koşuda, üretim 0, `uret.py --denetle` ayni)

| Beceri | Vektör | Not |
|---|---|---|
| cif-value-calc | 40 (pytest 40 passed) | CIF = FOB + navlun + sigorta; sigorta ya sütundan ya da oran × (FOB + navlun) (yöntem seçimi; CIF'in %110'u gibi uygulamalar kapsam dışı). Sigorta ve CIF ayrı ayrı half_up yuvarlanır, CIF kesin sigortadan. Tek para birimi varsayımı; döviz ve kıymet düzeltmeleri kapsam dışı. Kaynak: CIF tipi değerlemenin genel tanımı (ABD Census Bureau dış ticaret istatistiği tanımı, BM IMTS 2010); metin alınmadı |
| hs-code-validate | 40 (pytest 40 passed) | Ayıraçlı (nokta/boşluk) kodun biçimi, hane uzunluğu (istekte), kullanılmayan fasıl (istekte) ve bölüm-fasıl aralığı (istekte) denetimi; gerekçe sırası format → length → reserved → chapter. Gerçek HS bölüm tablosu ve tarife cetveli kodda yok. Kaynak: HS tabanlı kodların genel yapısı (USITC HTSUS genel notları, kamu malı); metin alınmadı |
| tax-id-check | 39 (pytest 39 passed) | 10 haneli VKN kontrol hanesi; kamuya açık yaygın yöntem kendi sözlerimizle (konum başına t, katkı, S, k); kırpma yok, biçim bozukluğu satır hatası değil. Kaynak: yaygın yayımlanmış VKN yöntemi, OECD AEOI Türkiye TIN notu (10 hane yapısı) |

## Zincirler

054-01 CIF kıymet hesabı, 054-02 gümrük vergisi ve KDV, 054-03 GTİP biçim doğrulama, 054-04 yerli katkı oranı, 054-05 antrepo kalış süresi,
054-06 döviz kuru çevrimi, 054-07 gümrük beyannamesi, 054-08 gümrük vergisi hesaplayıcı, 054-09 ithalat maliyet hesabı, 054-10 VKN doğrulama: GEÇERLİ, completed, xlsx beklenenle ESIT (10/10).

Taramadan sapma: 054-02, 054-06 ve 054-08'de iki girdi için iki csv-table-read adımı. 054-02 yalnız KDV'yi hesaplıyor; KDV matrahı (CIF + gümrük vergisi) veride hazır veriliyor, çünkü sütun toplama becerisi yok. 054-05'te çıkış ve rapor tarihi tek bitis_tarihi sütununda (date-diff-days satıra göre sütun seçemiyor). 054-09'da kur planda sabit çarpan.

## Bozuk veri durdurma

- 054-01 navlun "438.00$" → `cif` (cif-value-calc).
- 054-05 takvimde olmayan tarih 2026-02-29 → `gun` (date-diff-days).
- 054-08 CIF "5120.00USD" → `vergi` (table-column-multiply).

Kalite kapısı GECTI (runs/054-kapi). Açık iki orta bulgu (titration-calc telefon deseni) önceki sektörden.

## Açık noktalar (usta kararı)

- İç birleştirme sessiz düşürme: 054-02'de oran tablosunda olmayan GTİP'in kalemi, 054-06'da kuru olmayan JPY kalemi, 054-08'de oranı olmayan GTİP'in kalemleri düşüyor; 054-08'de BYN-03 sonuçta hiç görünmüyor. Gümrükte bu, vergisi hesaplanmamış kalemin raporda kaybolması demek (051-04, 052-06, 053-08 ile aynı konu; sol birleştirme ya da eşleşmeyeni bildirme becerisi yok).
- hs-code-validate digits sütunu ayıraçsız yazıyor; 10 ve 12 haneli kodlar 10+ haneli bitişik sayı üretiyor ve depo veri kuralıyla çakışıyor. Bu yüzden 054-03 yalnız 6–8 haneli kodlarla sınandı.
- cif-value-calc ve table-group-sum para birimini denetlemiyor; karışık para birimli satırları toplamayı hiçbir şey engellemiyor (054-01 para birimini grup anahtarına koyarak ayırıyor).
- table-group-sum yuvarlanmış satır değerlerini topluyor (054-09 TL toplamı yuvarlanmış sevkiyat maliyetlerinin toplamı).
- cif-value-calc'ta kimliklerin benzersizliği Tasarım kararı; oran "-0" kabul ediliyor (sözleşmede açık değil).
- Tablo başlığının yalnız boşluktan oluşabilmesi üç sözleşmede de sessiz (tablo.py kabul ediyor).
- Örnek VKN'ler elle kuruldu; gerçek bir mükellefe ait olmadıkları çevrimdışı doğrulanamaz.
- Bütün beyanname, kalem, GTİP, oran, kur ve tutar verileri uydurmadır; hiçbir çıktı gümrük kıymeti tespiti, sınıflandırma kararı ya da vergi görüşü değildir.
