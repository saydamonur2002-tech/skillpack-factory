# ewc-code-validate 0.1.0 sözleşmesi

Görev: her satırda atık kodu sütununu Avrupa Atık Kataloğu (EWC/LoW) altı haneli kod biçimine göre denetler, normalleştirir ve sonucu dört yeni sütun olarak en sona ekler. Kaynak: 2000/532/EC sayılı Komisyon Kararı ve ekindeki atık listesinin yapısı (2014/955/EU ile değişik hali): kod altı hanedir, üç düzeylidir (bölüm, alt bölüm, giriş; ikişer hane), yazımda ikişer hane arasında boşluk bulunur ve sonda yıldız (`*`) tehlikeli atığı gösterir; liste 20 bölümdür (01–20). Türkiye'de Atık Yönetimi Yönetmeliği (RG 02.04.2015, 29314) Ek-4 aynı yapıyı kullanır. AB belgelerinin yeniden kullanımı 2011/833/EU sayılı Komisyon Kararı ile serbesttir. Bu beceri yalnız yapıyı kullanır: kod listesi ve kod metinleri (atık tanımları) gömülmez ve kopyalanmaz; gerçek katalog üyeliği yalnız kullanıcının istekte verdiği izinli kodlar listesiyle denetlenir. Kod alınmamıştır.

Girdi: `{"table": ortak tablo, "code_column": ad, "allowed_codes": [metin, ...]}`; `table` ve `code_column` zorunlu, `allowed_codes` isteğe bağlıdır (yoksa üyelik denetimi yapılmaz); başka alan yok.

Kapsam: yalnız biçim, bölüm aralığı ve (verilmişse) izinli listeye üyelik. Kodun gerçekten katalogda bulunup bulunmadığı, ayna giriş (mirror entry) seçimi, atık tanımı, miktar toplama ve geçersiz satırları ayıklama kapsam dışıdır (toplama table-group-sum'ın, ayıklama table-filter-rows'un işidir).

## Kabul edilen yazımlar

Hücre aşağıdaki iki desenden biriyle **tam olarak** (bütün dizgi, Python `re.fullmatch` anlamında; sondaki satır sonu da eşleşmeyi bozar) eşleşirse biçimce geçerlidir. Rakam yalnız ASCII `0`–`9`'dur; boşluk yalnız tek ASCII boşluk (U+0020); yıldız yalnız ASCII `*` (U+002A).

- Boşluklu: `^[0-9]{2} [0-9]{2} [0-9]{2}\*?$` (ör. `17 01 01`, `17 01 06*`).
- Bitişik: `^[0-9]{6}\*?$` (ör. `170101`, `170106*`).

Bunların dışındaki her yazım geçersizdir; örnekler: baştaki ya da sondaki boşluk (`" 170101"`, `"170101 "`), yıldızdan önce boşluk (`17 01 06 *`), çift boşluk, sekme, bölünmez boşluk (U+00A0) ya da başka Unicode boşluk, karışık gruplama (`17 0101`, `1701 01`), nokta, tire, eğik çizgi ya da başka ayraç (`17.01.01`, `17-01-01`), beş ya da yedi hane, birden çok yıldız (`170106**`), başta yıldız, başka yıldız karakterleri (`∗`, `＊`), ASCII dışı rakamlar (`１７０１０１`, `١٧٠١٠١`), harf, boş hücre `""`, yalnız boşluktan oluşan hücre. Kırpma, büyük/küçük harf dönüşümü ya da Unicode normalleştirmesi yapılmaz.

## Satır başına denetim

Kod sütunundaki hücre şu sırayla denetlenir; ilk başarısız adımda satır `invalid` olur:

1. Biçim: yukarıdaki iki desenden biri.
2. Bölüm: ilk iki hanenin sayısal değeri 1 ≤ b ≤ 20 (`01`…`20`; `00` ve `21`…`99` geçersiz). İkinci ve üçüncü iki hane için aralık denetimi yapılmaz (`17 00 00`, `17 99 99` biçimce geçerlidir); gerçek katalog üyeliği yalnız `allowed_codes` ile denetlenir.
3. Üyelik (yalnız `allowed_codes` verilmişse): hücrenin normalleştirilmiş biçimi, `allowed_codes` öğelerinin normalleştirilmiş biçimlerinden birine birebir dizgi olarak eşit olmalıdır. Yıldız karşılaştırmaya dahildir: `170106` (yıldızsız) ile `17 01 06*` farklı koddur; izinli listede yalnız `17 01 06*` varsa `170106` üye değildir ve `invalid` olur.

Normalleştirilmiş biçim: altı hane `AA BB CC` olarak tek ASCII boşlukla yazılır, girdide yıldız varsa hemen sonuna (boşluksuz) `*` eklenir. `170106*` → `17 01 06*`; `17 01 01` → `17 01 01`.

Tehlikeli işareti yalnız yıldızdan okunur; gömülü katalog olmadığından yıldızsız yazılmış bir tehlikeli kod `no` olarak işaretlenir. Bu hatayı yakalamak için `allowed_codes` kullanılır.

## `allowed_codes`

- Verilirse JSON dizisidir ve en az 1 öğe içerir (`[]` geçersizdir). `null` ya da dizi olmayan değer geçersizdir (alan yok sayılmaz).
- Her öğe JSON metnidir ve hücrelerle aynı kabul kurallarına (iki desen ve bölüm 01–20) uyar; uymayan tek öğe bütün girdiyi INVALID_INPUT yapar (satır `invalid` değil, girdi hatası).
- Normalleştirmeden sonra aynı olan öğeler (`170101` ve `17 01 01`, ya da aynı metin iki kez) bir kez sayılır; geçersizlik değildir. Öğe sırası sonucu etkilemez.
- Satır olmasa da doğrulanır.

## Çıkış

- Başarı: `{"ok":true,"result":{"table": çıkış tablosu}}`, çıkış 0.
- Çıkış tablosu: girdi tablosunun bütün sütunları kendi sırasıyla ve hücreleri değiştirilmeden (kod sütunundaki özgün yazım dahil), ardından sabit adlı dört sütun bu sırayla: `ewc_code`, `ewc_chapter`, `ewc_hazardous`, `ewc_status`.
- Geçerli satır (`ewc_status` = `ok`): `ewc_code` normalleştirilmiş kod (`17 01 01` ya da `17 01 06*`); `ewc_chapter` ilk iki hane, baştaki sıfır korunarak iki karakter (`17`, `02`); `ewc_hazardous` yıldız varsa `yes`, yoksa `no`.
- Geçersiz satır (`ewc_status` = `invalid`): `ewc_code`, `ewc_chapter`, `ewc_hazardous` boş metin `""`. Karar: geçersiz kod bütün girdiyi düşürmez; satır korunur, yalnız bu satırda `invalid` yazılır ve diğer üç çıkış hücresi boş kalır. Zincirdeki sonraki adım `ewc_status` sütunuyla ayıklayabilir. Geçersizlik nedeni yazılmaz.
- Değerler küçük harfli sabit metinlerdir: `ok`, `invalid`, `yes`, `no`.
- Satır sayısı ve sırası değişmez; satır eklenmez, silinmez, birleştirilmez. Anahtar kavramı yoktur: aynı kod birden çok satırda geçerse her satır ayrı denetlenir ve ayrı yazılır (tekilleştirme yok).
- Dört sabit addan herhangi biri girdi tablosunda birebir eşitlikle bulunursa girdi geçersizdir (üzerine yazılmaz; harf duyarlı: `EWC_CODE` adlı sütun sorun değildir).
- Satırsız tablo (`rows` `[]`): yalnız dört sütun adı eklenir, `rows` boş kalır; `code_column`'un varlığı, sabit adların tabloda olmaması ve `allowed_codes` yine denetlenir.

## Ortak kurallar ve geçersizlik

- Ortak tablo: `{"columns": [ad, ...], "rows": [[metin, ...], ...]}`; `columns` en az bir öğeli, öğeleri boş olmayan ve birebir eşitlikle benzersiz JSON metinleri (yinelenen başlık geçersiz); her satır başlık genişliğinde; bütün hücreler JSON metnidir. Kod sütununda JSON sayısı (`170101`) ya da `null` hücre satır düzeyinde `invalid` değil, bütün girdi için INVALID_INPUT'tur (ortak tablo kuralı).
- Sütun adları birebir dizgi eşitliğiyle eşlenir: harf duyarlıdır (`Kod` ile `kod` farklıdır), kırpma yapılmaz. Yalnız boşluktan oluşan ad (ör. `" "`) boş değildir ve sıradan bir ad gibi kullanılır; boş ad `""` geçersizdir. `code_column` tabloda bulunmalıdır.
- Yalnız `code_column` hücreleri denetlenir; diğer sütunların hücreleri (boş dahil, herhangi bir metin) denetlenmez ve aynen kopyalanır.
- Kod sütunundaki biçim, bölüm ya da üyelik hatası satır düzeyindedir ve INVALID_INPUT doğurmaz; INVALID_INPUT yalnız şemaya, ortak tablo kuralına, `allowed_codes` kurallarına, sütun varlığına ya da ad çakışmasına uymayan girdide verilir.
- Yinelenen JSON anahtarı standart §5.2 gereği `INVALID_JSON`'dur, bu sözleşmenin INVALID_INPUT kuralına girmez.
- Hata: şemaya ya da bu koşullara uymayan girdi `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2; kısmi sonuç yazılmaz.
- Belirlenimli: sayısal hesap yoktur; yalnız dizgi eşleme. Aynı girdi her işletim sisteminde, saat diliminde ve yerel ayarda bayt bayt aynı çıktıyı verir.

## Elle hesaplanmış örnekler

Örneklerdeki kodlar yalnız biçim örneğidir; bir kodun katalogdaki anlamı bu sözleşmenin parçası değildir.

Örnek 1 (`allowed_codes` yok):

```json
{"table":{"columns":["no","kod","ton"],"rows":[
  ["1","17 01 01","12.5"],["2","170106*","3"],["3","20 03 01","8"],["4","21 01 01","1"],
  ["5","","2"],["6","17-01-01","1"],["7","17 01 06 *","1"],["8"," 170101","1"],["9","000101","1"],["10","02 01 99","x"]]},
 "code_column":"kod"}
```

- 1: boşluklu desen, bölüm 17 → `17 01 01`, `17`, `no`, `ok`.
- 2: bitişik desen ve yıldız, bölüm 17 → `17 01 06*`, `17`, `yes`, `ok`.
- 3: bölüm 20 (üst sınır) → `20 03 01`, `20`, `no`, `ok`.
- 4: biçim doğru, bölüm 21 > 20 → `invalid`.
- 5: boş hücre → `invalid`.
- 6: tire ayraç → `invalid`.
- 7: yıldızdan önce boşluk → `invalid`.
- 8: baştaki boşluk (kırpma yok) → `invalid`.
- 9: bölüm 00 → `invalid`.
- 10: bölüm 02, baştaki sıfır korunur → `02 01 99`, `02`, `no`, `ok` (`ton` hücresi `x` denetlenmez).

```json
{"ok":true,"result":{"table":{"columns":["no","kod","ton","ewc_code","ewc_chapter","ewc_hazardous","ewc_status"],"rows":[
  ["1","17 01 01","12.5","17 01 01","17","no","ok"],
  ["2","170106*","3","17 01 06*","17","yes","ok"],
  ["3","20 03 01","8","20 03 01","20","no","ok"],
  ["4","21 01 01","1","","","","invalid"],
  ["5","","2","","","","invalid"],
  ["6","17-01-01","1","","","","invalid"],
  ["7","17 01 06 *","1","","","","invalid"],
  ["8"," 170101","1","","","","invalid"],
  ["9","000101","1","","","","invalid"],
  ["10","02 01 99","x","02 01 99","02","no","ok"]]}}}
```

Örnek 2 (`allowed_codes` ile üyelik; listede yinelenen öğe):

```json
{"table":{"columns":["kod"],"rows":[["170101"],["17 01 06"],["17 01 06*"],["15 01 01"],["200301"],["17 01 01"]]},
 "code_column":"kod","allowed_codes":["17 01 01","170106*","200301","170101"]}
```

İzinli küme (normalleştirilmiş): {`17 01 01`, `17 01 06*`, `20 03 01`} (`170101` ile `17 01 01` bir kez sayılır).

- `170101` → `17 01 01` üye → `ok`.
- `17 01 06` → `17 01 06` (yıldızsız) üye değil → `invalid`.
- `17 01 06*` → üye → `ok`, `yes`.
- `15 01 01` → biçim ve bölüm doğru, üye değil → `invalid`.
- `200301` → `20 03 01` üye → `ok`.
- `17 01 01` → üye → `ok` (1. satırla aynı kod; ayrı satır olarak yazılır).

```json
{"ok":true,"result":{"table":{"columns":["kod","ewc_code","ewc_chapter","ewc_hazardous","ewc_status"],"rows":[
  ["170101","17 01 01","17","no","ok"],
  ["17 01 06","","","","invalid"],
  ["17 01 06*","17 01 06*","17","yes","ok"],
  ["15 01 01","","","","invalid"],
  ["200301","20 03 01","20","no","ok"],
  ["17 01 01","17 01 01","17","no","ok"]]}}}
```

Örnek 3 (satırsız tablo): `{"table":{"columns":["kod"],"rows":[]},"code_column":"kod"}` → `{"ok":true,"result":{"table":{"columns":["kod","ewc_code","ewc_chapter","ewc_hazardous","ewc_status"],"rows":[]}}}`.

Örnek 4 (geçersiz girdi): Örnek 2'de `"allowed_codes":[]`; `"allowed_codes":null`; `allowed_codes` içinde `"17.01.01"`, `"21 01 01"` ya da `170101` (JSON sayısı); `"code_column":"KOD"` (tabloda yok); `"code_column":""`; tabloda `ewc_status` adlı sütun; kod sütununda JSON sayısı ya da `null` hücre; tanımsız fazladan alan (ör. `"strict":true`) → `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2.
