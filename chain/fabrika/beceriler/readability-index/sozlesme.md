# readability-index 0.1.0 sözleşmesi

Görev: her satırda Türkçe bir metnin hece, kelime ve cümle sayısını sayar, Ateşman okunabilirlik puanını hesaplar ve dört yeni sütun olarak en sona ekler. Kaynak: Ateşman, E. (1997), "Türkçede okunabilirliğin ölçülmesi", Dil Dergisi (Ankara Üniversitesi TÖMER) (atıf bellekten, doğrulanmadı); yaygın yayımlanmış formül: puan = 198.825 − 40.175 × (hece / kelime) − 2.610 × (kelime / cümle). Kod kopyalanmaz; yalnız formül ve aşağıdaki sayım tanımları kullanılır.

Girdi: `{"table": ortak tablo, "text_column": ad, "decimals": 0–8 tam sayı}`; başka alan yok; üç alan da zorunludur.

Bu beceri tek adımdır: zincirde önceki adım `csv-table-read`, sonraki `table-xlsx-write`. Kip (formül seçen) alanı yoktur (standart §3): yalnız Ateşman formülü uygulanır. İngilizce Flesch puanı kapsam dışıdır: İngilizce hece sayımı sözlüksüz belirlenimli yapılamaz. Puan aralığı sınırlanmaz (eksi ya da 100 üstü olabilir); yorum bandı (kolay/zor, sınıf düzeyi) verilmez, kapsam dışıdır. Hiçbir çıktı resmî ISBN tahsisi, matbaa teklifi, telif sözleşmesi ya da eğitim düzeyi belgesi değildir.

## Karakter kümeleri (kapalı küme; Unicode sınıflarına bakılmaz)

- Sesli harf (22 kod noktası): `a e ı i o ö u ü â î û` ve büyükleri `A E I İ O Ö U Ü Â Î Û` (ı U+0131, İ U+0130, â U+00E2, î U+00EE, û U+00FB, Â U+00C2, Î U+00CE, Û U+00DB). Büyük ve küçük biçim aynı sayılır; `I`/`ı` ve `İ`/`i` ayrı kod noktalarıdır ama dördü de seslidir. Harf dönüştürme (küçültme) yapılmaz.
- Harf: ASCII `A`–`Z`, `a`–`z`; `ç ğ ı ö ş ü Ç Ğ İ Ö Ş Ü`; `â î û Â Î Û`. Bu küme dışındaki harfler (ör. `é`, `ß`, Kiril, Yunan) harf sayılmaz; sesli de sayılmaz.
- Rakam: yalnız ASCII `0`–`9`.
- Ayırıcı (boşluk): U+0020 boşluk, U+0009 sekme, U+000A satır sonu, U+000D satır başı, U+00A0 bölünmez boşluk. Başka karakter ayırıcı değildir.
- Cümle sonu işareti: `.` (U+002E), `!` (U+0021), `?` (U+003F), `…` (U+2026).
- Birleşik işaret: U+0300–U+036F aralığındaki kod noktaları. Metin hücrelerinden herhangi birinde bu aralıkta bir kod noktası varsa bütün girdi geçersizdir (ayrışık `ö`, `i̇` gibi yazımlar sayımı sessizce bozacağından). Unicode normalleştirme yapılmaz.
- Bunların dışındaki her karakter (kesme işareti `'` ve `’`, tire, tırnak, parantez, virgül, emoji vb.) “diğer” karakterdir: kelimeyi bölmez, kelime yapmaz, hece ya da cümle saymaz.

## Sayım (her satırda ayrı)

- Hece = metindeki sesli harf sayısı (Türkçede her hecede tek sesli vardır). Her sesli kod noktası 1 hecedir; art arda iki sesli (`saat`) 2 hecedir.
- Kelime: metin ayırıcılarda bölünür; boş olmayan her parça, en az bir harf ya da rakam içeriyorsa 1 kelimedir. Yalnız noktalama ya da diğer karakterlerden oluşan parça (`—`, `...`, `?!`) kelime değildir. Kesme işaretli parça (`Ankara'da`) ve tireli parça (`iyi-kötü`) tek kelimedir. Bitişik noktalama kelimenin parçasıdır (`uyudu.` 1 kelime).
- Rakamlı kelime: rakam içeren parça kelime sayılır; rakamlar sesli olmadığından heceye katkısı 0'dır (`3` → 1 kelime, 0 hece). Sayılar okunuşa çevrilmez.
- Cümle: metin soldan sağa taranır; son cümle sınırından (ya da metin başından) beri en az bir harf ya da rakam görülmüşse bir cümle sonu işareti bir cümleyi kapatır; görülmemişse işaret yok sayılır. Böylece art arda işaretler (`...`, `…`, `?!`, `!!!`, aralarında yalnız boşluk ya da diğer karakter olan `. . .`) tek sınırdır. Metin sonunda, son sınırdan beri harf ya da rakam görülmüşse son parça da 1 cümledir (sonda noktalama gerekmez).
- Kısaltma ve ondalık sayı ayrımı yoktur: `Dr.` içindeki nokta, `3.14` içindeki nokta da cümle sınırıdır. Kelime boşlukla, cümle işaretle ayrıldığından boşluksuz `evet...hayır` 1 kelime ama 2 cümledir.
- Kelime sayısı 0 olması ile cümle sayısı 0 olması aynı durumdur (harf ya da rakam yok): boş metin, yalnız ayırıcı, yalnız noktalama.

## Puan

- K = kelime, C = cümle, H = hece. K > 0 ise puan = 198825/1000 − (40175/1000) × (H/K) − (261/100) × (K/C), kesin kesirle (kayan nokta yok).
- Puan `decimals` kesir basamağına `half_up` ile yuvarlanır (tam yarıda sıfırdan uzağa: `110.645`→`110.65`, `-1.235`→`-1.24`) ve her zaman tam `decimals` kesir basamağıyla yazılır (`decimals` 0 ise nokta yazılmaz); negatif sıfır yazılmaz (`-0.00` yerine `0.00`).
- K = 0 (dolayısıyla C = 0) ise girdi hatası değildir: `syllables` `"0"`, `words` `"0"`, `sentences` `"0"`, `atesman_score` `""` (boş hücre; puan tanımsız).
- Sonuç 32 tam basamak sınırı: yazılan puan ya da sayılardan biri 32 tam basamağı aşarsa bütün girdi geçersizdir (standart girdi bayt sınırı içinde bu oluşmaz; kural yine bağlayıcıdır).

## Çıktı

- Girdi tablosunun bütün sütunları ve satırları aynı sırayla korunur; her satırın sonuna sırasıyla `syllables`, `words`, `sentences`, `atesman_score` eklenir.
- Sayılar ondalık noktasız tam sayı metnidir. Puan yukarıdaki biçimdedir.
- Başarı satırı: `{"ok":true,"result":{"table":{"columns":[...],"rows":[...]}}}`.
- Satırsız tablo: sütunlar dört ad eklenmiş olarak, `rows` boş dizi.

## Geçerli girdi koşulları

- `table` ortak tablodur: `{"columns": [ad, ...], "rows": [[metin, ...], ...]}`; sütun adları boş olmayan, birbirinden farklı JSON dizgileridir; her satır başlık genişliğindedir; her hücre JSON dizgisidir (adı geçmeyen sütunlarda da). Adı geçmeyen sütunların içeriği bunun dışında denetlenmez ve birebir kopyalanır (birleşik işaret kuralı yalnız `text_column` hücrelerine uygulanır).
- Sütun adı eşleşmesi birebir dizgi eşitliğidir: harf duyarlıdır (`Metin` ile `metin` farklıdır), kırpma yapılmaz. Yalnız boşluktan oluşan sütun adı ortak tablo kuralınca geçerli bir addır ve olduğu gibi eşleşir.
- `text_column` tabloda vardır; `syllables`, `words`, `sentences`, `atesman_score` adlarından hiçbiri girdi tablosunda yoktur.
- `decimals` 0–8 arası JSON tam sayısıdır (`2.0`, `"2"`, `true`, `9`, `-1` geçersiz) ve satır olmasa da doğrulanır.
- Metin hücresi herhangi bir JSON dizgisidir (boş da olabilir); kırpılmaz.
- Aynı metnin birden çok satırda geçmesi hata değildir: her satır bağımsız hesaplanır. Aynı JSON nesnesinde yinelenen anahtar standart §5.2 gereği `INVALID_JSON` (çıkış 2) olur.
- Hata: şemaya ya da bu koşullara uymayan girdi `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2.

## Elle hesaplanmış örnekler

Metinler uydurmadır.

Girdi:

```json
{"table":{"columns":["no","metin"],"rows":[["1","Kedi bahçede uyudu."],["2","Kuşlar uçtu. Yağmur yağdı! Sen ne yaptın?"],["3","Ankara'da kar yağdı."],["4","Bugün hava güzel"],["5","Gel… Gerçekten mi?! Evet..."],["6","Saat 3 oldu."],["7","  ... ?"]]},"text_column":"metin","decimals":2}
```

Çıktı (çıkış 0):

```json
{"ok":true,"result":{"table":{"columns":["no","metin","syllables","words","sentences","atesman_score"],"rows":[["1","Kedi bahçede uyudu.","8","3","1","83.86"],["2","Kuşlar uçtu. Yağmur yağdı! Sen ne yaptın?","12","7","3","123.86"],["3","Ankara'da kar yağdı.","7","3","1","97.25"],["4","Bugün hava güzel","6","3","1","110.65"],["5","Gel… Gerçekten mi?! Evet...","7","4","3","125.04"],["6","Saat 3 oldu.","4","3","1","137.43"],["7","  ... ?","0","0","0",""]]}}}
```

Hesaplar:

1. Tek cümle, “Kedi bahçede uyudu.”: hece Kedi 2 + bahçede 3 + uyudu 3 = 8; kelime 3; cümle 1. Puan = 198.825 − 40.175 × 8/3 − 2.610 × 3 = 198.825 − 107.1333… − 7.83 = 50317/600 = 83.8616… → `83.86`.
2. Çok cümle: Kuşlar 2, uçtu 2, Yağmur 2, yağdı 2, Sen 1, ne 1, yaptın 2 → hece 12; kelime 7; cümle 3 (`.`, `!`, `?`). Puan = 198.825 − 40.175 × 12/7 − 2.610 × 7/3 = 198.825 − 68.8714… − 6.09 = 173409/1400 = 123.8635… → `123.86`.
3. Kesme işaretli: `Ankara'da` tek kelime, 4 hece; kar 1; yağdı 2 → hece 7; kelime 3; cümle 1. Puan = 198.825 − 40.175 × 7/3 − 7.83 = 198.825 − 93.7416… − 7.83 = 7294/75 = 97.2533… → `97.25`.
4. Sonda noktalama yok: Bugün 2, hava 2, güzel 2 → hece 6; kelime 3; son parça 1 cümle. Puan = 198.825 − 40.175 × 2 − 2.610 × 3 = 198.825 − 80.35 − 7.83 = 110.645 tam yarı → `half_up` ile `110.65` (`decimals` 0 olsaydı `111`).
5. Art arda noktalama: kelimeler `Gel…`, `Gerçekten`, `mi?!`, `Evet...` → 4; hece 1 + 3 + 1 + 2 = 7; cümle: `…` 1, `?!` tek sınır 2, `...` tek sınır 3 → 3. Puan = 198.825 − 40.175 × 7/4 − 2.610 × 4/3 = 198.825 − 70.30625 − 3.48 = 100031/800 = 125.03875 → `125.04`.
6. Rakamlı kelime: Saat 2, `3` 0, oldu 2 → hece 4; kelime 3; cümle 1. Puan = 198.825 − 40.175 × 4/3 − 7.83 = 82457/600 = 137.4283… → `137.43`.
7. Kelimesiz metin `  ... ?`: harf ya da rakam yok → 0, 0, 0 ve boş puan.

Geçersiz girdi örnekleri (hepsi `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2):

- Metin hücresinde birleşik işaret: `"go"` + U+0308 + `z"` (ayrışık ö).
- `decimals` `"2"` ya da `9` (satırsız tabloda da).
- `text_column` `"Metin"`, tablodaki ad `"metin"`.
- Girdi tablosunda `words` adlı sütun zaten var.
- Fazladan alan (ör. `"formula"` ya da `"mode"`).

## Belirlenimlilik

Sayım kapalı karakter kümeleriyle, puan kesin kesirle hesaplanır; kayan nokta, yerel ayar ve Unicode sürümüne bağlı sınıflandırma kullanılmaz. Aynı girdi her işletim sisteminde bayt bayt aynı çıktıyı verir.
