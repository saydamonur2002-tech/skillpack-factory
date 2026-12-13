# mtbf-mttr 0.1.0 sözleşmesi

Görev: her satırda toplam çalışma süresi, arıza sayısı ve toplam onarım süresinden MTBF'yi, MTTR'yi ve içsel kullanılabilirliği (Ai) hesaplar ve üç sabit adlı yeni sütun olarak en sona ekler. Kaynak: MIL-HDBK-338B, Electronic Reliability Design Handbook (ABD Savunma Bakanlığı el kitabı; ABD hükümeti belgesi, kamu malı) tanımları: MTBF = toplam çalışma süresi / arıza sayısı, MTTR = toplam onarım süresi / onarım (arıza) sayısı, içsel kullanılabilirlik Ai = MTBF / (MTBF + MTTR). Bu ortam ağsız olduğu için belge metni burada yeniden doğrulanamadı; bölüm numarası verilmez, yalnız tanımlar kullanılır. Kod alınmamıştır; yalnız tanım ve formül.

Girdi: `{"table": ortak tablo, "uptime_column": ad, "failures_column": ad, "repair_column": ad, "decimals": 0–8 tam sayı, "availability_decimals": 0–8 tam sayı}`; beş alanın hepsi zorunlu, başka alan yok. Üç sütun adı birbirinden farklıdır.

## Anlam ve kapsam

- Bir satır = bir birim (makine, ekipman). Satır başına U toplam çalışma süresi (arızalar arası çalışma süresi toplamı), n arıza sayısı, R toplam onarım süresidir.
- Bütün süreler aynı birimdedir (ör. saat); beceri birim dönüştürmez, sonuç girdinin biriminde çıkar (`mtbf` ve `mttr` süre birimi, `availability` birimsiz oran).
- Zincirde (uygulama 013-01) bu adım `table-group-sum` (makine başına U ve R toplamı) ve `table-group-count` (makine başına arıza sayısı) sonuçlarının `table-join` ile birleştirilmesinden sonra gelir; girdisi makine başına bir satırdır. Gruplama, toplama ve birleştirme bu becerinin işi değildir.
- `availability` oran olarak yazılır (0 ile 1 arası, ör. `0.9804`); yüzdeye çevirme yapılmaz.
- Kapsam dışı: güven aralığı (ki-kare alt sınırı), işletimsel ya da elde edilen kullanılabilirlik (lojistik ve önleyici bakım süreleri), arıza dağılımı (Weibull) ve eşik işaretleme (sonraki adım `table-threshold-flag`).

## Girdi değerleri

- U ondalık metin ve > 0 (`0`, `-0` geçersiz; çalışma süresi olmayan birimin güvenilirlik verisi yoktur).
- n ondalık metin, tam sayı değerli ve ≥ 0 (`3.0` tam sayıdır ve 3 sayılır, `3.5` geçersiz, `-1` geçersiz; `-0` sıfırdır).
- R ondalık metin ve ≥ 0 (`0` geçerlidir: anında giderilen arıza).
- n = 0 ise R = 0 olmalıdır (arıza yokken onarım süresi tutarsızdır → bütün girdi geçersiz).
- `decimals` ve `availability_decimals` JSON tam sayısıdır, 0 ≤ değer ≤ 8 (`2.0`, `"2"`, `true`, `9`, `-1` geçersiz) ve satır olmasa da doğrulanır.

## Hesap (satır başına, kesin kesir; kayan nokta yok, ara yuvarlama yok)

- n ≥ 1 ise: MTBF = U / n; MTTR = R / n; Ai = MTBF / (MTBF + MTTR) = U / (U + R). Ai yuvarlanmamış kesin MTBF ve MTTR'den hesaplanır, yazılmış (yuvarlanmış) değerlerden değil. U > 0 olduğundan payda hiçbir zaman 0 değildir; 0 < Ai ≤ 1, R = 0 ise Ai = 1.
- n = 0 ise (arıza yok): MTBF, MTTR ve Ai tanımsızdır; üç çıkış hücresi boş metin `""` yazılır. Satır geçersiz sayılmaz. (Zincir 013-01'de inner join yalnız arızası olan makineleri taşıdığı için bu durum doğmaz; kullanıcı tablosunda doğabilir. Boş hücreyi sayısal bekleyen sonraki adımlar geçersiz sayar.)
- Yazım: `mtbf` ve `mttr` `decimals` kesir basamağına, `availability` `availability_decimals` kesir basamağına `half_up` ile (tam yarıda sıfırdan uzağa: `5.25`, 1 basamak → `5.3`) yuvarlanır ve her zaman tam o kadar kesir basamağıyla yazılır (basamak 0 ise nokta yazılmaz; `250`/`250.00`). Üs yok; `-0` yazılmaz (sıfır `0`, `0.00` vb.).
- Yuvarlanmış `mtbf` ya da `mttr`'nin tam kısmı 32 basamağı aşarsa (yuvarlamayla 10^32'ye ulaşma dahil) bütün girdi geçersizdir.

## Çıkış

- Başarı: `{"ok":true,"result":{"table": çıkış tablosu}}`, çıkış 0.
- Çıkış sütunları: girdi sütunları kendi sırasıyla ve hücreleri değiştirilmeden, ardından `mtbf`, `mttr`, `availability`. Satır sayısı ve sırası değişmez.
- Satırlar bağımsızdır: aynı makine kimliği iki kez gelirse ikisi ayrı hesaplanır, birleştirme yok, yinelenme geçersizlik değildir.
- Üç sabit addan biri girdi tablosunda zaten varsa girdi geçersizdir.
- Satırsız tablo: yalnız üç sütun adı eklenir, `rows` boş kalır (`decimals` ve `availability_decimals` yine doğrulanır).

## Ortak kurallar

- Ortak tablo: `{"columns": [ad, ...], "rows": [[metin, ...], ...]}`; en az bir sütun; sütun adları boş olmayan ve birbirinden farklı metinlerdir; her hücre JSON metnidir; her satır başlık genişliğindedir. Ad eşleşmesi birebir dizgi eşitliğidir: kırpma yok, harf duyarlı (`MTBF` ile `mtbf` ayrı addır; tabloda `MTBF` bulunması sorun değildir); yalnız boşluktan oluşan ad (`" "`) geçerlidir ve olduğu gibi eşlenir. Adı geçen sütunlar tabloda vardır.
- Ondalık metin deseni `^-?[0-9]{1,32}(\.[0-9]{1,8})?$` (nokta ayraç; `-0` sıfırdır ve çıkışta `-0` yazılmaz). Adı geçen üç sütunda boş hücre (`""`), yalnız boşluklu ya da başı/sonu boşluklu hücre, `+2`, `.5`, `2.`, `2,5`, `1e2` desene uymaz ve geçersizdir.
- Adı geçmeyen sütunların hücreleri (ör. makine adı) denetlenmez (boş olabilir) ve aynen taşınır.
- Yinelenen JSON anahtarı §5.2 gereği `INVALID_JSON`'dur; yinelenen sütun adı geçersizdir.
- Adı geçen sütunlarda kurala uymayan tek bir hücre bütün girdiyi INVALID_INPUT yapar.
- Hata: şemaya ya da bu koşullara uymayan girdi `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2.

## Elle hesaplanmış örnekler

Örnek 1 (`decimals` 2, `availability_decimals` 4; arızasız satır dahil):

Girdi: `{"table":{"columns":["makine","calisma_saat","ariza_adet","onarim_saat"],"rows":[["M1","1000","4","20"],["M2","500","3","7"],["M3","720","0","0"]]},"uptime_column":"calisma_saat","failures_column":"ariza_adet","repair_column":"onarim_saat","decimals":2,"availability_decimals":4}`

Hesap: M1: MTBF 1000/4 = 250 → `250.00`; MTTR 20/4 = 5 → `5.00`; Ai 1000/1020 = 0.980392… → `0.9804`. M2: MTBF 500/3 = 166.666… → `166.67`; MTTR 7/3 = 2.333… → `2.33`; Ai 500/507 = 0.986193… → `0.9862`. M3: n = 0, R = 0 → üç hücre `""`.

Çıktı: `{"ok":true,"result":{"table":{"columns":["makine","calisma_saat","ariza_adet","onarim_saat","mtbf","mttr","availability"],"rows":[["M1","1000","4","20","250.00","5.00","0.9804"],["M2","500","3","7","166.67","2.33","0.9862"],["M3","720","0","0","","",""]]}}}`

Örnek 2 (`decimals` 1, `availability_decimals` 3; tam yarı, `2.0` arıza sayısı, sıfır onarım):

Girdi: `{"table":{"columns":["ekipman","U","n","R"],"rows":[["P-1","10.5","2","0.25"],["P-2","8","2.0","0"]]},"uptime_column":"U","failures_column":"n","repair_column":"R","decimals":1,"availability_decimals":3}`

Hesap: P-1: MTBF 10.5/2 = 5.25 → `5.3` (tam yarı, sıfırdan uzağa); MTTR 0.25/2 = 0.125 → `0.1`; Ai 10.5/10.75 = 0.976744… → `0.977`. P-2: n = 2; MTBF 4 → `4.0`; MTTR 0 → `0.0`; Ai 8/8 = 1 → `1.000`.

Çıktı: `{"ok":true,"result":{"table":{"columns":["ekipman","U","n","R","mtbf","mttr","availability"],"rows":[["P-1","10.5","2","0.25","5.3","0.1","0.977"],["P-2","8","2.0","0","4.0","0.0","1.000"]]}}}`

Örnek 3 (satırsız): `{"table":{"columns":["makine","U","n","R"],"rows":[]},"uptime_column":"U","failures_column":"n","repair_column":"R","decimals":2,"availability_decimals":4}` → `{"ok":true,"result":{"table":{"columns":["makine","U","n","R","mtbf","mttr","availability"],"rows":[]}}}`

Örnek 4 (geçersiz): Örnek 1'de M1'in `calisma_saat` hücresi `"0"` ya da `""`, ya da `ariza_adet` hücresi `"2.5"` ya da `"-1"`, ya da M3'ün `onarim_saat` hücresi `"3"` (arıza 0 iken onarım > 0), ya da `"decimals":9`, ya da tabloda `mtbf` adlı sütun varsa, ya da `uptime_column` ile `repair_column` aynı adsa çıktı `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2.
