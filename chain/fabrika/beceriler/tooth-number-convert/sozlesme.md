# tooth-number-convert 0.1.0 sözleşmesi

Görev: ortak tablonun her satırındaki diş numarasını, bildirilen kaynak gösterimden okuyup FDI, Universal ve Palmer gösterimlerindeki karşılığını üç yeni sütun olarak en sona ekler. Kaynak: FDI iki haneli diş numaralama sistemi (ISO 3950), ADA Universal numaralama sistemi ve Palmer (Zsigmondy) kadran gösteriminin genel yapısı; atıf bellekten yapılmıştır, doğrulanmadı. Bu standartların metni ya da tablosu kopyalanmamıştır: aşağıdaki eşleme tablosu numaralama sistemlerinin yapısal olgularından bu sözleşme için kurulmuştur. Kod kopyalama yoktur.

Bu beceri bir gösterim dönüşümüdür; tıbbi tanı, tedavi planı ya da klinik karar değildir ve dişin varlığı, durumu ya da hastanın yaşıyla ilgili hiçbir yorum yapmaz.

Girdi: `{"table": ortak tablo, "tooth_column": ad, "source_system": "fdi" | "universal" | "palmer", "fdi_column": ad, "universal_column": ad, "palmer_column": ad}`; altı alan da zorunludur, başka alan yok.

- Ortak tablo `{"columns": [ad, ...], "rows": [[metin, ...], ...]}` biçimindedir, başka alan yok: en az bir sütun; sütun adları boş olmayan ve birbirinden farklı JSON metinleri; her satır başlık genişliğinde; bütün hücreler JSON metnidir (sayı, `null`, mantıksal değer geçersizdir). Bir satır bir diştir.
- Ad karşılaştırmaları birebir dizgi eşitliğidir: harf duyarlıdır, kırpma yapılmaz (`"dis"` ≠ `"Dis"` ≠ `"dis "`). Yalnız boşluktan oluşan ad (`" "`) boş olmadığı için geçerli bir addır ve birebir karşılaştırılır. Boş ad (`""`) geçersizdir.
- `tooth_column` tabloda vardır. `fdi_column`, `universal_column`, `palmer_column` birbirinden farklıdır ve hiçbiri tabloda yoktur.
- `source_system` yalnız küçük harfli `"fdi"`, `"universal"`, `"palmer"` değerlerinden biridir (`"FDI"`, `"Palmer"` geçersizdir) ve satır olmasa da doğrulanır.
- `source_system` gerekçesi (standart §3): bu alan bağımsız bir görev seçmez; yalnız `tooth_column` hücrelerinin hangi gösterimle yazıldığını bildirir. Görev her değerde aynıdır: bir dişi 52 dişlik tek eşleme tablosunda bulup üç gösterimini yazmak. Alan zorunludur, çünkü aynı yazım iki sistemde farklı dişleri gösterebilir (`11` FDI'da üst sağ kalıcı orta kesici, Universal'de üst sol kalıcı köpektir); beceri gösterimi hücreden tahmin etmez.

## Gösterim kuralları

Yön hastaya göredir: "sağ" hastanın sağıdır.

- FDI: tam iki ASCII rakam, önce kadran sonra diş. Kalıcı kadranlar 1 üst sağ, 2 üst sol, 3 alt sol, 4 alt sağ, diş 1–8 (1 orta kesici … 8 üçüncü büyük azı). Süt kadranları 5 üst sağ, 6 üst sol, 7 alt sol, 8 alt sağ, diş 1–5 (1 orta kesici … 5 ikinci azı). Girdi deseni `^[1-8][1-8]$` ve ek olarak süt kadranında (5–8) diş rakamı 1–5'tir. Normalize yazım aynı iki rakamdır.
- Universal: kalıcı dişler `1`–`32` ondalık tam sayı metni, baştaki sıfır yok. Numara üst çenede hastanın sağındaki üçüncü büyük azıdan (1) başlar, üst çeneyi sağdan sola izler (16 üst sol üçüncü büyük azı), alt çenede hastanın solundaki üçüncü büyük azıdan (17) sürer ve alt çeneyi soldan sağa izler (32 alt sağ üçüncü büyük azı). Süt dişleri `A`–`T` aynı yönde: A üst sağ ikinci azı, J üst sol ikinci azı, K alt sol ikinci azı, T alt sağ ikinci azı. Girdi deseni `^([1-9]|[12][0-9]|3[0-2])$` ya da `^[A-Ta-t]$`; küçük harf kabul edilir. Normalize yazım: rakamlar aynen, harf büyük ASCII harf.
- Palmer (ASCII yazım, kadran sembolü yerine): kadran öneki `UR` üst sağ, `UL` üst sol, `LL` alt sol, `LR` alt sağ; ardından boşluksuz olarak kalıcı dişte `1`–`8` rakamı, süt dişinde `A`–`E` harfi (A orta kesici … E ikinci azı). Bu sözleşmede seçilen ve sabit olan biçim boşluksuz biçimdir: `UR8`, `LLC`. Girdi deseni `^(UR|UL|LL|LR)([1-8]|[A-E])$`, harf duyarsız (her harf yalnız kendi büyük ya da küçük ASCII karşılığıyla eşleşir: `ur8`, `Ur8`, `llc` kabul). Normalize yazım bütün harfleri büyük ASCII harftir.
- Harf duyarsızlık yalnız ASCII harflerle sınırlıdır: hücre önce yukarıdaki desenlerle denetlenir, sonra büyütülür. ASCII dışı karakter (ör. `ı`, `İ`, tam genişlikli rakam) hiçbir desene uymaz ve geçersizdir.
- Hiçbir gösterimde kırpma yoktur: baştaki ya da sondaki boşluk, iç boşluk, sekme ve ayraç (`" 11"`, `"1 1"`, `"1-1"`, `"UR 8"`, `"LL C"`) geçersizdir. Baştaki sıfır geçersizdir (Universal `"01"`, FDI `"011"`). Boş hücre (`""`) geçersizdir. Hücre yalnız `source_system` ile bildirilen gösterime göre yorumlanır; başka bir gösterimde geçerli olması onu geçerli yapmaz (`source_system` `"fdi"` iken `"A"` ya da `"UR8"` geçersizdir).

## Eşleme tablosu (52 diş)

Bu tablo becerinin tek eşleme kaynağıdır; hücreler normalize yazımdır.

| FDI | Universal | Palmer | Diş |
| --- | --- | --- | --- |
| 11 | 8 | UR1 | kalıcı, üst sağ, orta kesici |
| 12 | 7 | UR2 | kalıcı, üst sağ, yan kesici |
| 13 | 6 | UR3 | kalıcı, üst sağ, köpek |
| 14 | 5 | UR4 | kalıcı, üst sağ, birinci küçük azı |
| 15 | 4 | UR5 | kalıcı, üst sağ, ikinci küçük azı |
| 16 | 3 | UR6 | kalıcı, üst sağ, birinci büyük azı |
| 17 | 2 | UR7 | kalıcı, üst sağ, ikinci büyük azı |
| 18 | 1 | UR8 | kalıcı, üst sağ, üçüncü büyük azı |
| 21 | 9 | UL1 | kalıcı, üst sol, orta kesici |
| 22 | 10 | UL2 | kalıcı, üst sol, yan kesici |
| 23 | 11 | UL3 | kalıcı, üst sol, köpek |
| 24 | 12 | UL4 | kalıcı, üst sol, birinci küçük azı |
| 25 | 13 | UL5 | kalıcı, üst sol, ikinci küçük azı |
| 26 | 14 | UL6 | kalıcı, üst sol, birinci büyük azı |
| 27 | 15 | UL7 | kalıcı, üst sol, ikinci büyük azı |
| 28 | 16 | UL8 | kalıcı, üst sol, üçüncü büyük azı |
| 31 | 24 | LL1 | kalıcı, alt sol, orta kesici |
| 32 | 23 | LL2 | kalıcı, alt sol, yan kesici |
| 33 | 22 | LL3 | kalıcı, alt sol, köpek |
| 34 | 21 | LL4 | kalıcı, alt sol, birinci küçük azı |
| 35 | 20 | LL5 | kalıcı, alt sol, ikinci küçük azı |
| 36 | 19 | LL6 | kalıcı, alt sol, birinci büyük azı |
| 37 | 18 | LL7 | kalıcı, alt sol, ikinci büyük azı |
| 38 | 17 | LL8 | kalıcı, alt sol, üçüncü büyük azı |
| 41 | 25 | LR1 | kalıcı, alt sağ, orta kesici |
| 42 | 26 | LR2 | kalıcı, alt sağ, yan kesici |
| 43 | 27 | LR3 | kalıcı, alt sağ, köpek |
| 44 | 28 | LR4 | kalıcı, alt sağ, birinci küçük azı |
| 45 | 29 | LR5 | kalıcı, alt sağ, ikinci küçük azı |
| 46 | 30 | LR6 | kalıcı, alt sağ, birinci büyük azı |
| 47 | 31 | LR7 | kalıcı, alt sağ, ikinci büyük azı |
| 48 | 32 | LR8 | kalıcı, alt sağ, üçüncü büyük azı |
| 51 | E | URA | süt, üst sağ, orta kesici |
| 52 | D | URB | süt, üst sağ, yan kesici |
| 53 | C | URC | süt, üst sağ, köpek |
| 54 | B | URD | süt, üst sağ, birinci azı |
| 55 | A | URE | süt, üst sağ, ikinci azı |
| 61 | F | ULA | süt, üst sol, orta kesici |
| 62 | G | ULB | süt, üst sol, yan kesici |
| 63 | H | ULC | süt, üst sol, köpek |
| 64 | I | ULD | süt, üst sol, birinci azı |
| 65 | J | ULE | süt, üst sol, ikinci azı |
| 71 | O | LLA | süt, alt sol, orta kesici |
| 72 | N | LLB | süt, alt sol, yan kesici |
| 73 | M | LLC | süt, alt sol, köpek |
| 74 | L | LLD | süt, alt sol, birinci azı |
| 75 | K | LLE | süt, alt sol, ikinci azı |
| 81 | P | LRA | süt, alt sağ, orta kesici |
| 82 | Q | LRB | süt, alt sağ, yan kesici |
| 83 | R | LRC | süt, alt sağ, köpek |
| 84 | S | LRD | süt, alt sağ, birinci azı |
| 85 | T | LRE | süt, alt sağ, ikinci azı |

## Hesap ve çıktı

- Aritmetik hesap yoktur; her geçerli hücre eşleme tablosunda tam bir satıra düşer ve o satırın üç hücresi yazılır. Kayan nokta, yuvarlama ve kesir basamağı söz konusu değildir.
- Çıkış sütunları: girdi tablosunun bütün sütunları aynı sırayla, ardından `fdi_column`, `universal_column`, `palmer_column` bu sırayla. Kaynak gösterimin kendi sütunu da normalize yazımla doldurulur (Universal `e` → `E`, Palmer `llc` → `LLC`).
- Satır sırası ve satır sayısı değişmez. Girdi hücreleri, `tooth_column` dahil, aynen kopyalanır (normalize edilmez).
- Adı geçmeyen sütunların hücreleri denetlenmez (boş metin dahil her metin kabul) ve aynen kopyalanır.
- Aynı diş birden çok satırda geçebilir (yinelenen değer hata değildir); her satır bağımsız çevrilir.
- Satırsız tablo: üç sütun adı eklenir, `rows` boş kalır.
- Başarı çıktısı: `{"ok":true,"result":{"table":{"columns":[...],"rows":[...]}}}`.
- Kapsam dışı: fazla (süpernümerer) diş, eksik diş yorumu, karışık dentisyonda bir dişin süt mü kalıcı mı olduğunun yorumu, yüzey kodları, Haderup gibi başka gösterimler, sembollü Palmer yazımı. Karışık dentisyonda her hücre kendi yazımına göre çevrilir; hangi dişin ağızda olduğu yorumlanmaz.
- Belirlenimli: aynı girdi her işletim sisteminde bayt bayt aynı çıktıyı verir; yerel ayar, saat ve ortam kullanılmaz.

## Geçersiz durumlar

Dönüştürme becerisi olduğu için satır düzeyinde boş yazma yoktur: kurala uymayan tek bir hücre bütün girdiyi INVALID_INPUT yapar ve hiçbir satır yazılmaz. Geçersiz olanlar:

- Şemaya uymayan girdi: eksik ya da fazla alan, `table` nesne değil, `table` içinde `columns`/`rows` dışında alan, ad alanlarının metin olmaması, `source_system` değerinin üç değer dışında olması.
- Ortak tablo kuralı ihlali: sütunsuz başlık, boş ya da yinelenen sütun adı, başlık genişliğinde olmayan satır, metin olmayan hücre.
- `tooth_column` tabloda yok; üç yeni sütun adından biri tabloda var ya da ikisi aynı.
- `tooth_column` hücresi bildirilen gösterimde geçersiz. Örnekler: FDI `19` (kalıcı kadranda diş 9 yok), `50` (diş 0 yok), `56` (süt kadranında diş 6 yok), `9`, `011`, `" 11"`; Universal `0`, `33`, `01`, `U`, `AA`, `""`; Palmer `UR9`, `URF`, `UR0`, `U8`, `UR 8`, `LL C`.
- Hata: şemaya ya da bu koşullara uymayan girdi `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2.

## Elle hesaplanmış örnekler

Örnek 1 (FDI kaynak, 12 satır; kalıcı dört kadranın uç dişleri ve süt dört kadranı).

Girdi:

```json
{"fdi_column":"fdi","palmer_column":"palmer","source_system":"fdi","table":{"columns":["hasta","dis"],"rows":[["H-012","18"],["H-012","11"],["H-012","21"],["H-012","28"],["H-012","38"],["H-012","31"],["H-012","41"],["H-012","48"],["H-034","55"],["H-034","61"],["H-034","75"],["H-034","85"]]},"tooth_column":"dis","universal_column":"universal"}
```

Çıktı (çıkış 0):

```json
{"ok":true,"result":{"table":{"columns":["hasta","dis","fdi","universal","palmer"],"rows":[["H-012","18","18","1","UR8"],["H-012","11","11","8","UR1"],["H-012","21","21","9","UL1"],["H-012","28","28","16","UL8"],["H-012","38","38","17","LL8"],["H-012","31","31","24","LL1"],["H-012","41","41","25","LR1"],["H-012","48","48","32","LR8"],["H-034","55","55","A","URE"],["H-034","61","61","F","ULA"],["H-034","75","75","K","LLE"],["H-034","85","85","T","LRE"]]}}}
```

Elle yol: 18 üst sağ üçüncü büyük azı, Universal sayımının başıdır (1); üst sağda 8 diş olduğundan 11 → 8, 21 → 9, 28 → 16; alt sol 38 → 17, 31 → 24; alt sağ 41 → 25, 48 → 32. Süt: 55 üst sağ ikinci azı → A, 61 üst sol orta kesici → F, 75 alt sol ikinci azı → K, 85 alt sağ ikinci azı → T.

Örnek 2 (Universal kaynak, küçük harf ve ek sütun).

Girdi:

```json
{"fdi_column":"FDI","palmer_column":"PAL","source_system":"universal","table":{"columns":["dis","kayit"],"rows":[["3","k1"],["14","k2"],["19","k3"],["30","k4"],["e","k5"],["J","k6"],["o","k7"],["P","k8"]]},"tooth_column":"dis","universal_column":"UNI"}
```

Çıktı (çıkış 0):

```json
{"ok":true,"result":{"table":{"columns":["dis","kayit","FDI","UNI","PAL"],"rows":[["3","k1","16","3","UR6"],["14","k2","26","14","UL6"],["19","k3","36","19","LL6"],["30","k4","46","30","LR6"],["e","k5","51","E","URA"],["J","k6","65","J","ULE"],["o","k7","71","O","LLA"],["P","k8","81","P","LRA"]]}}}
```

Elle yol: Universal 3 → 1 (18), 2 (17), 3 (16); 14 → 9 (21) … 14 (26); 19 → 17 (38), 18 (37), 19 (36); 30 → 25 (41) … 30 (46). `e` → `E`: A 55, B 54, C 53, D 52, E 51. J üst sol ikinci azı 65; `o` → `O`: K 75, L 74, M 73, N 72, O 71; P alt sağ orta kesici 81. `dis` hücreleri aynen (`e`, `o`) kalır, `UNI` sütunu büyük harfle yazılır.

Örnek 3 (Palmer kaynak, harf duyarsız okuma).

Girdi:

```json
{"fdi_column":"fdi","palmer_column":"palmer","source_system":"palmer","table":{"columns":["dis"],"rows":[["ur8"],["UL3"],["LLc"],["LRb"],["lr5"]]},"tooth_column":"dis","universal_column":"universal"}
```

Çıktı (çıkış 0):

```json
{"ok":true,"result":{"table":{"columns":["dis","fdi","universal","palmer"],"rows":[["ur8","18","1","UR8"],["UL3","23","11","UL3"],["LLc","73","M","LLC"],["LRb","82","Q","LRB"],["lr5","45","29","LR5"]]}}}
```

Örnek 4 (satırsız tablo).

Girdi:

```json
{"fdi_column":"fdi","palmer_column":"palmer","source_system":"fdi","table":{"columns":["dis"],"rows":[]},"tooth_column":"dis","universal_column":"universal"}
```

Çıktı (çıkış 0):

```json
{"ok":true,"result":{"table":{"columns":["dis","fdi","universal","palmer"],"rows":[]}}}
```

Örnek 5 (geçersiz): Örnek 1 girdisinde tek bir hücre `"19"` (ya da `"50"`, `"56"`) olursa; Örnek 2 girdisinde tek bir hücre `"33"` ya da `"U"` olursa; Örnek 3 girdisinde tek bir hücre `"UR9"` ya da `"LL C"` olursa; Örnek 1 girdisinde `source_system` `"FDI"` olursa ya da `palmer_column` `"hasta"` olursa çıktı (çıkış 2):

```json
{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}
```

## Zincirde yeri

Tek beceri tek işlev (standart §2, §3): yalnız gösterim dönüşümü yapar. Okuma `csv-table-read`, birleştirme `table-join`, sıralama `table-sort-rows`, yazma `table-xlsx-write` ile yapılır; çıktı ortak tablo olduğu için bu becerilere doğrudan girer.
