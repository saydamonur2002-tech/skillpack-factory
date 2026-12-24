# Tek kökten söz dizisi: "ol"

Usta (23 Aralık 2026) bağlantıyı verdi: "Al bunu kullan".

| Alan | Değer |
| --- | --- |
| Kitap | Hasan Bacanlı, *Türkçe Mübarek Bir Dildir*, Doğu Kütüphanesi, 1. baskı, İstanbul 2022 |
| Erişilen | https://www.scribd.com/document/803433862/Turkce-Mubarek-Bir-Dildir — kitabın ilk 16 sayfası (epigraflar, yazar, künye, içindekiler, önsöz) |
| Telif | Künye sayfası: "Bu kitabın bütün yayın hakları … Doğu Kütüphanesi yayınevine aittir." |

Kitabın metni depoya konmadı. Erişilen 16 sayfada asıl bölümler ("Türkçenin Dilbilgisi", "Sözlük") **yok**; yalnız
başlıkları içindekiler sayfasında görünüyor. Kullanılan tek yer 3. sayfadaki söz dizisidir (alıntı):

> O! Ol! Olmaz! Olmaz olmaz! Olmaz olsun! Olur. Olsun. Olur olmaz. Olur olur. Olmuş olsun. Olamaz. Olmamış olsun.
> Olabilir. Oldu mu? Oldu. Olmuş. Olmuş olmuştur. Olmuş olmuş. Olmamış. Olduysa olmuştur. Olmadıysa olmaz.
> Olmazsa olmasın. Olursa olsun. Olmuş olabilir. Olmamış olamaz. Olsun olsun. Olan oldu. …

Okumam (kitap bu sayfada açıklama yazmıyor): `O` ve `mu` dışındaki bütün sözler tek kökten, `ol`dan, yalnız
ekler değiştirilerek kurulmuştur. 44 söz, 25 farklı yazılış; `ol`dan kurulan 23 farklı yazılış.

## Sonuç (23 Aralık 2026)

**Ayırıcı:** `ol`dan kurulan 23 yazılışın 23'ünde kökü `ol` (eylem) olan bir ayrışım çıkıyor.
`Olmadıysa` → `ol` + `ma` + `dı` + `ysa`; `olmuştur` → `ol` + `muş` + `tur`; `Olabilir` → `ol` + `abil` + `ir`.

**Seçim ölçüsü (en az ekli ayrışım) ile:** kök 23 yazılışın yalnız 14'ünde `ol` çıkıyor.

| Yazılış | Ölçünün verdiği | Neden |
| --- | --- | --- |
| `Olamaz`, `olamaz`, `Oldu`, `oldu`, `Olsun`, `olsun`, `olur` (7) | kök sözün kendisi, eksiz | Kaynak sözlükte bu biçimler ayrıca kalıplaşmış söz olarak da kayıtlı (`olamaz` sıfat, `olsun` bağlaç…). Eksiz kayıt her zaman "en az ekli"dir ve `ol` + ek ayrışımını yener. |
| `Olur`, `Olursa` (2) | seçim yok (kök belirsiz) | Hem `olur` hem büyük harfli `Olur` (özel ad) kaydı var. |
| Kalan 14 | kök `ol` | 10'unda tek ayrışım, 4'ünde ek ilişkisi belirsiz (`olmasın`: emir / istek). |

Yani "en az ekli" ölçüsü, sözlükte kalıplaşmış biçimi varsa kökü gizliyor; "kök ve ek ayrı" ile çelişiyor.
Ölçüyü değiştirmedim; karar ustanındır (`chain/egitim/EGITIM.md`, karar listesi).

**Kararlı kök ile (sonradan eklendi):** `kokses-ayir` adayların kökünü kararlı köke indirince 23 yazılışın
23'ü `ol` çıkıyor (`kaynak/kokses.md`, test `Kokses.test_ol_dizisi_tek_kararli_koke_iner`).

Sınama: `test_leibniz.py` içindeki `OlDizisi` sınıfı (23 yazılışın her birinde `ol` eylem kökü bulunur).
