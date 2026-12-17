# gs1-element-string-parse 0.1.0 sözleşmesi

Görev: her satırda GS1 DataMatrix'ten okunmuş ham içeriği (eleman dizgisi) (01) GTIN, (17) son kullanma tarihi, (10) parti ve (21) seri alanlarına ayırır ve bunları dört yeni sütun olarak tablonun sonuna ekler. Kaynak: GS1 Genel Spesifikasyonları'ndaki (kamuya açık yayın) uygulama tanımlayıcısı (AI) 01, 17, 10, 21'in uzunluk ve biçim gerçekleri ile GS1 mod-10 kontrol hanesi yöntemi; bu dört veri öğesinin ilaç ambalajındaki karşılığı (ürün tanımlayıcı, seri numarası, parti numarası, son kullanma tarihi) kamu malı eşdeğer olarak ABD Gıda ve İlaç Dairesi'nin (FDA) İlaç Tedarik Zinciri Güvenliği Yasası (DSCSA) ürün tanımlayıcı yönergelerinde (ABD hükümeti belgeleri, kamu malı) tanımlanır. Yalnız uzunluk ve biçim gerçekleri kendi sözlerimizle yazılmıştır; GS1 metni, tabloları ya da örnekleri kopyalanmamış, uygulama bağlamındaki depolardan (ör. lamoda/gs1-barcode-parser) kod alınmamıştır; aşağıdaki örnek içerikler bu sözleşme için uydurulmuştur. Bu oturumda ağ olmadığı için belgelerdeki yerler doğrulanamadı; bağlayıcı olan bu sözleşmedeki kurallar ve ayrıştırma sırasıdır.

Girdi: `{"table": ortak tablo, "code_column": ad, "separator": metin, "century": metin, "gtin_column": ad, "expiry_column": ad, "batch_column": ad, "serial_column": ad}`; sekiz alanın hepsi zorunludur (varsayılan değer yoktur); başka alan yok. Ortak tablo `{"columns": [ad, ...], "rows": [[metin, ...], ...]}` biçimindedir. Başarı yanıtı `{"ok":true,"result":{"table":{"columns":[...],"rows":[...]}}}`.

## Kapsam

- Tek işlev: bir satırın ham içeriğini yalnız dört tanımlayıcıya ayırmak. GTIN'in GTIN-13'e çevrilmesi, tarih farkı (miad) hesabı (`date-diff-days`), süzme ve sıralama zincirin öteki becerilerinin işidir.
- Kapsam dışı: parantezli okunur biçim (`(01)…(17)…`; `(` tanımlayıcı yerinde bilinmeyen tanımlayıcıdır, INVALID_INPUT), 01, 17, 10, 21 dışındaki bütün tanımlayıcılar (ör. 00, 11, 15, 30, 240, 714), GS1 Digital Link (web adresi biçimi), ITF ve GS1-128 gibi başka simgeler (`]d2` dışındaki simge tanımlayıcıları atılmaz), görüntü çözme (beceri okunmuş metni alır) ve Karekod doğrulama servisi (İlaç Takip Sistemi, İTS) sorgusu. Seri numarasının benzersizliği denetlenmez.

## İstek alanları

- `separator`: alan ayırıcı; JSON metni, uzunluğu 1–4 karakter (Unicode kod noktası sayısı). ASCII rakam (`0`–`9`) içeremez. Gerçek GS karakteri (U+001D, JSON'da `"\u001d"`) de, CSV'de görünür olsun diye `"|"` ya da `"<GS>"` gibi bir yer tutucu da kullanılabilir. Boş metin, 5 ve daha uzun metin, rakam içeren metin (`"1"`, `"|0"`) ve metin olmayan değer geçersizdir. Satır olmasa da doğrulanır.
- `century`: yüzyıl öneki; tam iki ASCII rakamlı metin, desen `^[0-9]{2}$` (`"20"`, `"21"`, `"00"` geçerli; `"2"`, `"020"`, `"2a"`, sayı tipi `20` geçersiz). Satır olmasa da doğrulanır. Yıl = `century` ile içerikteki iki haneli YY'nin yan yana yazılmasıdır (`"20"` + `27` → 2027). GS1'in tarama anındaki saate göre yüzyıl seçen kayan pencere kuralı uygulanmaz, çünkü sonuç saate bağlı olmamalıdır (§6); yüzyıl her zaman istekten gelir.
- `code_column` tabloda vardır. Dört yeni sütun adı (`gtin_column`, `expiry_column`, `batch_column`, `serial_column`) tabloda yoktur ve birbirinden farklıdır.

## Değişken alan karakter kümesi (82 karakter)

Parti (10) ve seri (21) değerlerindeki her karakter şu kümeden olmalıdır: ASCII rakamlar `0`–`9` (10), büyük harfler `A`–`Z` (26), küçük harfler `a`–`z` (26) ve şu 20 işaret: `!` `"` `%` `&` `'` `(` `)` `*` `+` `,` `-` `.` `/` `:` `;` `<` `=` `>` `?` `_`. Kümede olmayanlar (ör. boşluk, `#`, `$`, `@`, `[`, `\`, `]`, `^`, `` ` ``, `{`, `|`, `}`, `~`, denetim karakterleri, `Ç`, `ı` gibi ASCII dışı harfler) değişken alanda geçersizdir. Harfler olduğu gibi korunur (büyük/küçük harf dönüşümü yok).

## Ayrıştırma (bağlayıcıdır)

Her satırın `code_column` hücresi c için:

1. c `]d2` ile başlıyorsa (birebir, küçük `d`) bu üç karakter atılır; yalnız başta ve bir kez. `]D2`, `]C1`, `]Q3` gibi başka önekler atılmaz ve tanımlayıcı yerinde geçersiz kalır.
2. Kalan metin boşsa (`""` ya da yalnız `]d2`) girdi geçersizdir. Kırpma yapılmaz: baştaki ya da sondaki boşluk tanımlayıcı yerinde ya da değişken alanda geçersizdir.
3. Konum p = 0'dan başlayarak metin bitene kadar:
   - p'deki iki karakter tanımlayıcıdır ve tam olarak `01`, `17`, `10` ya da `21` olmalıdır; değilse (bilinmeyen tanımlayıcı, rakam olmayan karakter, ayırıcı ya da yalnız bir karakter kalmışsa) girdi geçersizdir.
   - Aynı tanımlayıcı bir içerikte ikinci kez gelirse girdi geçersizdir (değerleri aynı olsa da).
   - `01` (GTIN): ardından tam 14 ASCII rakam gelir; eksikse ya da rakam olmayan varsa geçersizdir. Kontrol hanesi doğrulanır: ilk 13 hanenin en sağındakinden sola doğru ağırlıklar 3, 1, 3, 1, …; toplam = Σ hane × ağırlık; beklenen hane = (10 − toplam mod 10) mod 10; 14. hane buna eşit değilse geçersizdir. Ör. `0869999000012` → toplam 105 → hane 5 → `08699990000125`.
   - `17` (son kullanma): ardından tam 6 ASCII rakam YYAAGG gelir. Yıl Y = `century` × 100 + YY. Ay 01–12 olmalıdır. GG = `00` ise ayın son günü demektir; değilse 1 ≤ GG ≤ ayın gün sayısı. Ayın gün sayısı proleptik Gregoryen takvimdedir: Şubat, yıl 400'e bölünüyorsa ya da 4'e bölünüp 100'e bölünmüyorsa 29, değilse 28 gündür; Nisan, Haziran, Eylül, Kasım 30, öteki aylar 31 gündür. Bu kural aritmetikle uygulanır (0000 yılı artık yıldır; tarih kütüphanesi sınırları kullanılmaz). Ör. `century` `"20"`: `250229` geçersiz, `280229` geçerli, `260200` → 2026-02-28, `280200` → 2028-02-29; `century` `"21"`: `000200` → 2100-02-28.
   - Sabit uzunluklu bir alandan (01, 17) sonra ayırıcı gerekmez. Hemen ardından ayırıcı geliyorsa bir kez atlanır (isteğe bağlı ayırıcı).
   - `10` (parti) ve `21` (seri): değer, tanımlayıcıdan sonra ayırıcı metninin ilk geçtiği yere kadar ya da (ayırıcı yoksa) içeriğin sonuna kadar olan karakterlerdir; ayırıcı varsa atlanır. Değer 1–20 karakter olmalı ve her karakteri 82 karakterlik kümeden olmalıdır. Uzunluk sınırı alanı kendiliğinden bitirmez: değer önce ayırıcıya ya da sona kadar alınır, sonra 20'yi aşıyorsa girdi geçersizdir. Boş değer (tanımlayıcıdan hemen sonra ayırıcı ya da içerik sonu) geçersizdir.
   - Ayırıcı yalnız bir alanın bitişinde yer alabilir: içerik ayırıcıyla başlayamaz, ayırıcıyla bitemez (sondaki ayırıcı geçersizdir) ve iki ayırıcı art arda gelemez (ikincisi tanımlayıcı yerine düşer).
4. Değişken uzunluklu bir alanın ardından başka alan gelecekse ayırıcı zorunludur. Ayırıcı yoksa alan içeriğin sonuna kadar uzar: `10ABC21XYZ` içeriği parti `ABC21XYZ`, seri boş olarak ayrışır (21 ayrı alan sayılmaz). Değer ayırıcı metnini içeremez; ayırıcı 82 karakterlik kümeden karakterler taşıyorsa (ör. `"<GS>"`) değerde ilk geçtiği yer alanı bitirir: ayırıcı `"<GS>"` iken `10X<G-7<GS>21q/9` → parti `X<G-7`, seri `q/9`.

Tanımlayıcıların sırası serbesttir. İçerikte bulunmayan tanımlayıcının çıkış hücresi boş metindir (`""`); dördünün de bulunması zorunlu değildir, ama en az bir alan olmalıdır (2. adım).

## Çıkış

- Sütun sırası: girdi sütunları kendi sırasıyla ve hücreleri değiştirilmeden (ham içerik `]d2` önekiyle birlikte aynen kalır), ardından `gtin_column`, `expiry_column`, `batch_column`, `serial_column` bu sırayla.
- `gtin_column`: 14 rakam, baştaki sıfırlar korunur (GTIN-13'e çevrilmez). `expiry_column`: `YYYY-AA-GG` (yıl 4, ay 2, gün 2 rakam; GG `00` ise çözülmüş son gün yazılır). `batch_column`, `serial_column`: içerikteki değer birebir. Yoksa `""`.
- Satır sayısı ve sırası değişmez. Satırlar bağımsızdır: aynı içerik, aynı GTIN ya da aynı seri birden çok satırda gelebilir ve her biri ayrı ayrıştırılır; teklik denetimi yoktur.
- Satırsız tablo: yalnız dört yeni sütun adı eklenir, `rows` boş kalır. `separator`, `century`, `code_column`'un varlığı ve ad çakışmaları yine denetlenir.

## Adlar, hücreler ve ortak kurallar

- Ortak tablo: en az bir sütun; sütun adları boş olmayan ve birbirinden farklı metinlerdir; her hücre JSON metnidir; her satır başlık genişliğindedir.
- Ad eşleşmesi birebir dizgi eşitliğidir: kırpma yok, Unicode normalleştirmesi yok, harf duyarlı (`Karekod` ile `karekod` farklı sütundur; tabloda `GTIN` varken `gtin` yeni ad olarak yazılabilir); yalnız boşluktan oluşan ad (`" "`) geçerli bir addır ve olduğu gibi eşlenir. Boş ad (`""`) geçersizdir.
- `code_column` hücreleri ondalık metin değildir; ondalık metin deseni uygulanmaz. Boş hücre (`""`) geçersizdir (boş içerik).
- Adı geçmeyen sütunların hücreleri denetlenmez (boş olabilir) ve aynen taşınır.
- Girdi JSON'unda yinelenen anahtar standart §5.2 gereği `INVALID_JSON`'dur (bu becerinin kuralı değildir); yinelenen sütun adı geçersizdir.
- Kurala uymayan tek bir hücre ya da alan bütün girdiyi INVALID_INPUT yapar; kısmi sonuç yazılmaz (desteklenmeyen tanımlayıcı taşıyan tek bir karekod da bütün girdiyi geçersiz yapar).
- Hata: şemaya ya da bu koşullara uymayan girdi `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2.
- Belirlenimli: sayı hesabı yalnız tam sayı aritmetiğidir (kontrol hanesi, artık yıl); kayan nokta, saat, saat dilimi ve yerel ayar kullanılmaz; aynı girdi her işletim sisteminde bayt bayt aynı çıktıyı verir.

## Elle hesaplanmış örnekler (GTIN'ler ve değerler uydurmadır)

Kontrol haneleri: `0869999000012` → 5 (`08699990000125`); `0869999000025` → 5 (`08699990000255`); `1869999000013` → 9 (`18699990000139`); `0869999000123` → 8 (`08699990001238`).

Örnek 1 (`separator` `"|"`, `century` `"20"`):

Girdi: `{"table":{"columns":["satir","karekod"],"rows":[["1","]d201086999900001251727113010LOT-A12|21SN0001x"],["2","21ABC%25|010869999000025517260200"],["3","0118699990000139|172802001037B"],["4","10ABC21XYZ"]]},"code_column":"karekod","separator":"|","century":"20","gtin_column":"gtin","expiry_column":"skt","batch_column":"parti","serial_column":"seri"}`

Ayrıştırma:
- Satır 1: `]d2` atılır; `01` → `08699990000125` (hane 5 doğru); `17` → `271130` → 2027-11-30; `10` → `LOT-A12` (`|`'a kadar); `21` → `SN0001x` (sona kadar).
- Satır 2: `21` → `ABC%25`; `01` → `08699990000255`; `17` → `260200`, GG 00 → 2026 artık yıl değil → 2026-02-28. Parti yok → `""`.
- Satır 3: `01` → `18699990000139`; ardından isteğe bağlı ayırıcı `|` atlanır; `17` → `280200` → 2028 artık yıl → 2028-02-29; `10` → `37B`. Seri yok → `""`.
- Satır 4: `10` → ayırıcı yok, değer sona kadar `ABC21XYZ` (8 karakter); GTIN, tarih, seri `""`.

Çıktı: `{"ok":true,"result":{"table":{"columns":["satir","karekod","gtin","skt","parti","seri"],"rows":[["1","]d201086999900001251727113010LOT-A12|21SN0001x","08699990000125","2027-11-30","LOT-A12","SN0001x"],["2","21ABC%25|010869999000025517260200","08699990000255","2026-02-28","","ABC%25"],["3","0118699990000139|172802001037B","18699990000139","2028-02-29","37B",""],["4","10ABC21XYZ","","","ABC21XYZ",""]]}}}`, çıkış 0.

Örnek 2 (`separator` `"<GS>"`, `century` `"21"`; denetlenmeyen boş not sütunu):

Girdi: `{"table":{"columns":["not","kod"],"rows":[["","010869999000123817300400"],["","10X<G-7<GS>21q/9"],["kutu","17000200<GS>0108699990001238"]]},"code_column":"kod","separator":"<GS>","century":"21","gtin_column":"G","expiry_column":"E","batch_column":"B","serial_column":"S"}`

Ayrıştırma:
- Satır 1: `01` → `08699990001238`; `17` → `300400` → 2130-04-30 (yüzyıl `21`).
- Satır 2: `10` → ilk `<GS>`'a kadar `X<G-7` (`<`, `G`, `-` kümededir); `21` → `q/9`.
- Satır 3: `17` → `000200` → 2100 yılı 100'e bölünür, 400'e bölünmez → artık değil → 2100-02-28; isteğe bağlı `<GS>` atlanır; `01` → `08699990001238`.

Çıktı: `{"ok":true,"result":{"table":{"columns":["not","kod","G","E","B","S"],"rows":[["","010869999000123817300400","08699990001238","2130-04-30","",""],["","10X<G-7<GS>21q/9","","","X<G-7","q/9"],["kutu","17000200<GS>0108699990001238","08699990001238","2100-02-28","",""]]}}}`, çıkış 0.

Örnek 3 (satırsız): Örnek 1'in `rows` alanı `[]` → `{"ok":true,"result":{"table":{"columns":["satir","karekod","gtin","skt","parti","seri"],"rows":[]}}}`, çıkış 0. Satırsız olsa da `separator` `""` ya da `"1"`, `century` `"2"`, tabloda olmayan `code_column` ya da tabloda zaten var olan yeni sütun adı INVALID_INPUT verir.

Örnek 4 (geçersiz; Örnek 1'in isteğinde tek bir karekod hücresi ya da alan şöyle olursa, her biri tek başına `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2):
- Karekod hücresi: `""`; `]d2`; `(01)08699990000125` (parantezli biçim); `0108699990000126` (kontrol hanesi 5 olmalı); `010869999000012` (13 hane); `17251301` (ay 13); `17250230` (30 Şubat); `17250229` (2025 artık değil); `1112345` (bilinmeyen 11); `10A|10B` (10 iki kez); `10ABCDEFGHIJKLMNOPQRSTU` (21 karakter); `10|21X` (boş parti); `10ABC|` (sonda ayırıcı); `0108699990000125|` (sonda ayırıcı); `|10ABC` (başta ayırıcı); `10A||21B` (art arda ayırıcı); `10AB C` (boşluk kümede değil); `10ÇA` (ASCII dışı); ` 10ABC` (baştaki boşluk); `]C10108699990000125` (başka simge öneki).
- İstek: `separator` `""`, `"12"`, `"<GS>|"` (5 karakter) ya da sayı tipi; `century` `"2"`, `"2a"` ya da sayı tipi `20`; `code_column` tabloda yok (ör. `"Karekod"`); `gtin_column` `"satir"` (tabloda var); `batch_column` ile `serial_column` aynı ad; herhangi bir zorunlu alan eksik; fazladan alan (ör. `"ais":["01","17"]`, `"strict":true`); satır başlık genişliğinde değil.
