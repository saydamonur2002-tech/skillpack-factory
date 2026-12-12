# voltage-divider 0.1.0 sözleşmesi

Görev: her satırda giriş gerilimi ve iki dirençten (R1 üst, R2 alt) yüksüz gerilim bölücünün çıkış gerilimini ve bölücüden geçen akımı hesaplar ve iki yeni sütun olarak en sona ekler. Kaynak: Ohm yasası ve seri dirençlerden türetilen gerilim bölücü bağıntısı Vout = Vin · R2 / (R1 + R2), I = Vin / (R1 + R2); kamuya açık temel devre tanımı (ör. ABD Donanması eğitim belgesi NAVEDTRA 14173, NEETS Module 1, seri devreler ve gerilim bölücüler; ABD hükümeti belgesi, kamu malı). Belirli bir yazılımdan kod ya da tablo alınmamıştır.

Girdi: `{"table": ortak tablo, "vin": {"column": ad} | {"constant": ondalık metin}, "r1": {"column": ad} | {"constant": ondalık metin}, "r2": {"column": ad} | {"constant": ondalık metin}, "vout_column": ad, "current_column": ad, "vout_decimals": 0–8 tam sayı, "current_decimals": 0–8 tam sayı}`; yedi alanın hepsi zorunlu, başka alan yok; üç kaynak nesnesinde tam olarak bir alan. Sütun olarak verilen adlar (`column` biçimindekiler) birbirinden farklıdır ve tabloda vardır. `vout_column` ile `current_column` birbirinden farklıdır ve ikisi de girdi tablosunda yoktur.

## Anlam ve kapsam

- Bir satır = bir bölücü. Vin: R1'in üst ucuna uygulanan gerilim (ortak uca, toprağa göre); R1: giriş ile çıkış düğümü arasındaki direnç; R2: çıkış düğümü ile ortak uç arasındaki direnç. Vout: R2 üzerindeki gerilim; I: R1 ve R2'den geçen akım (yük akımı yok).
- Birim: gerilim volt, direnç ohm ise akım amperdir. Beceri birim dönüştürmez: R1 ve R2 aynı birimde verilmelidir (bu denetlenemez); kΩ verilirse Vout değişmez, akım mA olur.
- Tek işlev: yalnız bu ileri hesap. Kapsam dışı: hedef gerilim için direnç seçme ya da E serisinden değer önerme, yük direnci (yüklü bölücü), güç kaybı, tolerans ya da sıcaklık etkisi, AC/empedans.

## Girdi değerleri

- Vin, R1, R2 ondalık metindir. Vin herhangi bir işarette olabilir (negatif ve sıfır geçerlidir; `-0` sıfırdır). R1 > 0 ve R2 > 0; sıfır ya da negatif direnç geçersizdir.
- `constant` değerleri JSON metni olmalıdır (`{"constant": 5}` geçersiz) ve satır olmasa da desene ve koşula uymalıdır (`{"constant":"0"}` R1 ya da R2 için satır olmasa da geçersiz).
- `vout_decimals` ve `current_decimals` JSON tam sayısıdır, 0 ≤ değer ≤ 8 (`2.0`, `"2"`, `true`, `9`, `-1` geçersiz) ve satır olmasa da doğrulanır.

## Hesap (satır başına, kesin kesir; kayan nokta yok, ara yuvarlama yok)

- Vout = Vin · R2 / (R1 + R2) ve I = Vin / (R1 + R2), ikisi de kesin kesir (Fraction ya da eşdeğer kesin hesap). Vout, I'dan türetilmez; ikisi de girdiden ayrı ayrı kesin hesaplanıp tek kez yuvarlanır.
- Vout `vout_decimals`, I `current_decimals` kesir basamağına `half_up` ile yuvarlanır (tam yarıda sıfırdan uzağa: `0.625`→`0.63`, `-0.625`→`-0.63`).
- Yazım: her değer her zaman tam istenen kesir basamağıyla yazılır (basamak 0 ise nokta yazılmaz; `2.5`, 3 basamak → `2.500`). `-0` yazılmaz: sıfıra yuvarlanan negatif değer `0.00` yazılır. Üs gösterimi, binlik ayırıcı ve birim yoktur.
- Sınır: yuvarlanmış Vout ya da I'nın tam kısmı 32 basamağı aşarsa (ör. Vin `99999999999999999999999999999999`, R1 = R2 = `0.00000001` → I ≈ 5×10³⁹; ya da aynı Vin ile `vout_decimals` 0 → Vout yuvarlanınca 33 basamak) girdi geçersizdir. Bu, ondalık metin deseninin çıktıya da uygulanmasıdır.

## Çıkış

- Başarı: `{"ok":true,"result":{"table": çıkış tablosu}}`, çıkış 0.
- Çıkış: girdi sütunları kendi sırasıyla ve hücreleri değiştirilmeden, ardından `vout_column`, ardından `current_column`. Satır sayısı ve sırası değişmez. Satırlar bağımsızdır; aynı değerlerin birden çok satırda geçmesi sorun değildir, tekilleştirme yapılmaz (bu becerinin anahtar sütunu yoktur).
- Satırsız tablo: yalnız iki sütun adı eklenir, `rows` boş kalır (sabitler ve basamaklar yine doğrulanır).

## Ortak kurallar

- Ortak tablo: `{"columns": [ad, ...], "rows": [[metin, ...], ...]}`; en az bir sütun; sütun adları boş olmayan ve birbirinden farklı metinlerdir; her hücre JSON metnidir; her satır başlık genişliğindedir. Ad eşleşmesi birebir dizgi eşitliğidir: kırpma yok, harf duyarlı; yalnız boşluktan oluşan ad (`" "`) geçerlidir ve olduğu gibi eşlenir (çıkış sütun adları dahil). Ad alanları boş olmayan JSON metnidir.
- Ondalık metin deseni `^-?[0-9]{1,32}(\.[0-9]{1,8})?$` (nokta ayraç; `-0` sıfırdır ve çıkışta `-0` yazılmaz). Adı geçen sayısal sütunlarda boş hücre (`""`), yalnız boşluklu ya da başı/sonu boşluklu hücre, `+5`, `.5`, `5.`, `4,7`, `1e3`, `4k7`, `10V` desene uymaz ve geçersizdir.
- Adı geçmeyen sütunların hücreleri denetlenmez (boş olabilir) ve aynen taşınır.
- Yinelenen JSON anahtarı §5.2 gereği `INVALID_JSON`'dur; yinelenen sütun adı geçersizdir.
- Adı geçen sütunlarda kurala uymayan tek bir hücre ya da koşulu sağlamayan tek bir satır bütün girdiyi INVALID_INPUT yapar; kısmi sonuç verilmez.
- Hata: şemaya ya da bu koşullara uymayan girdi `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2.

## Elle hesaplanmış örnekler

Örnek 1 (hepsi sütundan):

Girdi: `{"table":{"columns":["devre","vin","r1","r2"],"rows":[["A","12","10000","4700"],["B","5","1000","1000"],["C","24","0.5","1.5"]]},"vin":{"column":"vin"},"r1":{"column":"r1"},"r2":{"column":"r2"},"vout_column":"vout_v","current_column":"i_a","vout_decimals":3,"current_decimals":6}`

Hesap: A: R1 + R2 = 14700; Vout = 12 · 4700 / 14700 = 188/49 = 3.836734… → `3.837`; I = 12 / 14700 = 0.000816326… → `0.000816`. B: Vout = 5 · 1000 / 2000 = 2.5 → `2.500`; I = 5 / 2000 = 0.0025 → `0.002500`. C: Vout = 24 · 1.5 / 2 = 18 → `18.000`; I = 24 / 2 = 12 → `12.000000`.

Çıktı: `{"ok":true,"result":{"table":{"columns":["devre","vin","r1","r2","vout_v","i_a"],"rows":[["A","12","10000","4700","3.837","0.000816"],["B","5","1000","1000","2.500","0.002500"],["C","24","0.5","1.5","18.000","12.000000"]]}}}`

Örnek 2 (tam yarı, negatif Vin, negatif sıfır):

Girdi: `{"table":{"columns":["vin","r1","r2"],"rows":[["1","3","5"],["-1","3","5"],["-0.001","1","1"],["-0","2","3"],["3.3","10","20"]]},"vin":{"column":"vin"},"r1":{"column":"r1"},"r2":{"column":"r2"},"vout_column":"vout","current_column":"i","vout_decimals":2,"current_decimals":2}`

Hesap: 1: Vout = 5/8 = 0.625 → `0.63`; I = 1/8 = 0.125 → `0.13` (tam yarı, sıfırdan uzağa). 2: −0.625 → `-0.63`; −0.125 → `-0.13`. 3: Vout = −0.0005 → `0.00` (`-0.00` yazılmaz); I = −0.0005 → `0.00`. 4: Vin = 0 → `0.00`, `0.00`. 5: Vout = 3.3 · 20 / 30 = 2.2 → `2.20`; I = 3.3 / 30 = 0.11 → `0.11`.

Çıktı: `{"ok":true,"result":{"table":{"columns":["vin","r1","r2","vout","i"],"rows":[["1","3","5","0.63","0.13"],["-1","3","5","-0.63","-0.13"],["-0.001","1","1","0.00","0.00"],["-0","2","3","0.00","0.00"],["3.3","10","20","2.20","0.11"]]}}}`

Örnek 3 (sabitler, basamak 0, adı geçmeyen sütunda boş hücre):

Girdi: `{"table":{"columns":["r2","not"],"rows":[["1000",""],["4000","x"]]},"vin":{"constant":"5"},"r1":{"constant":"1000"},"r2":{"column":"r2"},"vout_column":"vout","current_column":"i","vout_decimals":0,"current_decimals":4}`

Hesap: 1: Vout = 5 · 1000 / 2000 = 2.5 → `3` (tam yarı); I = 5 / 2000 = 0.0025 → `0.0025`. 2: Vout = 5 · 4000 / 5000 = 4 → `4`; I = 5 / 5000 = 0.001 → `0.0010`.

Çıktı: `{"ok":true,"result":{"table":{"columns":["r2","not","vout","i"],"rows":[["1000","","3","0.0025"],["4000","x","4","0.0010"]]}}}`

Örnek 4 (geçersiz): Örnek 1'de bir `r2` hücresi `"0"`, `"-4700"`, `"4k7"` ya da `""`; ya da `"r1":{"constant":"0"}`; ya da `"vout_decimals":9`; ya da `vout_column` `"vin"` (tabloda var) veya `current_column` ile aynı; ya da `r1` ve `r2` ikisi de `{"column":"r1"}`; ya da girdide `"mode"` gibi fazladan bir alan varsa çıktı `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2.
