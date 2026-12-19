# icd10-validate 0.1.0 sözleşmesi

Görev: her satırda tanı kodu hücresinin ICD-10 kod biçimine uyup uymadığını ve ilk üç karakterinin bölüm aralıklarından birine düşüp düşmediğini denetler; geçerlik sonucunu ve bölüm aralığı etiketini iki yeni sütun olarak en sona ekler. Kaynak: ICD-10 kodlarının kamuya açık genel yapısı (bir harf, iki rakam, isteğe bağlı nokta ve alt ayrıntı karakterleri) ve ABD Ulusal Sağlık İstatistikleri Merkezi'nin (NCHS/CDC; ABD federal yayını, kamu malı) yayımladığı ICD-10-CM'nin bölüm (chapter) kod aralıkları. Bu sözleşmedeki bölüm tablosu yalnız harf-rakam aralıklarından oluşan kendi tablosudur; WHO ICD-10 sınıflandırma metni, bölüm başlıkları, kod listeleri, tanı adları ve açıklamaları kopyalanmamış ve beceriye konmamıştır. Kod alınmamıştır.

Girdi: `{"table": ortak tablo, "code_column": ad, "valid_column": ad, "chapter_column": ad}`; dört alan zorunludur; başka alan yok.

## Kapsam

- Yalnız yazım biçimi ve bölüm aralığı denetlenir. Bir kodun gerçek ICD-10 ya da ICD-10-CM'de var olup olmadığı **denetlenmez**: biçime uyan ve bir aralığa düşen uydurma bir kod da `"true"` alır. Hangi alt karakterlerin anlamlı olduğu (ör. 7. karakter uzantısı, yer tutucu `X`), kodun tanıyla, yaşla, cinsiyetle ya da başka kodla tutarlılığı ve faturalanabilirliği denetlenmez.
- Beceri tıbbi tanı koymaz, klinik karar vermez; resmî kodlama denetimi (kodlama doğruluğu incelemesi) ya da geri ödeme hesabı değildir. `"true"` yalnız "biçim ve bölüm aralığı tutuyor" demektir.
- Bu bir doğrulama becerisidir: geçersiz kod hücresi bütün girdiyi geçersiz **yapmaz**; o satırın `valid_column` hücresine `"false"`, `chapter_column` hücresine `""` yazılır. Geçersizlik nedeni yazılmaz. Geçersiz satırları ayıklamak ya da saymak zincirdeki başka becerilerin işidir.

## Kod biçimi

Hücre (bütün dizgi; Python `re.fullmatch` anlamında, sondaki satır sonu da eşleşmeyi bozar) aşağıdaki iki desenden birine tam uyarsa biçimce geçerlidir:

- Noktalı: `^[A-Z][0-9]{2}\.[0-9A-Z]{1,4}$` (ör. `B99.9`, `S72.001A`).
- Noktasız: `^[A-Z][0-9]{2}[0-9A-Z]{0,4}$` (ör. `A00`, `E119`, `S72001A`).

Sözlü karşılığı: 1. karakter büyük ASCII harf `A`–`Z`; 2. ve 3. karakter ASCII rakam `0`–`9`; ardından ya hiçbir şey, ya 1–4 alt karakter (her biri ASCII rakam ya da büyük ASCII harf). Nokta isteğe bağlıdır: yazılırsa yalnız 3. karakterden hemen sonra, tek kez ve ardından en az bir alt karakterle yazılır. Bir kod bu yüzden 3–7 karakter (noktalıysa 5–8 karakter) uzunluğundadır. Kodun yalnız ilk üç karakteri (kategori) bölüm için kullanılır; alt karakterler yalnız biçimce denetlenir.

Kararlar ve gerekçeleri:

- **Noktasız yazım kabul edilir.** Nokta, üçüncü karakterden sonra konan okunurluk işaretidir; veri alışverişinde kodlar sıkça noktasız taşınır. Noktalı ve noktasız iki yazım aynı yapıyı gösterir; beceri yazımı değiştirmez, normalleştirilmiş kod yazmaz.
- **1–4 alt karakter**, ICD-10-CM'nin en çok yedi karakterlik kodlarını kapsar (WHO ICD-10'un dört karakterlik kodları bunun alt kümesidir). Alt karakterde harf kabul edilir (ICD-10-CM uzantıları ve yer tutucu harf).
- **`U` dahildir.** Hem WHO ICD-10'da hem ICD-10-CM'de `U` harfi özel amaçlı ve geçici olarak atanan kodlar için ayrılmış bir bölümdür ve bu bölümde gerçek kullanımda kodlar vardır; `U` dışlanırsa geçerli yazılmış bu kodlar haksız yere `"false"` olurdu. Aralığı aşağıdaki tabloda `U00-U85` ile sınırlıdır. `I` ve `O` harfleri de kullanılan bölüm harfleridir ve kabul edilir.
- **3. karakter yalnız rakamdır.** ICD-10-CM'de üçüncü karakteri harf olan birkaç kategori bulunur (biçim olarak `C4A`, `O9A` gibi); bu sözleşmenin biçim kuralı 2. ve 3. karakteri rakamla sınırladığından bu yazımlar `"false"` alır. Bu bilinçli bir sınırdır.

Geçersiz yazım örnekleri (hepsi `"false"`): boş hücre `""`; yalnız boşluktan oluşan hücre; baştaki ya da sondaki boşluk (`" I10"`, `"I10 "`; kırpma yapılmaz); içte boşluk (`"I10 9"`); küçük harf (`"e11.9"`, `"E11.x"`; harf dönüşümü yapılmaz); noktadan sonra karakter yok (`"K30."`); yanlış yerde nokta (`"A0.01"`, `"A001.2"`); iki nokta (`"A00.1.2"`); 4'ten çok alt karakter (`"M54.12345"`, `"M5412345"`); iki karakterlik kod (`"R6"`); ikinci karakter harf (`"AB1.2"`); üçüncü karakter harf (`"C4A.0"`); rakamla başlama (`"110"`); tire, eğik çizgi ya da başka ayraç (`"A00-1"`); ASCII dışı harf ya da rakam (`"Ç10"`, tam genişlikli `"Ｅ１１"`); sekme, satır sonu ya da bölünmez boşluk. Unicode normalleştirmesi yapılmaz.

## Bölüm aralıkları

Biçimce geçerli kodun ilk üç karakteri (harf + iki rakam; ör. `S72.001A` için `S72`) **anahtar**dır. Anahtar aşağıdaki aralıklardan birinin içindeyse (iki uç dahil) kod geçerlidir ve `chapter_column` hücresine o aralığın etiketi yazılır. Karşılaştırma üç karakterlik anahtarın ASCII dizgi sırasıyladır (harf önce, sonra iki rakam; bütün anahtarlar aynı uzunlukta olduğundan bu sıra harf-sonra-sayı sırasıyla aynıdır): `S00` ≤ `T40` ≤ `T88`.

| Etiket (`chapter_column` değeri) | Kapsadığı anahtarlar |
| --- | --- |
| `A00-B99` | `A00`–`B99` |
| `C00-D49` | `C00`–`D49` |
| `D50-D89` | `D50`–`D89` |
| `E00-E89` | `E00`–`E89` |
| `F01-F99` | `F01`–`F99` |
| `G00-G99` | `G00`–`G99` |
| `H00-H59` | `H00`–`H59` |
| `H60-H95` | `H60`–`H95` |
| `I00-I99` | `I00`–`I99` |
| `J00-J99` | `J00`–`J99` |
| `K00-K95` | `K00`–`K95` |
| `L00-L99` | `L00`–`L99` |
| `M00-M99` | `M00`–`M99` |
| `N00-N99` | `N00`–`N99` |
| `O00-O99` | `O00`–`O99` |
| `P00-P96` | `P00`–`P96` |
| `Q00-Q99` | `Q00`–`Q99` |
| `R00-R99` | `R00`–`R99` |
| `S00-T88` | `S00`–`T88` |
| `U00-U85` | `U00`–`U85` |
| `V00-Y99` | `V00`–`Y99` |
| `Z00-Z99` | `Z00`–`Z99` |

- Tablo bu sözleşmenin kendisidir (22 aralık, çakışmaz). ICD-10-CM'nin bölüm sınırlarından türetilmiştir; bölümün resmî adı ya da numarası yazılmaz, etiket yalnız aralık metnidir (ASCII tire `-`, boşluksuz). ICD-10-CM'de `O` bölümü üçüncü karakteri harf olan bir kategoriyle biter; bu sözleşmenin biçimi o yazımı dışladığından aralık iki rakamlı karşılığı `O00-O99` ile yazılmıştır. Kaynak sürümleri arasındaki sınır değişiklikleri izlenmez; davranış yalnız bu tabloya göredir.
- Hiçbir aralığa düşmeyen anahtarlar (biçimi doğru olsa da) `"false"` ve `""` alır: `D90`–`D99`, `E90`–`E99`, `F00`, `H96`–`H99`, `K96`–`K99`, `P97`–`P99`, `T89`–`T99`, `U86`–`U99`. Başka boşluk yoktur.
- Sonuç kuralı: `valid_column` = `"true"` ancak ve ancak biçim geçerli ve anahtar bir aralıktadır; o zaman `chapter_column` = etiket. Aksi halde `valid_column` = `"false"`, `chapter_column` = `""`. Yani `chapter_column` boş değilse `valid_column` her zaman `"true"`dur.
- Değerler küçük harfli sabit metinlerdir: `"true"`, `"false"`.

## Girdi kuralları

- Ortak tablo: `{"columns": [ad, ...], "rows": [[hücre, ...], ...]}`. `columns` en az bir öğeli; adlar boş olmayan (`""` geçersiz), birebir eşitlikle birbirinden farklı JSON metinleridir; her satır başlık genişliğindedir; bütün hücreler, adı geçmeyen sütunlarda da, JSON metnidir. Kod sütununda ya da başka herhangi bir sütunda JSON sayısı, `null`, mantıksal değer, dizi ya da nesne hücre satır düzeyinde `"false"` değil, bütün girdi için INVALID_INPUT'tur (ortak tablo kuralı).
- Sütun adları birebir dizgi eşitliğiyle eşlenir: harf duyarlıdır (`Kod` ile `kod` farklıdır), kırpma yapılmaz. Yalnız boşluktan oluşan ad (ör. `" "`) boş sayılmaz ve sıradan bir ad gibi birebir eşleşir; bu, hem tablo başlıkları hem istekteki üç ad için geçerlidir.
- `code_column` tabloda bulunur. `valid_column` ve `chapter_column` tabloda bulunmaz (üzerine yazılmaz) ve birbirinden farklıdır.
- Yalnız `code_column` hücreleri denetlenir; diğer sütunların hücreleri (boş dahil, herhangi bir metin) denetlenmez ve aynen kopyalanır.
- Anahtar ya da tekillik kavramı yoktur: aynı kod birden çok satırda geçerse her satır ayrı denetlenir ve ayrı yazılır; aynı hasta ya da aynı kayıt için birden çok satır serbesttir.
- Kod hücresinin içeriği hiçbir zaman INVALID_INPUT doğurmaz; INVALID_INPUT yalnız şemaya, ortak tablo kuralına, sütun varlığına ya da ad çakışmasına uymayan girdide verilir.

## Çıkış

- Başarı: `{"ok":true,"result":{"table":{"columns":[...],"rows":[...]}}}`, çıkış 0.
- Sütun sırası: girdi sütunları kendi sırasıyla, ardından `valid_column`, sonra `chapter_column`. Girdi hücreleri (kod sütunundaki özgün yazım dahil) değiştirilmez.
- Satır sayısı ve sırası değişmez; satır eklenmez, silinmez, birleştirilmez, sıralanmaz.
- Satırsız tablo (`rows` `[]`): yalnız iki sütun adı eklenir, `rows` boş kalır; `code_column`'un varlığı ve yeni adların çakışmaması yine denetlenir.
- Sayısal hesap yoktur (yalnız dizgi eşleme ve üç karakterlik dizgi karşılaştırması); ondalık ve 32 tam basamak sınırı bu beceride uygulanacak bir sonuç üretmez. Aynı girdi her işletim sisteminde, saat diliminde ve yerel ayarda bayt bayt aynı çıktıyı verir.
- Hata: şemaya ya da bu koşullara uymayan girdi `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2; kısmi sonuç yazılmaz. Bozuk JSON ve yinelenen JSON anahtarı standart §5.2 gereği `INVALID_JSON`'dur.

## Elle hesaplanmış örnekler

Örneklerdeki kodlar yalnız biçim örneğidir; gerçek bir kod olup olmadıkları ve anlamları bu sözleşmenin parçası değildir. Hasta kimlikleri uydurmadır.

Örnek 1:

Girdi:

```json
{"table":{"columns":["kayit","kod"],"rows":[["1","A00"],["2","B99.9"],["3","E119"],["4","S72.001A"],["5","T90.1"],["6","e11.9"],["7"," I10"],["8",""],["9","U12.3"],["10","C4A.0"],["11","K30."],["12","M54.12345"],["13","F00"],["14","Z99.89"],["15","D49.9"],["16","D50"]]},"code_column":"kod","valid_column":"gecerli","chapter_column":"bolum"}
```

Elle değerlendirme:

- `A00`: noktasız, alt karakter yok; anahtar `A00`, `A00`–`B99` içinde (alt uç) → `true`, `A00-B99`.
- `B99.9`: anahtar `B99` (üst uç) → `true`, `A00-B99`.
- `E119`: noktasız, bir alt karakter; anahtar `E11` → `true`, `E00-E89`.
- `S72.001A`: dört alt karakter (son harf); anahtar `S72`, `S00`–`T88` içinde → `true`, `S00-T88`.
- `T90.1`: biçim doğru; anahtar `T90` > `T88`, `U00`'dan küçük → aralık dışı → `false`, `""`.
- `e11.9`: küçük harf → `false`.
- `" I10"`: baştaki boşluk → `false`.
- `""`: boş → `false`.
- `U12.3`: anahtar `U12`, `U00`–`U85` içinde → `true`, `U00-U85`.
- `C4A.0`: üçüncü karakter harf → `false`.
- `K30.`: noktadan sonra karakter yok → `false`.
- `M54.12345`: beş alt karakter → `false`.
- `F00`: biçim doğru; `F01`'den küçük, `E89`'dan büyük → aralık dışı → `false`.
- `Z99.89`: anahtar `Z99` → `true`, `Z00-Z99`.
- `D49.9`: anahtar `D49`, `C00`–`D49` üst ucu → `true`, `C00-D49`.
- `D50`: `D50`–`D89` alt ucu → `true`, `D50-D89`.

Çıktı:

```json
{"ok":true,"result":{"table":{"columns":["kayit","kod","gecerli","bolum"],"rows":[["1","A00","true","A00-B99"],["2","B99.9","true","A00-B99"],["3","E119","true","E00-E89"],["4","S72.001A","true","S00-T88"],["5","T90.1","false",""],["6","e11.9","false",""],["7"," I10","false",""],["8","","false",""],["9","U12.3","true","U00-U85"],["10","C4A.0","false",""],["11","K30.","false",""],["12","M54.12345","false",""],["13","F00","false",""],["14","Z99.89","true","Z00-Z99"],["15","D49.9","true","C00-D49"],["16","D50","true","D50-D89"]]}}}
```

Örnek 2 (kod sütunu ortada; yinelenen kod; adı geçmeyen sütun denetlenmez; noktalı ve noktasız aynı yapı; `H` harfinin iki aralığı):

Girdi:

```json
{"table":{"columns":["hasta","tani","not"],"rows":[["H-012","J45.909",""],["H-013","J45909","x"],["H-012","J45.909","tekrar"],["H-014","X99.9Z",""],["H-021","V00",""],["H-022","H59.9",""],["H-022","H60",""],["H-023","H96.1",""],["H-024","A0001",""],["H-024","A00.1.2",""],["H-031","R6",""],["H-032","Q99.ABCD",""]]},"code_column":"tani","valid_column":"sonuc","chapter_column":"aralik"}
```

Elle değerlendirme:

- `J45.909` (iki satırda): anahtar `J45` → `true`, `J00-J99`; her satır ayrı yazılır.
- `J45909`: noktasız, üç alt karakter; anahtar `J45` → `true`, `J00-J99` (`not` hücresi `x` denetlenmez).
- `X99.9Z`: anahtar `X99`, `V00`–`Y99` içinde → `true`, `V00-Y99`.
- `V00`: `V00`–`Y99` alt ucu → `true`, `V00-Y99`.
- `H59.9`: `H00`–`H59` üst ucu → `true`, `H00-H59`.
- `H60`: `H60`–`H95` alt ucu → `true`, `H60-H95`.
- `H96.1`: anahtar `H96` > `H95`, `I00`'dan küçük → `false`, `""`.
- `A0001`: noktasız, iki alt karakter; anahtar `A00` → `true`, `A00-B99`.
- `A00.1.2`: ikinci nokta → `false`.
- `R6`: iki karakter → `false`.
- `Q99.ABCD`: dört harf alt karakter; anahtar `Q99` → `true`, `Q00-Q99`.

Çıktı:

```json
{"ok":true,"result":{"table":{"columns":["hasta","tani","not","sonuc","aralik"],"rows":[["H-012","J45.909","","true","J00-J99"],["H-013","J45909","x","true","J00-J99"],["H-012","J45.909","tekrar","true","J00-J99"],["H-014","X99.9Z","","true","V00-Y99"],["H-021","V00","","true","V00-Y99"],["H-022","H59.9","","true","H00-H59"],["H-022","H60","","true","H60-H95"],["H-023","H96.1","","false",""],["H-024","A0001","","true","A00-B99"],["H-024","A00.1.2","","false",""],["H-031","R6","","false",""],["H-032","Q99.ABCD","","true","Q00-Q99"]]}}}
```

Örnek 3 (satırsız tablo):

Girdi: `{"table":{"columns":["kod"],"rows":[]},"code_column":"kod","valid_column":"gecerli","chapter_column":"bolum"}`

Çıktı: `{"ok":true,"result":{"table":{"columns":["kod","gecerli","bolum"],"rows":[]}}}`

Geçersiz örnekler (hepsi `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2): `code_column` tabloda yok (`"KOD"`, tabloda `kod` varken); `code_column` `""`; `valid_column` tabloda zaten var (ör. `"kod"`); `valid_column` ile `chapter_column` aynı ad; `chapter_column` alanı eksik; fazladan alan (ör. `"allowed_codes":[]` ya da `"strict":true`); `code_column` JSON metni değil (ör. `1`); kod sütununda JSON sayısı ya da `null` hücre; adı geçmeyen bir sütunda JSON sayısı hücre; bir satır başlıktan kısa ya da uzun; yinelenen sütun başlığı; `columns` `[]`.
