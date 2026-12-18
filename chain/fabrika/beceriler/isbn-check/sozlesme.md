# isbn-check 0.1.0 sözleşmesi

Görev: her satırda bir ISBN hücresinin kontrol hanesini doğrular ve sonucu geçerlilik etiketi, algılanan biçim, tiresiz ISBN-13 ve tiresiz ISBN-10 olarak dört yeni sütunla en sona ekler. Kaynak: ISO 2108 (Uluslararası Standart Kitap Numarası) tanımı ve Uluslararası ISBN Ajansı'nın kamuya açık kullanıcı el kitabındaki kontrol hanesi formülleri (atıf bellekten, metin doğrulanmadı; standarttan tablo kopyalanmadı, yalnız aşağıdaki formüller kullanılır).

Girdi: `{"table": ortak tablo, "isbn_column": ad, "valid_label": metin, "invalid_label": metin}`; başka alan yok; dört alan da zorunludur.

Bu beceri tek adımdır: zincirde önceki adım `csv-table-read`, sonraki `table-xlsx-write`. Kip (`mode`, `action`) alanı yoktur; her satır için her zaman aynı dört çıktı üretilir (standart §3). Çıktı resmî ISBN tahsisi ya da kayıt belgesi değildir; numaranın bir yayına verilmiş olduğunu göstermez, yalnız kontrol hanesinin tuttuğunu gösterir. Hiçbir çıktı resmî ISBN tahsisi, matbaa teklifi, telif sözleşmesi ya da eğitim düzeyi belgesi değildir.

## Hücrenin okunması

- ISBN hücresinden yalnız tire (`-`, U+002D) ve boşluk (` `, U+0020) atılır; nerede ve kaç tane olurlarsa olsunlar (baş, son, art arda). Başka hiçbir karakter atılmaz ve dönüştürülmez: nokta, alt çizgi, sekme, bölünmez boşluk (U+00A0), uzun tire (U+2013), `ISBN` öneki yazısı, ASCII dışı rakamlar (tam genişlikli, Arap-Hint vb.) kalır ve hücreyi biçim dışı yapar. Unicode normalleştirme yapılmaz. Tire konumları denetlenmez (`3-67288-443-X` ile `367-288443-X` aynıdır).
- Atmadan sonra kalan dizge (“çekirdek”):
  - tam 10 karakter, ilk 9'u ASCII rakam (`0`–`9`), 10'uncusu ASCII rakam ya da `X` ya da `x` ise biçim **10**'dur;
  - tam 13 karakter ve hepsi ASCII rakam ise biçim **13**'tür;
  - aksi hâlde biçim yoktur (yanlış uzunluk, harf, `X` ilk 9 konumdan birinde, ISBN-13 içinde `X`, boş çekirdek).
- `X`/`x` yalnız ISBN-10'un son hanesinde ve 10 değerinde kabul edilir; büyük ve küçük harf aynı sayılır, çıktıda her zaman büyük `X` yazılır.
- Boş hücre (`""`) ve yalnız tire/boşluktan oluşan hücre girdi hatası değildir: satır `invalid_label` alır, biçim boştur.

## Doğrulama (dᵢ soldan i'nci hanenin değeri, i 1'den başlar)

- ISBN-10: ağırlıklar soldan 10, 9, …, 1; S = Σ (11 − i) × dᵢ (i = 1..10; son hane `X` ise d₁₀ = 10). S mod 11 = 0 ise kontrol hanesi tutar.
- ISBN-13: ağırlıklar soldan 1, 3, 1, 3, …, 1 (tek konum 1, çift konum 3); S = Σ wᵢ × dᵢ (i = 1..13). S mod 10 = 0 ise kontrol hanesi tutar. Ayrıca ilk üç hane `978` ya da `979` olmalıdır (ISBN önek öğesi); başka önekli 13 haneli numara (ör. kontrol hanesi tutan başka bir EAN-13) geçersizdir.
- Geçerli: biçim 10 ve ISBN-10 kontrolü tutar; ya da biçim 13, önek `978`/`979` ve ISBN-13 kontrolü tutar. Bunun dışındaki her hücre (biçim yok, kontrol hanesi tutmuyor, önek yanlış) satırda `invalid_label` alır; bütün girdiyi geçersiz yapmaz.
- Kayıt grubu, yayıncı ve başlık öğelerinin tahsis aralıkları denetlenmez (bölge aralık tablosu gerektirir; kapsam dışı).

## Çeviri

- Kontrol hanesi hesabı: ISBN-10 için ilk 9 hane üzerinden S₉ = Σ (11 − i) × dᵢ (i = 1..9), hane = (11 − S₉ mod 11) mod 11; 10 ise `X`. ISBN-13 için ilk 12 hane üzerinden S₁₂ = Σ wᵢ × dᵢ (i = 1..12), hane = (10 − S₁₂ mod 10) mod 10.
- Geçerli ISBN-10 → `isbn13` = `978` + ilk 9 hane + yeniden hesaplanan ISBN-13 kontrol hanesi; `isbn10` = çekirdek (son hane büyük harfle).
- Geçerli `978` önekli ISBN-13 → `isbn13` = çekirdek; `isbn10` = 4.–12. haneler + yeniden hesaplanan ISBN-10 kontrol hanesi.
- Geçerli `979` önekli ISBN-13 → `isbn13` = çekirdek; `isbn10` = `""` (979 önekli numaranın ISBN-10 karşılığı yoktur).
- Geçersiz satır → `isbn13` = `""`, `isbn10` = `""`.
- Normalize biçimler tiresiz ve boşluksuz yazılır; tire konumu bölge aralık tablosu gerektirdiği için kapsam dışıdır.

## Çıktı

- Girdi tablosunun bütün sütunları ve satırları aynı sırayla korunur; her satırın sonuna sırasıyla şu dört sütun eklenir: `isbn_status`, `isbn_format`, `isbn13`, `isbn10`.
- `isbn_status`: `valid_label` ya da `invalid_label`, birebir. `isbn_format`: `"10"`, `"13"` ya da `""`. Biçim, kontrol hanesi ve önekten bağımsız olarak yalnız çekirdeğin uzunluk ve karakter kuralına göre yazılır (kontrol hanesi tutmayan 13 haneli numara `"13"` ve `invalid_label` alır).
- Başarı satırı: `{"ok":true,"result":{"table":{"columns":[...],"rows":[...]}}}`.
- Satırsız tablo: sütunlar dört ad eklenmiş olarak, `rows` boş dizi.
- Bu becerinin sayısal sonucu yoktur; ondalık metin deseni ve 32 tam basamak sınırı uygulanmaz. ISBN değerleri metin olarak yazılır.

## Geçerli girdi koşulları

- `table` ortak tablodur: `{"columns": [ad, ...], "rows": [[metin, ...], ...]}`; sütun adları boş olmayan, birbirinden farklı JSON dizgileridir; her satır başlık genişliğindedir; her hücre JSON dizgisidir (adı geçmeyen sütunlarda da). Adı geçmeyen sütunların içeriği bunun dışında denetlenmez ve birebir kopyalanır.
- Sütun adı eşleşmesi birebir dizgi eşitliğidir: harf duyarlıdır (`ISBN` ile `isbn` farklıdır), kırpma yapılmaz. Yalnız boşluktan oluşan sütun adı ortak tablo kuralınca geçerli bir addır ve olduğu gibi eşleşir.
- `isbn_column` tabloda vardır. `isbn_status`, `isbn_format`, `isbn13`, `isbn10` adlarından hiçbiri girdi tablosunda yoktur.
- `valid_label` ve `invalid_label` boş olmayan JSON dizgileridir, kırpılmaz ve birebir yazılır; yalnız boşluktan oluşan etiket de kabul edilir; iki etiket birebir farklıdır (`Gecerli` ile `gecerli` farklı sayılır). Bu koşullar satır olmasa da doğrulanır.
- Aynı ISBN'in birden çok satırda geçmesi hata değildir: her satır bağımsız işlenir, satır silinmez ya da birleştirilmez. Aynı JSON nesnesinde yinelenen anahtar standart §5.2 gereği `INVALID_JSON` (çıkış 2) olur.
- ISBN hücresinin içeriği hiçbir zaman bütün girdiyi geçersiz yapmaz; içerik sorunları satır etiketiyle bildirilir. Bütün girdiyi geçersiz yapan durumlar yalnız bu bölümdeki koşullardır.
- Hata: şemaya ya da bu koşullara uymayan girdi `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2.

## Elle hesaplanmış örnekler

Örneklerdeki ISBN'ler uydurmadır, gerçek kitap değildir; yalnız kontrol haneleri doğru seçilmiştir.

Girdi:

```json
{"table":{"columns":["kod","isbn"],"rows":[["K1","3-67288-443-X"],["K2","978-1-14212-395-6"],["K3","979-8-7766-2653-1"],["K4","978 1 14212 395 7"],["K5","978-1-14212-395"],["K6",""],["K7","367288443x"],["K8","4004936821858"]]},"isbn_column":"isbn","valid_label":"geçerli","invalid_label":"geçersiz"}
```

Çıktı (çıkış 0):

```json
{"ok":true,"result":{"table":{"columns":["kod","isbn","isbn_status","isbn_format","isbn13","isbn10"],"rows":[["K1","3-67288-443-X","geçerli","10","9783672884437","367288443X"],["K2","978-1-14212-395-6","geçerli","13","9781142123956","1142123952"],["K3","979-8-7766-2653-1","geçerli","13","9798776626531",""],["K4","978 1 14212 395 7","geçersiz","13","",""],["K5","978-1-14212-395","geçersiz","","",""],["K6","","geçersiz","","",""],["K7","367288443x","geçerli","10","9783672884437","367288443X"],["K8","4004936821858","geçersiz","13","",""]]}}}
```

Hesaplar:

1. K1, geçerli ISBN-10, kontrol hanesi `X`: çekirdek `367288443X`. S = 1×10 + 2×3 + 3×4 + 4×4 + 5×8 + 6×8 + 7×2 + 8×7 + 9×6 + 10×3 = 10 + 6 + 12 + 16 + 40 + 48 + 14 + 56 + 54 + 30 = 286 = 26 × 11 → tutar. ISBN-13'e çeviri: `978367288443`, S₁₂ = 9 + 21 + 8 + 9 + 6 + 21 + 2 + 24 + 8 + 12 + 4 + 9 = 133, hane = (10 − 3) mod 10 = 7 → `9783672884437`.
2. K2, geçerli 978 önekli ISBN-13: çekirdek `9781142123956`. İlk 12 hane için S₁₂ = 9 + 21 + 8 + 3 + 1 + 12 + 2 + 3 + 2 + 9 + 9 + 15 = 94; 13'üncü hane 6 eklenince S = 94 + 6 = 100, 100 mod 10 = 0 → tutar. ISBN-10'a çeviri: 4.–12. haneler `114212395`, S₉ = 10×1 + 9×1 + 8×4 + 7×2 + 6×1 + 5×2 + 4×3 + 3×9 + 2×5 = 10 + 9 + 32 + 14 + 6 + 10 + 12 + 27 + 10 = 130; 130 mod 11 = 9; hane = 11 − 9 = 2 → `1142123952`.
3. K3, geçerli 979 önekli ISBN-13: çekirdek `9798776626531`. S₁₂ = 9 + 21 + 9 + 24 + 7 + 21 + 6 + 18 + 2 + 18 + 5 + 9 = 149; S = 149 + 1 = 150 → tutar. 979 önekli olduğundan `isbn10` boş.
4. K4, kontrol hanesi yanlış: boşluklar atılınca `9781142123957`; S = 94 + 7 = 101, 101 mod 10 = 1 ≠ 0 → geçersiz; biçim `13` (uzunluk ve karakterler uygun), normalize sütunlar boş.
5. K5, yanlış uzunluk: tireler atılınca `978114212395`, 12 karakter → biçim yok, geçersiz.
6. K6, boş hücre: biçim yok, geçersiz; girdi hatası değildir.
7. K7, küçük `x`: K1 ile aynı çekirdek; geçerli, `isbn10` büyük `X` ile yazılır.
8. K8, önek yanlış: `4004936821858` için S = 4 + 0 + 0 + 12 + 9 + 9 + 6 + 24 + 2 + 3 + 8 + 15 + 8 = 100 → mod 10 kontrolü tutar, ama önek `978`/`979` değil → geçersiz, biçim `13`.

Geçersiz girdi örnekleri (hepsi `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2):

- `valid_label` ile `invalid_label` ikisi de `"geçerli"` (satırsız tabloda da).
- `isbn_column` `"ISBN"` ama tablodaki ad `"isbn"` (harf duyarlı).
- Girdi tablosunda `isbn13` adlı sütun zaten var.
- Bir hücre JSON dizgisi değil (ör. `["K1", 3672884437]` satırındaki sayı).
- Fazladan alan (ör. `"mode"`) ya da eksik `invalid_label`.

## Belirlenimlilik

Hesap yalnız tam sayı aritmetiğidir; kayan nokta kullanılmaz. Saat, yerel ayar, ortam değişkeni ya da işletim sistemi çıktıyı etkilemez; aynı girdi her işletim sisteminde bayt bayt aynı çıktıyı verir.
