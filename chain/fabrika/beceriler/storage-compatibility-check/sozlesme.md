# storage-compatibility-check 0.1.0 sözleşmesi

Görev: her depolama bölgesindeki madde çiftlerinin tehlike sınıflarını gömülü ayrıştırma (segregation) tablosuyla karşılaştırır ve birlikte depolanamayan (`X`) ya da ayrı tutulması gereken (`O`) çiftleri yeni bir tablo olarak listeler. Kaynak: ABD Federal Düzenlemeler Kodu, 49 CFR §177.848 (Segregation of hazardous materials), (d) paragrafı "Segregation Table for Hazardous Materials" ve (e) paragrafındaki işaret anlamları; ABD hükümeti metni, kamu malı. Kod alınmamıştır; yalnız tablo ve tanım.

Girdi: `{"table": ortak tablo, "zone_column": ad, "item_column": ad, "class_column": ad}`; dört alanın hepsi zorunlu, başka alan yok. Üç sütun adı birbirinden farklıdır.

Zincirdeki yeri: stok tablosu (bölge, madde) ile madde ana verisi (madde, sınıf) önce `table-join` ile birleştirilir; bu beceri birleşik tabloyu okur.

## Kapsam

- Kaynak tablo taşıma ve taşımaya bağlı depolama içindir; tesis içi depolamada yardımcı ön tarama olarak kullanılır, yerel depolama mevzuatının yerine geçmez.
- Yalnız birincil tehlike sınıfı/bölümü ve (d) tablosu. Kapsam dışı: Sınıf 1 patlayıcılar (tablodaki `*` hücreleri, (f) uyumluluk grupları ve "A" notu), (e) paragrafındaki yan (subsidiary) tehlike kuralı, (c) paragrafındaki siyanür–asit kuralı, Sınıf 8 sıvıların Sınıf 4/5 üstüne ya da yanına konmama kuralı, miktar eşikleri, mesafe ve ayırma yöntemi. Beceri bunları uygulamaz.

## Sınıf kodları

Sınıf hücresi tam olarak aşağıdaki 19 metinden biridir, birebir dizgi eşitliğiyle (harf duyarlı, kırpma yok):

- Tabloda satırı olan 13 kod: `2.1` (yanıcı gaz), `2.2` (zehirsiz, yanmaz gaz), `2.3A` (zehirli gaz, solunum tehlike bölgesi A), `2.3B` (zehirli gaz, bölge B), `3` (yanıcı sıvı), `4.1` (yanıcı katı), `4.2` (kendiliğinden yanmaya yatkın), `4.3` (suyla tehlikeli), `5.1` (oksitleyici), `5.2` (organik peroksit), `6.1A` (6.1 zehirli sıvı, ambalaj grubu I, tehlike bölgesi A), `7` (radyoaktif), `8L` (8 aşındırıcı, yalnız sıvılar).
- Tabloda satırı olmayan, (e)(1) gereği hiçbir kısıtı olmayan 6 kod: `2.3C`, `2.3D` (zehirli gaz, bölge C/D), `6.1` (6.1'in PG I bölge A sıvısı dışındaki bütün maddeleri), `8S` (8 aşındırıcı katı), `9` (çeşitli), `none` (tehlikeli madde değil).
- Başka her değer geçersizdir: `1.1`…`1.6` (kapsam dışı Sınıf 1), `8` (sıvı/katı belirsiz), `6.1a`, `2.3`, `3 ` (sondaki boşluk), `""`, `" "`.

## Gömülü tablo (49 CFR §177.848(d), Sınıf 1 sütun ve satırları çıkarılmış)

Boş hücre: kısıt yok. `X`: aynı araçta ya da depolama alanında birlikte yüklenemez, taşınamaz, depolanamaz. `O`: ancak normal koşullarda sızıntı olursa karışmayacak biçimde ayrılmışsa birlikte bulunabilir. Tablo simetriktir; ızgara bağlayıcıdır.

| | 2.1 | 2.2 | 2.3A | 2.3B | 3 | 4.1 | 4.2 | 4.3 | 5.1 | 5.2 | 6.1A | 7 | 8L |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2.1 |  |  | X | O |  |  |  |  |  |  | O | O |  |
| 2.2 |  |  |  |  |  |  |  |  |  |  |  |  |  |
| 2.3A | X |  |  |  | X | X | X | X | X | X |  |  | X |
| 2.3B | O |  |  |  | O | O | O | O | O | O |  |  | O |
| 3 |  |  | X | O |  |  |  |  | O |  | X |  |  |
| 4.1 |  |  | X | O |  |  |  |  |  |  | X |  | O |
| 4.2 |  |  | X | O |  |  |  |  |  |  | X |  | X |
| 4.3 |  |  | X | O |  |  |  |  |  |  | X |  | O |
| 5.1 |  |  | X | O | O |  |  |  |  |  | X |  | O |
| 5.2 |  |  | X | O |  |  |  |  |  |  | X |  | O |
| 6.1A | O |  |  |  | X | X | X | X | X | X |  |  | X |
| 7 | O |  |  |  |  |  |  |  |  |  |  |  |  |
| 8L |  |  | X | O |  | O | X | O | O | O | X |  |  |

Denetim listesi (ızgarayla aynı; sırasız çiftler): `X` (16): 2.1–2.3A, 2.3A–3, 2.3A–4.1, 2.3A–4.2, 2.3A–4.3, 2.3A–5.1, 2.3A–5.2, 2.3A–8L, 3–6.1A, 4.1–6.1A, 4.2–6.1A, 4.2–8L, 4.3–6.1A, 5.1–6.1A, 5.2–6.1A, 6.1A–8L. `O` (15): 2.1–2.3B, 2.1–6.1A, 2.1–7, 2.3B–3, 2.3B–4.1, 2.3B–4.2, 2.3B–4.3, 2.3B–5.1, 2.3B–5.2, 2.3B–8L, 3–5.1, 4.1–8L, 4.3–8L, 5.1–8L, 5.2–8L. Köşegen (aynı kod) ve satırı olmayan 6 kodun bütün çiftleri boştur.

## Hesap

- Bir satır = bir bölgede bir madde kaydı. Bölge hücresi ve madde hücresi boş olmayan JSON metnidir (`""` geçersiz); yalnız boşluktan oluşan değer geçerlidir ve olduğu gibi kullanılır. Bölge eşitliği birebir dizgi eşitliğidir (`D1` ile `d1` ayrı bölgedir).
- Bölgeler tabloda ilk görüldükleri sırayla işlenir. Her bölgede, o bölgenin satırları tablo sırasıyla p1, p2, … ise her i < j çifti için (pi, pj) tabloda aranır; hücre `X` ya da `O` ise bir çıkış satırı yazılır, boşsa yazılmaz. Farklı bölgelerdeki satırlar hiç karşılaştırılmaz.
- Satırlar birleştirilmez: aynı madde adı aynı bölgede birden çok kez geçebilir ve her satır ayrı kayıt sayılır (aynı adlı iki satırın çifti de hücresine göre listelenir); madde adı yinelenmesi geçersizlik değildir.

## Çıkış

- Başarı: `{"ok":true,"result":{"table": çıkış tablosu}}`, çıkış 0.
- Çıkış yeni tablodur. Sütunlar sırasıyla: `zone_column` (girdideki adıyla), `item_a`, `class_a`, `item_b`, `class_b`, `segregation`. `item_a`/`class_a` çiftin tabloda önce gelen satırıdır. `segregation` `X` ya da `O`'dur. Hücreler girdideki metinleriyle aynen yazılır.
- Satır sırası: bölge ilk görülme sırası, sonra i, sonra j (artan).
- `zone_column` bu beş sabit addan biriyse girdi geçersizdir. Sabit adların girdi tablosunda başka bir sütun olarak bulunması sorun değildir.
- Hiç `X`/`O` çifti yoksa ya da tablo satırsızsa: altı sütunlu satırsız sonuç (`"rows": []`).
- Yalnız `X` çiftleri isteniyorsa sonraki adımda `segregation` sütunu `table-filter-rows` ile süzülür; bu beceri süzme yapmaz.

## Ortak kurallar

- Ortak tablo: `{"columns": [ad, ...], "rows": [[metin, ...], ...]}`; en az bir sütun; sütun adları boş olmayan ve birbirinden farklı metinlerdir; her hücre JSON metnidir; her satır başlık genişliğindedir. Ad eşleşmesi birebir dizgi eşitliğidir: kırpma yok, harf duyarlı; yalnız boşluktan oluşan ad geçerlidir ve olduğu gibi eşlenir. Adı geçen üç sütun tabloda vardır.
- Bu beceride sayısal hücre yoktur; ondalık metin deseni uygulanmaz (sınıf kodu `3` bir metin kodudur, `3.0` geçersiz koddur).
- Adı geçmeyen sütunların hücreleri (ör. miktar, CAS no) denetlenmez (boş olabilir) ve çıkışa taşınmaz.
- Yinelenen JSON anahtarı §5.2 gereği `INVALID_JSON`'dur; yinelenen sütun adı geçersizdir.
- Adı geçen sütunlarda kurala uymayan tek bir hücre bütün girdiyi INVALID_INPUT yapar (uyumlu çiftlerin satırları da dahil).
- Hata: şemaya ya da bu koşullara uymayan girdi `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2.

## Elle hesaplanmış örnekler

Örnek 1 (iki bölge, `X` ve `O`, kısıtsız kodlar):

Girdi: `{"table":{"columns":["bolge","madde","sinif","miktar_kg"],"rows":[["D1","M1","3","200"],["D1","M2","5.1","50"],["D1","M3","8L","40"],["D1","M4","4.3","25"],["D2","G1","2.1",""],["D2","G2","2.3A",""],["D2","K1","6.1",""],["D2","S1","8S",""],["D2","R1","7",""]]},"zone_column":"bolge","item_column":"madde","class_column":"sinif"}`

Hesap: D1 çiftleri: M1–M2 (3–5.1) `O`; M1–M3 (3–8L) boş; M1–M4 (3–4.3) boş; M2–M3 (5.1–8L) `O`; M2–M4 (5.1–4.3) boş; M3–M4 (8L–4.3) `O`. D2: G1–G2 (2.1–2.3A) `X`; G1–K1, G1–S1 boş (satırsız kod); G1–R1 (2.1–7) `O`; G2–R1 (2.3A–7) boş; K1, S1 içeren bütün çiftler boş.

Çıktı: `{"ok":true,"result":{"table":{"columns":["bolge","item_a","class_a","item_b","class_b","segregation"],"rows":[["D1","M1","3","M2","5.1","O"],["D1","M2","5.1","M3","8L","O"],["D1","M3","8L","M4","4.3","O"],["D2","G1","2.1","G2","2.3A","X"],["D2","G1","2.1","R1","7","O"]]}}}`

Örnek 2 (bölge satırları karışık sırada; aynı kod çifti boş):

Girdi: `{"table":{"columns":["alan","urun","dot"],"rows":[["A","P1","4.2"],["B","P2","8L"],["A","P3","8L"],["A","P4","4.2"],["B","P5","none"],["A","P6","6.1A"]]},"zone_column":"alan","item_column":"urun","class_column":"dot"}`

Hesap: A satırları sırasıyla P1 (4.2), P3 (8L), P4 (4.2), P6 (6.1A). P1–P3 `X`; P1–P4 (4.2–4.2) boş; P1–P6 `X`; P3–P4 (8L–4.2) `X`; P3–P6 `X`; P4–P6 `X`. B: P2–P5 (8L–none) boş.

Çıktı: `{"ok":true,"result":{"table":{"columns":["alan","item_a","class_a","item_b","class_b","segregation"],"rows":[["A","P1","4.2","P3","8L","X"],["A","P1","4.2","P6","6.1A","X"],["A","P3","8L","P4","4.2","X"],["A","P3","8L","P6","6.1A","X"],["A","P4","4.2","P6","6.1A","X"]]}}}`

Örnek 3 (uyumlu bölge): `{"table":{"columns":["b","m","s"],"rows":[["Z","a","3"],["Z","b","4.1"],["Z","c","9"]]},"zone_column":"b","item_column":"m","class_column":"s"}` → `{"ok":true,"result":{"table":{"columns":["b","item_a","class_a","item_b","class_b","segregation"],"rows":[]}}}`.

Örnek 4 (geçersiz): Örnek 1'de bir sınıf hücresi `"1.4"`, `"8"`, `"3 "` ya da `""`, veya bir madde hücresi `""` ise çıktı `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2.
