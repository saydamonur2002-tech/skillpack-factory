# cvss31-base-score 0.1.0 sözleşmesi

Görev: her satırda bir CVSS v3.1 vektör metninden taban skoru ve nitel önem düzeyini hesaplar ve iki yeni sütun olarak en sona ekler. Kaynak: FIRST, "Common Vulnerability Scoring System v3.1: Specification Document" (2019), taban metrik formülleri (§7.1), nitel önem ölçeği (§5) ve Roundup tanımı (Ek A); kamu malı eşdeğeri: ABD NIST Ulusal Zafiyet Veritabanı (NVD) CVSS v3.1 hesaplayıcı belgeleri (ABD hükümeti çalışması). Atıflar bellekten yazılmıştır, doğrulanmadı. Belirtimin metni ve tabloları kopyalanmaz, kod alınmaz; aşağıdaki ağırlıklar ve formüller kendi sözlerimizle yazılmış sayısal tanımlardır. Ağırlıklar da bellekten yazılmıştır ve kaynak metinle karşılaştırılarak doğrulanmamıştır.

Girdi: `{"table": ortak tablo, "vector_column": ad, "score_column": ad, "severity_column": ad}`; dört alan da zorunludur; başka alan yok.

## Kapsam

- Zincir: siber güvenlik sektöründe 090-01 (CVSS v3.1 taban skoru) ve 090-10 (zafiyet yönetimi) uygulamaları; önceki adım `csv-table-read`, sonraki adımlar `table-sort-rows` (skor sütunu `decimal` türüyle sıralanabilir) ve `table-xlsx-write`. Beceri yalnız taban skor hesabını yapar; sıralama, eşik işaretleme, varlık riskiyle çarpma ya da rapor bu becerinin işi değildir.
- Hiçbir çıktı güvenlik denetimi, sızma testi raporu, uyum belgesi ya da resmî zafiyet değerlendirmesi değildir. Skor yalnız verilen vektör metninin aritmetik sonucudur; vektördeki metrik değerlerinin doğru seçilip seçilmediği denetlenmez.
- Yalnız taban (Base) metrik grubu. Zamansal (Temporal: `E`, `RL`, `RC`) ve çevresel (Environmental: `CR`, `IR`, `AR`, `MAV`, `MAC`, `MPR`, `MUI`, `MS`, `MC`, `MI`, `MA`) metrikler kapsam dışıdır. Kip (`mode`, `action`) alanı yoktur; zamansal ya da çevresel skor seçilemez (standart §3).
- Ara değerler (ISS, Impact, Exploitability) çıktıya yazılmaz. Karar: kapsam dışı; gerekçe: kesin kesirde bu değerler çok uzun kesirlerdir ve belirtimde bunlar için ayrı bir yuvarlama kuralı yoktur; isteğe bağlı sütun kip benzeri seçenek doğurur. Yalnız taban skor ve önem düzeyi yazılır.

## Vektör hücre dilbilgisi

Hücre (tam eşleşme, başta ve sonda hiçbir ek karakter yok, satır sonu dahil): `"CVSS:3.1/" parça ("/" parça)*`.

- Önek tam olarak `CVSS:3.1/` (büyük harf, ASCII) olmalıdır. Karar: önek zorunludur; gerekçe: sürüm bilgisi olmayan vektör v3.0 ya da v4.0 vektörüyle karıştırılabilir. Öneksiz vektör (`AV:N/AC:L/...`), `CVSS:3.0/`, `CVSS:4.0/`, `CVSS:3.1` (eğik çizgisiz), `cvss:3.1/`, parantezli yazım ve önekte boşluk geçersizdir.
- Önekten sonra `/` ile ayrılmış tam olarak sekiz parça gelir. Her parça `ad:değer` biçimindedir; ad ve değer arasında tek `:` bulunur. İzinli adlar ve değerler (birebir, harf duyarlı; küçük harf geçersiz):
  - `AV`: `N`, `A`, `L`, `P`
  - `AC`: `L`, `H`
  - `PR`: `N`, `L`, `H`
  - `UI`: `N`, `R`
  - `S`: `U`, `C`
  - `C`, `I`, `A`: `H`, `L`, `N`
- Sekiz taban metriğinin her biri tam bir kez geçer. Eksik metrik ve yinelenen metrik (aynı değerle bile, ör. `AV:N/AV:N`) geçersizdir.
- Sıra kararı: parçaların sırası serbesttir (`CVSS:3.1/C:H/I:H/A:H/S:U/UI:N/PR:N/AC:L/AV:N` geçerlidir ve belirtimdeki sırayla yazılmış vektörle aynı skoru verir). Gerekçe: belirtim sırayı tercih olarak verir, zorunlu kılmaz (bellekten); sıra skoru değiştirmez; yineleme ve eksiklik ise skoru belirsiz kılar, bu yüzden geçersizdir.
- Zamansal ve çevresel metrik kararı: sekiz taban metriği dışındaki her parça, değeri `X` (tanımsız) olsa bile, vektörü geçersiz yapar (`/E:X`, `/RL:O`, `/MAV:N`, `/CR:H`). Gerekçe: yalnız taban skoru hesaplanır; yok sayma, kullanıcının çevresel skor aldığını sanmasına yol açar.
- Boş parça (`//`, sonda `/`, önekten hemen sonra `/`), `:` içermeyen ya da birden çok `:` içeren parça, bilinmeyen ad, bilinmeyen değer, boşluk (baş, son, ara), sekme, satır sonu, ASCII dışı karakter geçersizdir. Kırpma, harf dönüştürme ya da Unicode normalizasyonu yapılmaz. Boş hücre (`""`) geçersizdir.

## Geçersiz vektör kararı

Kurala uymayan tek bir vektör hücresi bütün girdiyi INVALID_INPUT yapar; satır etiketi üretilmez. Gerekçe: beceri denetleyici değil hesaplayıcıdır; boş ya da etiketli skor hücresi zincirde `table-sort-rows` (`decimal`) adımını bozar ya da bir zafiyetin listede sessizce dibe düşmesine yol açar; fabrikanın öteki hesaplayıcılarıyla (`subnet-calc`) aynı kuraldır.

## Ağırlıklar

Ağırlıklar yüzde birimle tam sayı olarak verilir; ağırlık = değer / 100 (ör. `AV:N` → 85/100). Bellekten yazılmıştır, doğrulanmadı.

| Metrik | Değerler (× 1/100) |
| --- | --- |
| AV | N 85, A 62, L 55, P 20 |
| AC | L 77, H 44 |
| PR, `S:U` iken | N 85, L 62, H 27 |
| PR, `S:C` iken | N 85, L 68, H 50 |
| UI | N 85, R 62 |
| C, I, A | H 56, L 22, N 0 |

## Hesap (kesin kesir; kayan nokta yok)

Bütün değerler kesin rasyonel sayıdır (Python `fractions.Fraction` ya da eşdeğeri). Sabitler de kesindir: 6.42 = 642/100, 7.52 = 752/100, 0.029 = 29/1000, 3.25 = 325/100, 0.02 = 2/100, 8.22 = 822/100, 1.08 = 108/100.

1. ISS = 1 − (1 − C)·(1 − I)·(1 − A).
2. Impact:
   - `S:U`: Impact = 6.42·ISS.
   - `S:C`: Impact = 7.52·(ISS − 0.029) − 3.25·(ISS − 0.02)^15 (üs 15, kesin; ISS − 0.02 negatifse kuvvet de negatiftir).
3. Exploitability = 8.22·AV·AC·PR·UI (PR ağırlığı `S` değerine göre tablodan seçilir).
4. Impact ≤ 0 ise taban skor 0'dır (`0.0`); Exploitability'ye bakılmaz.
5. Değilse:
   - `S:U`: x = min(Impact + Exploitability, 10).
   - `S:C`: x = min(1.08·(Impact + Exploitability), 10).
   - Taban skor = Roundup(x).

Roundup (belirtim Ek A'daki tamsayı yöntemi, kesin kesre uyarlanmış):

- y = x·100000 kesin hesaplanır ve en yakın tamsayıya `half_up` ile yuvarlanır: n = ⌊y⌋, y − ⌊y⌋ ≥ 1/2 ise n = ⌊y⌋ + 1 (tam yarıda yukarı; x ≥ 0 olduğundan sıfırdan uzağa ile aynıdır).
- n, 10000'e tam bölünüyorsa skor = n / 100000; değilse skor = (⌊n / 10000⌋ + 1) / 10.
- Sonuç her zaman 0.1'in katıdır ve 0.0 ≤ skor ≤ 10.0'dır.
- Saf tavandan (⌈10·x⌉ / 10) farkı: x bir 0.1 katını milyonda 5'ten az aşıyorsa (yani y bir 10000 katını 1/2'den az aşıyorsa) bu yöntem o kata iner, saf tavan bir üst kata çıkar. Sayısal gösterim (vektör değil, yalnız Roundup adımı): x = 4.000003 → y = 400000.3 → n = 400000, 10000'e bölünür → `4.0`; saf tavan `4.1` verirdi. Bu sözleşmenin ağırlıklarıyla bütün 2592 taban vektörü tasarım sırasında kesin kesirle tarandı: hiçbirinde iki yöntem ayrışmıyor ve hiçbirinde y tam yarıda düşmüyor; bu yüzden fark bir vektör örneğiyle gösterilemez. Uygulama yine de yukarıdaki yöntemi uygulamalıdır.

Yazım:

- `score_column`: skor tek kesir basamağıyla yazılır: `9.8`, `10.0`, `0.0`; baştaki sıfır tek rakam (`0.0`, `1.6`), işaret yok. Skor zaten 0.1'in katı olduğundan ikinci bir yuvarlama yoktur. Değer ortak ondalık metin desenine uyar; en büyük değer `10.0`'dır, 32 tam basamak sınırına yaklaşılmaz.
- `severity_column`: skora göre sabit İngilizce etiket (belirtimin nitel ölçek adları): `0.0` → `None`; `0.1`–`3.9` → `Low`; `4.0`–`6.9` → `Medium`; `7.0`–`8.9` → `High`; `9.0`–`10.0` → `Critical`. Sınırlar dahildir; skor 0.1'in katı olduğundan aralıklar arasında boşluk yoktur. Karar: etiketler istekte verilmez, sabittir; gerekçe: belirtimdeki adlardır, sonraki adımlar her zaman aynı değerleri görür; çeviri ya da Türkçe etiket zincirde ayrı bir eşleme adımının işidir.

## Çıktı

- Başarı: `{"ok":true,"result":{"table":{"columns":[...],"rows":[...]}}}`, çıkış 0.
- Sütunlar: girdi tablosunun bütün sütunları aynı sırayla, hücreleri değişmeden (vektör hücresi dahil); en sona sırasıyla `score_column`, `severity_column`.
- Satırlar girdi sırasıyla; her girdi satırına bir çıktı satırı. Sıralama yapılmaz (`table-sort-rows`'un işidir).
- Yinelenen anahtar: aynı vektör birden çok satırda geçebilir; her satır ayrı hesaplanır, birleştirilmez, yinelenme denetlenmez.
- Satırsız tablo: yalnız iki sütun adı eklenir, `rows` boş kalır. Satır olmasa da alan ve ad kuralları doğrulanır.

## Geçerli girdi koşulları

- `table` ortak tablodur: `{"columns": [ad, ...], "rows": [[metin, ...], ...]}`; `columns` en az bir öğeli, öğeleri boş olmayan ve birebir eşitlikle benzersiz JSON dizgileri; her satır başlık genişliğinde; her hücre JSON dizgisidir (adı geçmeyen sütunlarda da; sayı, `null` ya da başka tür INVALID_INPUT).
- `vector_column`, `score_column`, `severity_column` JSON dizgileridir, boş değildir ve en az bir boşluk dışı karakter içerir (bütün karakterleri Python `str.isspace()` anlamında boşluk olan ad geçersizdir). Adlar kırpılmaz; eşleşme birebir ve harf duyarlıdır (`Vektor` ile `vektor` farklıdır).
- `vector_column` tabloda vardır. `score_column` ve `severity_column` tabloda yoktur ve birbirinden farklıdır.
- Adı geçmeyen sütunların hücreleri denetlenmez ve aynen kopyalanır.
- Hata: şemaya ya da bu koşullara uymayan girdi `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2; kısmi sonuç yazılmaz. Aynı JSON nesnesinde yinelenen anahtar standart §5.2 gereği `INVALID_JSON` olur.
- Belirlenimli: hesap yalnız kesin kesir ve tamsayı aritmetiğidir; aynı girdi her işletim sisteminde bayt bayt aynı çıktıyı verir; saat, yerel ayar ve ortam değişkeni kullanılmaz.

## Elle hesaplanmış örnekler

Örneklerdeki kayıt kimlikleri uydurmadır; vektörler hiçbir gerçek zafiyeti anlatmaz ve hiçbir CVE kaydına atıf yapmaz.

Örnek 1 (tipik, kapsam farkı, sınırlar):

Girdi:

```json
{"table":{"columns":["kayit","vektor"],"rows":[["SV-11","CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:H/A:H"],["SV-12","CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:C/C:H/I:H/A:H"],["SV-13","CVSS:3.1/AV:N/AC:L/PR:L/UI:N/S:U/C:H/I:H/A:H"],["SV-14","CVSS:3.1/AV:N/AC:L/PR:L/UI:N/S:C/C:H/I:H/A:H"],["SV-15","CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:N/I:N/A:N"],["SV-16","CVSS:3.1/AV:N/AC:L/PR:N/UI:R/S:U/C:L/I:L/A:N"],["SV-17","CVSS:3.1/AV:A/AC:L/PR:N/UI:N/S:U/C:H/I:N/A:N"],["SV-18","CVSS:3.1/AV:P/AC:H/PR:H/UI:R/S:U/C:L/I:N/A:N"],["SV-19","CVSS:3.1/C:H/I:H/A:H/S:U/UI:N/PR:N/AC:L/AV:N"],["SV-20","CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:C/C:N/I:N/A:N"]]},"vector_column":"vektor","score_column":"skor","severity_column":"duzey"}
```

Çıktı (çıkış 0):

```json
{"ok":true,"result":{"table":{"columns":["kayit","vektor","skor","duzey"],"rows":[["SV-11","CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:H/A:H","9.8","Critical"],["SV-12","CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:C/C:H/I:H/A:H","10.0","Critical"],["SV-13","CVSS:3.1/AV:N/AC:L/PR:L/UI:N/S:U/C:H/I:H/A:H","8.8","High"],["SV-14","CVSS:3.1/AV:N/AC:L/PR:L/UI:N/S:C/C:H/I:H/A:H","9.9","Critical"],["SV-15","CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:N/I:N/A:N","0.0","None"],["SV-16","CVSS:3.1/AV:N/AC:L/PR:N/UI:R/S:U/C:L/I:L/A:N","5.4","Medium"],["SV-17","CVSS:3.1/AV:A/AC:L/PR:N/UI:N/S:U/C:H/I:N/A:N","6.5","Medium"],["SV-18","CVSS:3.1/AV:P/AC:H/PR:H/UI:R/S:U/C:L/I:N/A:N","1.6","Low"],["SV-19","CVSS:3.1/C:H/I:H/A:H/S:U/UI:N/PR:N/AC:L/AV:N","9.8","Critical"],["SV-20","CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:C/C:N/I:N/A:N","0.0","None"]]}}}
```

Hesaplar (ara değerlerde kesin değer gösterilebildiği kadar yazılmıştır; `≈` yalnız gösterim içindir, hesap kesindir):

1. SV-11 (`S:U`, C/I/A hepsi H): ISS = 1 − (44/100)³ = 1 − 85184/1000000 = 914816/1000000 = 0.914816. Impact = 6.42 × 0.914816 = 5.87311872. Exploitability = 8.22 × 0.85 × 0.77 × 0.85 × 0.85 = 3.887042775. x = min(9.760161495, 10) = 9.760161495; y = 976016.1495 → n = 976016; 10000'e bölünmez; ⌊976016 / 10000⌋ = 97 → (97 + 1)/10 = `9.8` → `Critical`.
2. SV-12 (`S:C`, aynı C/I/A): ISS = 0.914816. Impact = 7.52 × (0.914816 − 0.029) − 3.25 × (0.894816)^15 = 6.66133632 − 3.25 × (≈ 0.18880) ≈ 6.66133632 − 0.61361 ≈ 6.04773 > 0. Exploitability = 3.887042775 (PR:N her iki kapsamda 85). 1.08 × (≈ 6.04773 + 3.887042775) ≈ 1.08 × 9.93477 ≈ 10.72956 > 10 → x = 10; y = 1000000 → n = 1000000, 10000'e tam bölünür → 1000000/100000 = `10.0` → `Critical`.
3. SV-13 (PR:L, `S:U`): PR = 62/100. Exploitability = 8.22 × 0.85 × 0.77 × 0.62 × 0.85 = 2.83525473. x = 5.87311872 + 2.83525473 = 8.70837345; y = 870837.345 → n = 870837; ⌊870837 / 10000⌋ = 87 → `8.8` → `High`.
4. SV-14 (PR:L, `S:C`): PR = 68/100. Exploitability = 8.22 × 0.85 × 0.77 × 0.68 × 0.85 = 3.10963422. Impact ≈ 6.04773 (SV-12 ile aynı). 1.08 × (≈ 6.04773 + 3.10963422) ≈ 1.08 × 9.15736 ≈ 9.88995 = x; y ≈ 988995.39 → n = 988995; ⌊988995 / 10000⌋ = 98 → `9.9` → `Critical`. SV-13 ile fark yalnız `S` değeridir: kapsam değişikliği PR ağırlığını 62'den 68'e çıkarır, Impact formülünü değiştirir ve 1.08 çarpanını ekler (8.8 → 9.9).
5. SV-15 (C/I/A hepsi N, `S:U`): ISS = 1 − 1·1·1 = 0; Impact = 6.42 × 0 = 0 ≤ 0 → `0.0` → `None` (Exploitability 3.887042775 olsa da).
6. SV-16 (Roundup'un yukarı attığı değer): ISS = 1 − (78/100)² × 1 = 1 − 6084/10000 = 3916/10000 = 0.3916. Impact = 6.42 × 0.3916 = 2.514072. Exploitability = 8.22 × 0.85 × 0.77 × 0.85 × 0.62 = 2.83525473. x = 5.34932673; y = 534932.673 → n = 534933; 10000'e bölünmez; ⌊534933 / 10000⌋ = 53 → (53 + 1)/10 = `5.4` (en yakın değer 5.3 olurdu; Roundup her zaman yukarı atar) → `Medium`.
7. SV-17 (AV:A): ISS = 1 − (44/100) × 1 × 1 = 56/100. Impact = 6.42 × 56/100 = 3.5952. Exploitability = 8.22 × 0.62 × 0.77 × 0.85 × 0.85 = 2.83525473. x = 6.43045473; y = 643045.473 → n = 643045; ⌊643045 / 10000⌋ = 64 → `6.5` → `Medium`.
8. SV-18 (düşük skor): ISS = 22/100. Impact = 6.42 × 0.22 = 1.4124. Exploitability = 8.22 × 0.2 × 0.44 × 0.27 × 0.62 = 0.121090464. x = 1.533490464; y = 153349.0464 → n = 153349; ⌊153349 / 10000⌋ = 15 → `1.6` → `Low`.
9. SV-19 (sıra serbest): SV-11 ile aynı sekiz parça, ters sırada → aynı skor `9.8`, `Critical`; vektör hücresi girdideki yazımıyla kalır.
10. SV-20 (`S:C`, C/I/A hepsi N): ISS = 0. Impact = 7.52 × (−0.029) − 3.25 × (−0.02)^15 = −0.21808 + 3.25 × 2^15 × 10^−30 < 0 → `0.0` → `None`.

Örnek 2 (satırsız tablo):

Girdi:

```json
{"table":{"columns":["kayit","vektor"],"rows":[]},"vector_column":"vektor","score_column":"skor","severity_column":"duzey"}
```

Çıktı (çıkış 0):

```json
{"ok":true,"result":{"table":{"columns":["kayit","vektor","skor","duzey"],"rows":[]}}}
```

Örnek 3 (geçersiz vektörler): Örnek 1'deki tabloda tek bir vektör hücresi aşağıdakilerden biri olursa (öteki satırlar geçerli olsa da) sonuç `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2:

- Eksik metrik: `CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:H` (`A` yok).
- Yinelenen metrik: `CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:H/A:H/AV:N`.
- Başka sürüm öneki: `CVSS:3.0/AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:H/A:H`.
- Öneksiz: `AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:H/A:H`.
- Küçük harf: `CVSS:3.1/av:n/AC:L/PR:N/UI:N/S:U/C:H/I:H/A:H`.
- Zamansal metrik: `CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:H/A:H/E:X`.
- Bilinmeyen değer: `CVSS:3.1/AV:X/AC:L/PR:N/UI:N/S:U/C:H/I:H/A:H`.
- Sonda eğik çizgi ya da boşluk: `CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:H/A:H/`, `CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:H/A:H `.
- Boş hücre: `""`.

Örnek 4 (geçersiz istek): `vector_column` `"Vektor"` (harf duyarlı, tabloda yok); `score_column` ile `severity_column` aynı ad; `score_column` `"kayit"` (tabloda var); `severity_column` `" "` (yalnız boşluk); bir hücre JSON sayısı; istekte fazladan alan (ör. `"mode"`) ya da eksik `severity_column` → `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2.
