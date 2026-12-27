# Öneri listesi: eylem kökü → katalogdaki beceri

Usta (23 Aralık 2026): "Öneri listesi çıkar". Bu liste **benim önerimdir**: usta onaylı değildir, arşive ya da
arayüze bağlanmadı, hiçbir kararı değiştirmiyor. Makinece okunur hali: `oneri.json`.

## Önce iki bulgu

1. **Kararlı kök araca bağlanamaz; kök bağlanabilir.** Arşivde araç adı kararlı kök (`il`, `bil`, `kar`), ama bir
   kararlı kök birbirinden ilgisiz kökleri taşıyor: `il` ← ile, ilişki, ilgili, ilk, iletişim; `kar` ← karşılaştır,
   karşı, karar, kare, karışım. Bunlara tek bir beceri bağlanamaz. Bağlama kök düzeyinde yapılmalı; bunun için
   arşivdeki yöntem adımlarının kararlı kök yerine kök taşıması gerekir (adım 2'nin kök dizisi; 1.781 tümcenin
   1.462'sinde kök dizisi belli).
2. **Yalnız eylem kökleri araç olur.** Ad kökleri (`bilgi`, `problem`, `sonuç`) işin nesnesi, bağlaçlar (`ve`, `ile`)
   bağdır. Öğrenme çıktılarında tek ayrışımlı sözlerden 94 eylem kökü çıkıyor; aşağıdaki liste onlardan 45'ini
   kapsıyor, 49'una öneri yazmadım (çoğu durum bildiren eylem: `oluş`, `geliş`, `ısın`, `genleş`, `çürü`).

## En önemli sınır

Katalogdaki beceriler belirlenimli veri işleridir; öğrenme çıktılarındaki eylemler ise çoğunlukla öğrencinin
düşünme işidir. Aynı söz iki ayrı şeyi anlatıyor:

| Öğrenme çıktısı | Katalogdaki en yakın beceri | Fark |
| --- | --- | --- |
| "Kütle ve ağırlık kavramlarını karşılaştırabilme" | `text-diff-lines` (iki metnin satır farkı) | kavram karşılaştırma ≠ satır farkı |
| "İhlas suresini … okuyarak yorumlayabilme" | `csv-table-read` (tablo okuma) | anlamaya dönük okuma ≠ dosya okuma |
| "…topladığı bilgileri sınıflandırır ve kaydeder." | `table-csv-write` (tabloyu yazma) | bu yakın: veri verilirse yazar |

Bu yüzden aşağıda "var" demedim, **"aday"** dedim: beceri, eylemin yalnız veri biçiminde verilmiş dar bir halini
yapar.

## Aday: katalogda dar bir karşılığı olan eylemler

Sayı, eylemin geçtiği tümce sayısıdır (yalnız listeyi okumak için; hiçbir kararda kullanılmıyor).

| Eylem kökü | Tümce | Önerilen beceriler | Ne kadarını karşılar |
| --- | --- | --- | --- |
| `belirle` | 153 | `text-extract-dates`, `text-extract-amounts`, `text-extract-emails`, `text-extract-urls`, `keyword-in-context`, `lexicon-label` | yalnız kalıpla belirlenebilen şeyler (tarih, tutar, adres, sözlükteki etiket) |
| `karşılaştır` | 67 | `text-diff-lines`, `percent-change`, `fuzzy-match-levenshtein` | iki metni satır satır, iki sayıyı yüzdeyle, iki sözü harf uzaklığıyla karşılaştırma |
| `bulun` | 61 | `text-search-bm25`, `keyword-in-context` | çoğu tümcede 'tahminde / çıkarımda bulunur' kalıbında geçer; o anlam için karşılık yok |
| `oku` | 43 | `csv-table-read`, `json-table-read`, `sentence-split` | yapılı veriyi okuma, metni tümcelere ayırma; anlamaya dönük okuma değil |
| `kaydet` | 40 | `table-csv-write`, `table-json-write`, `table-markdown-write` | tabloyu dosya biçimine yazma |
| `değiş` | 30 | `percent-change`, `text-diff-lines` | değişimi ölçme; değiştirme değil |
| `sun` | 25 | `data-to-text`, `table-svg-bar-chart`, `table-svg-line-chart`, `table-markdown-write` | veriyi yazıya, çubuk ya da çizgi grafiğe, tabloya dökme |
| `ölç` | 25 | `text-stats`, `expression-evaluate` | metin ölçüleri ve hesap; fiziksel ölçme yok |
| `bul` | 21 | `text-search-bm25`, `keyword-in-context`, `faq-match` | metinde arama; 'tahminde bulunur' anlamı için karşılık yok |
| `dönüş` | 20 | `number-base-convert`, `table-json-write`, `table-csv-write`, `date-format-localize` | bir gösterimi başka gösterime çevirme (sayı tabanı, tablo biçimi, tarih yazımı) |
| `topla` | 17 | `monthly-totals-table`, `text-search-bm25`, `keyword-in-context` | sayı toplama var; 'bilgi toplar' anlamı için yalnız arama ve bağlam gösterme |
| `ayrış` | 16 | `prime-factorize`, `sentence-split` | sayıyı çarpanlara, metni tümcelere ayırma |
| `çöz` | 15 | `linear-system-solve`, `quadratic-solve`, `expression-evaluate` | denklem ve işlem çözme; sözlü problemi kurmaz |
| `ver` | 13 | `data-to-text`, `template-fill` | 'örnek verir', 'karar verir' anlamları için karşılık yok |
| `sor` | 11 | `faq-match` | hazır soru-cevap eşleme; soru üretme yok |
| `araştır` | 8 | `text-search-bm25`, `keyword-in-context` | verilen metinlerde arama; ağda araştırma yok |
| `çık` | 8 | `rule-forward-chain`, `truth-table` | 'çıkarım' için: verilen kurallardan ileri zincirleme, doğruluk tablosu |
| `kur` | 7 | `table-sql-create`, `template-fill` | tablo tanımı kurma, kalıp kurma |
| `yaz` | 6 | `template-fill`, `data-to-text` | kalıbı doldurma, veriden tümce; özgün yazı değil |
| `seç` | 5 | `csv-select-columns`, `keyword-route`, `weighted-priority-sort` | sütun seçme, anahtar söze göre yönlendirme, ağırlıklı sıralama |
| `düzenle` | 5 | `text-normalize`, `text-dedupe-lines`, `json-pretty-format` | biçim düzenleme; içerik düzenleme değil |
| `say` | 2 | `text-stats` | söz, tümce, karakter sayma |
| `çıkar` | 2 | `rule-forward-chain`, `text-extract-dates`, `text-extract-amounts` | kuraldan çıkarım ya da metinden kalıpla çıkarma |
| `ayır` | 2 | `sentence-split`, `prime-factorize` | aynı |
| `göster` | 2 | `table-svg-bar-chart`, `table-svg-line-chart`, `table-markdown-write` | grafik ya da tablo olarak gösterme |
| `aktar` | 1 | `table-json-write`, `table-csv-write` | veriyi biçim değiştirerek aktarma |

## Yok: karşılığı olmayan eylemler

| Eylem kökü | Tümce | Neden |
| --- | --- | --- |
| `yap` | 269 | genel eylem; hangi iş olduğu yanındaki addan anlaşılır ('gözlem yapar', 'sınıflandırma yapabilme') |
| `ol` | 113 | genel eylem |
| `yönet` | 109 | 'süreci yönetir': karşılığı yok |
| `değerlendir` | 102 | yargı ister; belirlenimli karşılığı yok |
| `yansı` | 72 | 'yansıtır': öz değerlendirme; karşılığı yok |
| `incele` | 68 | açık uçlu; karşılığı yok |
| `öner` | 54 | öneri üretme; katalogda 'yapılamaz' kategorisinde |
| `et` | 49 | yardımcı eylem ('ifade eder', 'elde eder') |
| `uyarla` | 48 | yargı ister |
| `dinle` | 39 | ses; karşılığı yok |
| `uygula` | 30 | zincirin kendisi; ayrı beceri değil |
| `izle` | 24 | görüntü; karşılığı yok |
| `yürüt` | 16 | zincirin kendisi |
| `tartış` | 13 | karşılığı yok |
| `paylaş` | 8 | dış paylaşım; beceri ağa çıkmaz |
| `açıkla` | 5 | açıklama üretme; karşılığı yok |
| `eleştir` | 4 | karşılığı yok |
| `düşün` | 4 | karşılığı yok |
| `gönder` | 4 | dış gönderim; beceri ağa çıkmaz |

Toplam geçiş: aday eylemler 605, karşılığı olmayan eylemler 1031. Yani eylem geçişlerinin çoğu, katalogda karşılığı
olmayan eylemlerde (`yap`, `değerlendir`, `yönet`, `yansı`, `incele`, `öner`).

## Öneri yazmadığım 49 eylem kökü

`kullan`, `oluş`, `geliş`, `geçir`, `ulaş`, `üre`, `getir`, `gel`, `karşıla`, `al`, `dayan`, `sür`, `çözün`, `kalkın`, `dolan`, `çürü`, `duy`, `görün`, `ısın`, `sürtün`, `kesiş`, `çalış`, `gerek`, `belirt`, `koş`, `kır`, `karşılaş`, `karış`, `kapsa`, `tanı`, `bil`, `sev`, `dene`, `genleş`, `don`, `kayna`, `ilet`, `katıl`, `öğren`, `kıl`, `başvur`, `birleş`, `dağıl`, `sağla`, `savun`, `anla`, `başla`, `dol`, `sap`

## Bundan çıkan önerim

- **Bağlamayı kök düzeyine taşıyın.** Arşivi kararlı kök yerine kök dizisiyle yeniden kurmak gerekir; bu, adım
  2'deki belirsizliği (319 tümce) geri getirir ama bağlanan araç anlamlı olur.
- **Önce birkaç eylemle başlayın.** En temiz adaylar: `kaydet`, `sun`, `göster`, `aktar`, `say`, `dönüş`, `çöz`.
  Bunlarda beceri, veri verildiğinde eylemin kendisini yapıyor.
- **Düşünme eylemlerini araca bağlamayın.** `değerlendir`, `yorumla`, `öner`, `tartış` için belirlenimli beceri yok;
  model bunlarda "bilmiyorum (araç yok)" demeye devam etmeli.
- Hangi adayın kabul edileceği sizin kararınız; ben hiçbirini bağlamadım.
