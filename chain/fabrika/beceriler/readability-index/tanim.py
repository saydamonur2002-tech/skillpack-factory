from fabrika.sema import SUTUN_ADI, TABLO, TABLO_SONUC

AD = "readability-index"
SURUM = "0.1.0"
GOMULU = ["tablo.py"]
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Count syllables, words and sentences of a Turkish text column per row and append them with the exact "
            "Atesman readability score as four new columns of the shared table. Use it for readability reports.")
GOVDE = (
    "Her satırda `text_column` hücresindeki Türkçe metnin hece, kelime ve cümle sayısını sayar, Ateşman "
    "okunabilirlik puanını hesaplar ve `syllables`, `words`, `sentences`, `atesman_score` sütunlarını bu sırayla "
    "tablonun sonuna ekler. Diğer sütunlar ve satır sırası değişmez. Formül: puan = 198.825 − 40.175 × (hece / "
    "kelime) − 2.610 × (kelime / cümle) (Ateşman 1997). Kip alanı yoktur; İngilizce Flesch puanı, yorum bandı ve "
    "sınıf düzeyi kapsam dışıdır; puan aralığı sınırlanmaz.\n\n"
    "Girdi: `table`, `text_column`, `decimals` (0–8 JSON tam sayısı); üçü zorunlu, başka alan yoktur.\n\n"
    "- Kapalı karakter kümeleri (Unicode sınıfına bakılmaz, küçültme yapılmaz): sesli harf `a e ı i o ö u ü â î û` "
    "ve büyükleri `A E I İ O Ö U Ü Â Î Û` (22 kod noktası); harf ASCII `A`–`Z`, `a`–`z`, `ç ğ ı ö ş ü Ç Ğ İ Ö Ş Ü`, "
    "`â î û Â Î Û`; rakam ASCII `0`–`9`; ayırıcı U+0020, U+0009, U+000A, U+000D, U+00A0; cümle sonu `.` `!` `?` "
    "`…` (U+2026). Bunların dışındaki her karakter (kesme, tire, tırnak, virgül, emoji, `é`, Kiril, Yunan) diğer "
    "karakterdir: kelimeyi bölmez, kelime yapmaz, hece ya da cümle saymaz.\n"
    "- Hece = sesli harf sayısı. Kelime = ayırıcılarla bölünen, en az bir harf ya da rakam içeren parça "
    "(`Ankara'da`, `iyi-kötü`, `uyudu.`, `3` birer kelime; rakamın hecesi 0). Cümle: son sınırdan beri harf ya da "
    "rakam görülmüşse cümle sonu işareti bir cümleyi kapatır, görülmemişse yok sayılır; metin sonunda son parça "
    "harf ya da rakam taşıyorsa 1 cümledir. `Dr.` ve `3.14` içindeki nokta da sınırdır.\n"
    "- K > 0 ise puan kesin kesirle hesaplanır, `decimals` basamağına `half_up` (tam yarıda sıfırdan uzağa) "
    "yuvarlanır, tam `decimals` kesir basamağıyla yazılır (`decimals` 0 ise nokta yok); `-0` yazılmaz. K = 0 ise "
    "`0`, `0`, `0` ve boş puan `\"\"`. Sayılar ondalık noktasız tam sayı metnidir.\n\n"
    "Önkoşullar: `text_column` tabloda vardır (birebir, harf duyarlı eşleşme); dört yeni sütun adından hiçbiri "
    "tabloda yoktur; her satır başlık genişliğindedir; `decimals` satır olmasa da doğrulanır. Bir `text_column` "
    "hücresinde U+0300–U+036F birleşik işareti varsa bütün girdi geçersizdir; diğer sütunlar birebir kopyalanır. "
    "Yazılacak değer 32 tam basamağı aşarsa girdi geçersizdir. Satırsız tablo: dört sütun adı eklenir, `rows` "
    "boş. Çıktı resmî eğitim düzeyi belgesi değildir.")
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False, "required": ["table", "text_column", "decimals"],
    "description": "Tablo, Türkçe metin sütununun adı ve Ateşman puanının kesir basamağı (half_up).",
    "properties": {
        "table": TABLO, "text_column": SUTUN_ADI,
        "decimals": {"type": "integer", "minimum": 0, "maximum": 8},
    },
}
SONUC_SEMASI = TABLO_SONUC
BOLUMLER = ["extra-columns", "multi-sentence", "single-sentence"]
SINIRLAR = ["combining-mark", "decimals-range", "no-rows", "reserved-columns", "sentence-mark-set",
            "separator-set", "vowel-set", "zero-words"]
UCLAR = ["abbreviation-decimal", "apostrophe-hyphen", "consecutive-marks", "digit-words", "dotless-i-case",
         "duplicate-texts", "exact-column-name", "half-up-tie", "negative-zero", "non-turkish-letters",
         "other-chars", "unbounded-score"]
KAPSAM = {
    "single-sentence": "Her satırda tek cümle; sonda noktalama olan ve olmayan metin.",
    "multi-sentence": "Satır başına 2–4 cümle; `.`, `!`, `?` sınırları.",
    "extra-columns": "Metin sütunu ortada; adı geçmeyen sütunlar (boş, yalnız boşluk, birleşik işaretli) birebir "
                     "kopyalanır, dört sütun en sona eklenir.",
    "decimals-range": "`decimals` 0 (nokta yok) ve 8 geçerli; 9, -1, `\"2\"`, `true` (satırsız tabloda da 9) "
                      "INVALID_INPUT.",
    "no-rows": "Satırsız tablo: dört sütun adı eklenir, `rows` boş; tabloda olmayan `text_column` yine "
               "INVALID_INPUT.",
    "zero-words": "Boş metin, yalnız ayırıcı, yalnız noktalama, yalnız diğer karakter (`é ß`, Kiril, emoji): `0`, "
                  "`0`, `0`, boş puan.",
    "combining-mark": "Metin hücresinde U+0300 ve U+036F INVALID_INPUT; hemen dışı U+02FF ve U+0370 diğer "
                      "karakter; adı geçmeyen sütunda birleşik işaret serbest.",
    "separator-set": "Beş ayırıcı (boşluk, sekme, LF, CR, U+00A0) böler; U+000B, U+2003, U+200B, U+3000, U+2028 "
                     "bölmez.",
    "sentence-mark-set": "Yalnız `.` `!` `?` `…` sınırdır; `‼`, `;`, `:`, `。`, `؟` sınır değildir.",
    "vowel-set": "22 sesli kod noktasının hepsi hece; `y`, `w`, `x`, `q` harf ama sessiz; `ä`, `ë` harf değil.",
    "reserved-columns": "Tabloda `words` ya da `atesman_score` (satırsız da) INVALID_INPUT; `Words`, `word`, "
                        "`syllables ` (sonda boşluk), `sentence`, `atesman` geçerli.",
    "consecutive-marks": "`!!!`, `. . .`, `...`, `… …`, metin başındaki işaretler ve diğer karakterden sonraki "
                         "işaret tek sınırdır ya da yok sayılır; boşluksuz `Evet...hayır` 1 kelime 2 cümle.",
    "abbreviation-decimal": "`Dr.`, `3.14`, `12.5.2024` içindeki noktalar cümle sınırıdır.",
    "digit-words": "Rakamlı parça kelimedir, hecesi 0; sayılar okunuşa çevrilmez.",
    "apostrophe-hyphen": "`İzmir’de`, `Ankara'ya`, `iyi-kötü` tek kelime; tek başına `-` ve `—` kelime değil.",
    "dotless-i-case": "`I`, `ı`, `İ`, `i` ve `Â`, `â`, `Î`, `Û` sesli; büyük harfli metin küçültülmeden sayılır.",
    "non-turkish-letters": "`café`, `Straße` kelime ama `é`, `ß` sayılmaz; Kiril ve Yunan sözcükler kelime değil.",
    "other-chars": "Virgül, noktalı virgül, parantez, açılı tırnak, emoji kelimeyi bölmez.",
    "duplicate-texts": "Aynı metin birden çok satırda: her satır bağımsız, aynı sonuç.",
    "exact-column-name": "`metin ` (sonda boşluk) ve yalnız boşluk ` ` sütun adı birebir eşleşir; `Metin` ile "
                         "`metin` farklı.",
    "half-up-tie": "Tam yarıda sıfırdan uzağa: 196.215 → 196.22, 115.865 → 115.87, -44.835 → -44.84, 111.95 → "
                   "112.0, 65.25 → 65.3, 110.645 → 111.",
    "negative-zero": "Sıfıra yuvarlanan eksi puan (-0.0275, -0.4033…) `0` ya da `0.0` yazılır.",
    "unbounded-score": "Puan 100 üstü (196.22) ve eksi (-248.32, -2.57) olabilir; kırpılmaz.",
}
ORNEK_GECERLI = "single-sentence"
ORNEK_GECERSIZ = "decimals-nine"
OGRETI = ("Hece sesli harf sayısıdır; kelime harf ya da rakam taşıyan boşluk parçasıdır; cümle, harf ya da rakam "
          "görüldükten sonraki ilk cümle sonu işaretiyle kapanır. Karakter kümeleri kapalıdır; küme dışındaki "
          "her karakter sayımı etkilemez. Ateşman puanı kesin kesirle hesaplanır ve yalnız sonda bir kez yarımda "
          "sıfırdan uzağa yuvarlanır.")
KAYNAK = ("Formül: Ateşman, E. (1997), \"Türkçede okunabilirliğin ölçülmesi\", Dil Dergisi (Ankara Üniversitesi "
          "TÖMER); yaygın yayımlanmış biçim puan = 198.825 − 40.175 × (hece / kelime) − 2.610 × (kelime / cümle) "
          "(atıf sözleşmede bellekten verilmiş, doğrulanmadı). Sayım tanımları sözleşmenin kapalı karakter "
          "kümeleridir. Hece, kelime ve cümle sayıları beceri koşusundan önce harf harf elle sayıldı; puanlar elle "
          "hesaplandı ve yalnız aritmetik denetimi için `fractions.Fraction` ile kesin değer ve yarım farkı "
          "karşılaştırıldı (beceri kodu değil). Ortak `fabrika/tablo.py` gömülü.")

BEKLENEN_MD = """# Önceden belirlenmiş beklenen sonuçlar

Elle hesaplandı. Her satır için H (hece = sesli harf), K (kelime), C (cümle) harf harf sayıldı; puan
P = 198.825 − 40.175 × H/K − 2.61 × K/C kesin kesir olarak bulundu, sonra `decimals` basamağında `half_up`
(tam yarıda sıfırdan uzağa) yuvarlandı. Satır biçimi: metin → H, K, C → kesin P → yazılan puan.
Sık geçen değerler: (H,K,C) = (1,1,1) → 198.825 − 40.175 − 2.61 = 156.04; (0,1,1) → 196.215;
(2,1,1) → 198.825 − 80.35 − 2.61 = 115.865; (4,1,1) → 198.825 − 160.7 − 2.61 = 35.515;
(2,2,1) → 198.825 − 40.175 − 5.22 = 153.43; (6,3,1) → 198.825 − 80.35 − 7.83 = 110.645.

Varsayımlar (sözleşme açıkça söylemiyor ya da örnekle belirtiyor):
- Sonuç `{"table": {...}}` biçimindedir (sözleşme başarı satırı).
- Kiril `о`, `а` ve Yunan `α` Latin sesli harflere benzese de kapalı kümede olmadığından harf değildir.
- `-0.0` de `-0.00` gibi negatif sıfırdır ve `0.0` yazılır.

Sessiz noktalar (vektör yazılmadı):
- 32 tam basamak sınırı: 65536 baytlık girdide puan en çok 196.215 ve en az yaklaşık −40.175 × 65536
  olabilir; sayılar da 65536'yı aşamaz. Sınırın kendisi ve hemen dışı kurulamaz.
- Birleşik işaretin sütun adlarında (metin sütununun başlığı dahil) geçmesi: kural "metin hücreleri" der,
  başlık için bir şey söylemez.
- Yinelenen JSON anahtarı (`INVALID_JSON`) vectors.json nesnesiyle ifade edilemez.
- `decimals` `2.0`: vectors.json JCS ile yazıldığından `2.0` → `2` olur ve girdi geçerli hâle gelir;
  sözleşme `2.0`'ı geçersiz sayar ama bu vektörle sınanamaz.
- Eşleşmemiş vekil (U+D800 gibi) içeren metin hücresi: sözleşme söylemiyor.

## contract-example
Sözleşmedeki girdi, sayımlar yeniden yapıldı. decimals 2.
Kedi bahçede uyudu. → Kedi e,i 2 + bahçede a,e,e 3 + uyudu u,u,u 3 = 8; K 3; C 1 → 50317/600 = 83.8616… → 83.86.
Kuşlar uçtu. Yağmur yağdı! Sen ne yaptın? → 2+2+2+2+1+1+2 = 12; K 7; C 3 → 198.825 − 482.1/7 − 6.09 =
173409/1400 = 123.8635… → 123.86.
Ankara'da kar yağdı. → A,a,a,a 4 + 1 + 2 = 7; K 3; C 1 → 7294/75 = 97.2533… → 97.25.
Bugün hava güzel → 6; K 3; C 1 (sonda işaret yok) → 110.645 tam yarı → 110.65.
Gel… Gerçekten mi?! Evet... → 1+3+1+2 = 7; K 4; C 3 (`?!` ve `...` tek sınır) → 198.825 − 70.30625 − 3.48 =
125.03875 → 125.04.
Saat 3 oldu. → 2+0+2 = 4; K 3; C 1 → 82457/600 = 137.4283… → 137.43.
`  ... ?` → 0, 0, 0, boş.

## single-sentence
decimals 1.
Çocuklar parkta oynadı. → o,u,a 3 + a,a 2 + o,a,ı 3 = 8; K 3; C 1 → 83.8616… → 83.9.
Bu kitap çok güzel. → 1+2+1+2 = 6; K 4; C 1 → 198.825 − 60.2625 − 10.44 = 128.1225 → 128.1.
Öğretmen dersi anlattı → Ö,e,e 3 + e,i 2 + a,a,ı 3 = 8; K 3; C 1 (işaretsiz son) → 83.9.

## multi-sentence
decimals 3.
Ali geldi. Ayşe gitti. → 2+2+2+2 = 8; K 4; C 2 → 198.825 − 80.35 − 5.22 = 113.255 → 113.255.
Ne? Nasıl! Peki. → 1+2+2 = 5; K 3; C 3 → 198.825 − 66.9583… − 2.61 = 38777/300 = 129.2566… → 129.257.
Yarın okul var. Erken kalk! Çantanı hazırla. Unutma? → 2+2+1+2+1+3+3+3 = 17; K 8; C 4 →
198.825 − 85.371875 − 5.22 = 108.233125 → 108.233.

## extra-columns
Sütunlar no, not, metin, ek; decimals 2. not hücresi `go` + U+0308 + `z` (adı geçmeyen sütun, denetlenmez).
Su aktı. → 1+2 = 3; K 2; C 1 → 198.825 − 60.2625 − 5.22 = 133.3425 → 133.34.
Ev. → (1,1,1) → 156.04. Üçüncü satır aynı metin `Ev.` → 156.04 (duplicate-texts).

## decimals-range
decimals 0: Bugün hava güzel → 110.645 → 111; Kütüphanecilik. → ü,ü,a,e,i,i 6; K 1; C 1 → 198.825 − 241.05 −
2.61 = −44.835 → −45; Ev. → 156.04 → 156.
decimals 8: Kedi bahçede uyudu. → 83.861666… → 83.86166667; Bugün hava güzel → 110.64500000;
Ali geldi. Ayşe gitti. → 113.25500000.
decimals 9, −1, `"2"`, `true` → INVALID_INPUT; satırsız tabloda 9 → INVALID_INPUT.

## no-rows
columns [no, metin], rows [] → columns + syllables, words, sentences, atesman_score; rows []. Satırsız tabloda
olmayan `text_column` → INVALID_INPUT.

## zero-words
decimals 2. `""`, boşluk+sekme+LF+CR+U+00A0, `...`, `?!`, `—`, `é ß`, `Москва` (Kiril), emoji, `''`, `é.` →
harf ya da rakam yok → hepsi 0, 0, 0, boş.

## combining-mark
`a` + U+0300 (2. satırda) → INVALID_INPUT; `e` + U+036F → INVALID_INPUT.
Hemen dışı: `a` U+02FF `b c` U+0370 `d` → parçalar `a˿b` (harf a,b) ve `cͰd` (harf c,d) → H 1 (a); K 2; C 1 →
198.825 − 20.0875 − 5.22 = 173.5175 → 173.52.

## separator-set
decimals 2. `ev`+ayırıcı+`su` (sekme, LF, CR, U+00A0, boşluk) ve ` ev  su \\n` → (2,2,1) → 153.43.
`ev`+U+000B/U+2003/U+200B/U+3000/U+2028+`su` → tek parça → (2,1,1) → 115.865 → 115.87.

## sentence-mark-set
decimals 2. Evet‼ Hayır → E,e 2 + a,ı 2 = 4; K 2; C 1 (`‼` sınır değil) → 198.825 − 80.35 − 5.22 = 113.255 →
113.26. Evet; hayır: belki → 2+2+2 = 6; K 3; C 1 → 110.645 → 110.65. Evet。Hayır → tek parça, K 1, H 4, C 1 →
35.515 → 35.52. Ne?Ne!Ne.Ne…Ne → K 1; H 5; C 5 → 198.825 − 200.875 − 0.522 = −2.572 → −2.57.
Evet؟ Hayır → (4,2,1) → 113.26.

## vowel-set
decimals 2. `aeıioöuüâîû AEIİOÖUÜÂÎÛ` → 11 + 11 = 22; K 2; C 1 → 198.825 − 441.925 − 5.22 = −248.32.
äëy → yalnız y harf, sessiz → (0,1,1) → 196.215 → 196.22. äë → harf yok → 0, 0, 0, boş.
w x q → (0,3,1) → 198.825 − 7.83 = 190.995 tam yarı → 191.00.

## reserved-columns
Tabloda `words` (satırlı) ve `atesman_score` (satırsız) → INVALID_INPUT.
Sütunlar metin, Words, word, `syllables ` (sonda boşluk), sentence, atesman: hiçbiri ayrılmış ad değil;
Ev. → 1, 1, 1, 156.04.

## consecutive-marks
decimals 2. Dur!!! Bak. → u, a → (2,2,2) → 198.825 − 40.175 − 2.61 = 156.04.
Gel . . . Git → kelimeler Gel, Git; ilk `.` 1. cümleyi kapatır, sonraki iki `.` yok sayılır; Git sonda 2. →
(2,2,2) → 156.04. Evet...hayır → K 1; H 4; C 2 → 198.825 − 160.7 − 1.305 = 36.82.
Hmm… … → K 1 (ikinci parça kelime değil); H 0; C 1 → 196.22. ...Merhaba → baştaki noktalar yok sayılır;
e,a,a → (3,1,1) → 198.825 − 120.525 − 2.61 = 75.69. ? Evet. → (2,1,1) → 115.87.
Ah! ' . Tamam. → kelimeler Ah!, Tamam.; `'` ve `.` parçası kelime değil, `.` öncesi harf yok → yok sayılır;
H 1 + 2 = 3; K 2; C 2 → 198.825 − 60.2625 − 2.61 = 135.9525 → 135.95.

## abbreviation-decimal
decimals 2. Dr. Ali 3.14 aldı. → kelimeler Dr., Ali, 3.14, aldı. → K 4; H 0+2+0+2 = 4; C: `Dr.` 1, `3.` 2,
`aldı.` 3 → 198.825 − 40.175 − 3.48 = 155.17. 12.5.2024 → K 1; H 0; C 3 → 198.825 − 0.87 = 197.955 → 197.96.
5 elma 10 armut. → K 4; H 0+2+0+2 = 4; C 1 → 198.825 − 40.175 − 10.44 = 148.21 (digit-words).

## apostrophe-hyphen
decimals 2. İzmir’de iyi-kötü - herkes — geldi. → kelimeler İzmir’de (İ,i,e 3), iyi-kötü (i,i,ö,ü 4), herkes
(2), geldi. (2); `-` ve `—` kelime değil → H 11; K 4; C 1 → 198.825 − 110.48125 − 10.44 = 77.90375 → 77.90.
Ankara'ya → A,a,a,a → (4,1,1) → 35.515 → 35.52. `-` → 0, 0, 0, boş.

## dotless-i-case
decimals 2. IŞIK ışık İNCİ inci → 2+2+2+2 = 8; K 4; C 1 → 198.825 − 80.35 − 10.44 = 108.035 → 108.04.
KÂR kâr → (2,2,1) → 153.43. Îmân Û → Î,â 2 + Û 1 = 3; K 2; C 1 → 133.3425 → 133.34.

## non-turkish-letters
decimals 2. café → harf c,a,f; é sayılmaz → (1,1,1) → 156.04. Straße → a,e; ß sayılmaz → (2,1,1) → 115.87.
Москва ve Αθήνα → yalnız ve kelime → (1,1,1) → 156.04. über → ü,e → (2,1,1) → 115.87.

## other-chars
decimals 2. ev,su;el → tek kelime, e,u,e → (3,1,1) → 75.69. Ev 😀 su. → (2,2,1) → 153.43.
(Gel) «Git»! → (2,2,1) → 153.43. a😀b → (1,1,1) → 156.04.

## exact-column-name
Sütunlar metin, `metin `, ` `; satır Ev., Su aktı., Ali geldi.
text_column `metin ` → Su aktı. → (3,2,1) → 133.34. text_column ` ` → Ali geldi. → (4,2,1) → 113.255 → 113.26.
text_column `Metin` (tabloda `metin`) → INVALID_INPUT.

## half-up-tie
decimals 2. Kütüphanecilik. → −44.835 → −44.84 (sıfırdan uzağa). 3. → (0,1,1) → 196.215 → 196.22.
Anne → (2,1,1) → 115.865 → 115.87. Anneanne → A,e,a,e (4,1,1) → 35.515 → 35.52. Bugün hava güzel → 110.65.
decimals 1. Ali eve geldi. Ayşe gitti. → 2+2+2+2+2 = 10; K 5; C 2 → 198.825 − 80.35 − 6.525 = 111.95 →
112.0. Anneanne otomobile anne ile gitti. → 4 + o,o,o,i,e 5 + 2 + 2 + 2 = 15; K 5; C 1 → 198.825 − 120.525 −
13.05 = 65.25 → 65.3.

## negative-zero
A = 7 × Anneanne + 3 × otomobile (işaretsiz) → H 28 + 15 = 43; K 10; C 1 → 198.825 − 172.7525 − 26.1 =
−0.0275 = −11/400. B = 6 × Otomobile, nokta, 3 × Anneanne, nokta → H 30 + 12 = 42; K 9; C 2 →
198.825 − 187.7166… − 11.745 = −121/300 = −0.4033….
decimals 0: A → −0 → `0`; B → −0 → `0`. decimals 1: A → −0.0 → `0.0`; B → −0.4 → `-0.4`.
"""

T = lambda sutunlar, satirlar: {"columns": sutunlar, "rows": satirlar}  # noqa: E731
B = lambda tablo, ondalik, sutun="metin": {"table": tablo, "text_column": sutun, "decimals": ondalik}  # noqa: E731
EK4 = ["syllables", "words", "sentences", "atesman_score"]
SONUC = lambda sutunlar, satirlar: {"table": T(sutunlar + EK4, satirlar)}  # noqa: E731
M = ["metin"]


def S(ciftler):
    """[(metin, (hece, kelime, cümle, puan)), ...] → (girdi satırları, çıktı satırları) yalnız `metin` sütunuyla."""
    return [[m] for m, _ in ciftler], [[m, *s] for m, s in ciftler]


def NM(ciftler):
    """`no`, `metin` sütunlu satırlar; `no` 1'den başlar."""
    girdi = [[str(i), m] for i, (m, _) in enumerate(ciftler, 1)]
    cikti = [[str(i), m, *s] for i, (m, s) in enumerate(ciftler, 1)]
    return girdi, cikti


SIFIR = ("0", "0", "0", "")
A_METIN = " ".join(["Anneanne"] + ["anneanne"] * 6 + ["otomobile"] * 3)
B_METIN = " ".join(["Otomobile"] + ["otomobile"] * 5) + ". " + " ".join(["Anneanne"] + ["anneanne"] * 2) + "."
KUTUP = "K\u00fct\u00fcphanecilik."

ORNEK = NM([
    ("Kedi bahçede uyudu.", ("8", "3", "1", "83.86")),
    ("Kuşlar uçtu. Yağmur yağdı! Sen ne yaptın?", ("12", "7", "3", "123.86")),
    ("Ankara'da kar yağdı.", ("7", "3", "1", "97.25")),
    ("Bugün hava güzel", ("6", "3", "1", "110.65")),
    ("Gel\u2026 Gerçekten mi?! Evet...", ("7", "4", "3", "125.04")),
    ("Saat 3 oldu.", ("4", "3", "1", "137.43")),
    ("  ... ?", SIFIR),
])
TEK = NM([
    ("Çocuklar parkta oynadı.", ("8", "3", "1", "83.9")),
    ("Bu kitap çok güzel.", ("6", "4", "1", "128.1")),
    ("Öğretmen dersi anlattı", ("8", "3", "1", "83.9")),
])
COK = NM([
    ("Ali geldi. Ayşe gitti.", ("8", "4", "2", "113.255")),
    ("Ne? Nasıl! Peki.", ("5", "3", "3", "129.257")),
    ("Yarın okul var. Erken kalk! Çantanı hazırla. Unutma?", ("17", "8", "4", "108.233")),
])
EKSUT_GIRDI = [["1", "go\u0308z", "Su aktı.", ""], ["2", "", "Ev.", "  "], ["3", "", "Ev.", ""]]
EKSUT_CIKTI = [["1", "go\u0308z", "Su aktı.", "", "3", "2", "1", "133.34"],
               ["2", "", "Ev.", "  ", "1", "1", "1", "156.04"], ["3", "", "Ev.", "", "1", "1", "1", "156.04"]]
OND0 = S([("Bugün hava güzel", ("6", "3", "1", "111")), (KUTUP, ("6", "1", "1", "-45")),
          ("Ev.", ("1", "1", "1", "156"))])
OND8 = S([("Kedi bahçede uyudu.", ("8", "3", "1", "83.86166667")),
          ("Bugün hava güzel", ("6", "3", "1", "110.64500000")),
          ("Ali geldi. Ayşe gitti.", ("8", "4", "2", "113.25500000"))])
BOS = S([(m, SIFIR) for m in ["", " \t\n\r\u00a0", "...", "?!", "\u2014", "\u00e9 \u00df",
                               "\u041c\u043e\u0441\u043a\u0432\u0430", "\U0001F600", "''", "\u00e9."]])
KOMSU = S([("a\u02ffb c\u0370d", ("1", "2", "1", "173.52"))])
AYIRICI = S([("ev\tsu", ("2", "2", "1", "153.43")), ("ev\nsu", ("2", "2", "1", "153.43")),
             ("ev\rsu", ("2", "2", "1", "153.43")), ("ev\u00a0su", ("2", "2", "1", "153.43")),
             ("ev su", ("2", "2", "1", "153.43")), (" ev  su \n", ("2", "2", "1", "153.43")),
             ("ev\u000bsu", ("2", "1", "1", "115.87")), ("ev\u2003su", ("2", "1", "1", "115.87")),
             ("ev\u200bsu", ("2", "1", "1", "115.87")), ("ev\u3000su", ("2", "1", "1", "115.87")),
             ("ev\u2028su", ("2", "1", "1", "115.87"))])
ISARET = S([("Evet\u203c Hayır", ("4", "2", "1", "113.26")), ("Evet; hayır: belki", ("6", "3", "1", "110.65")),
            ("Evet\u3002Hayır", ("4", "1", "1", "35.52")), ("Ne?Ne!Ne.Ne\u2026Ne", ("5", "1", "5", "-2.57")),
            ("Evet\u061f Hayır", ("4", "2", "1", "113.26"))])
SESLI = S([("aeıioöuüâîû AEIİOÖUÜÂÎÛ", ("22", "2", "1", "-248.32")), ("\u00e4\u00eby", ("0", "1", "1", "196.22")),
           ("\u00e4\u00eb", SIFIR), ("w x q", ("0", "3", "1", "191.00"))])
ARDISIK = S([("Dur!!! Bak.", ("2", "2", "2", "156.04")), ("Gel . . . Git", ("2", "2", "2", "156.04")),
             ("Evet...hayır", ("4", "1", "2", "36.82")), ("Hmm\u2026 \u2026", ("0", "1", "1", "196.22")),
             ("...Merhaba", ("3", "1", "1", "75.69")), ("? Evet.", ("2", "1", "1", "115.87")),
             ("Ah! ' . Tamam.", ("3", "2", "2", "135.95"))])
KISALTMA = S([("Dr. Ali 3.14 aldı.", ("4", "4", "3", "155.17")), ("12.5.2024", ("0", "1", "3", "197.96")),
              ("5 elma 10 armut.", ("4", "4", "1", "148.21"))])
KESME = S([("İzmir\u2019de iyi-kötü - herkes \u2014 geldi.", ("11", "4", "1", "77.90")),
           ("Ankara'ya", ("4", "1", "1", "35.52")), ("-", SIFIR)])
NOKTASIZ = S([("IŞIK ışık İNCİ inci", ("8", "4", "1", "108.04")), ("KÂR kâr", ("2", "2", "1", "153.43")),
              ("Îmân Û", ("3", "2", "1", "133.34"))])
YABANCI = S([("caf\u00e9", ("1", "1", "1", "156.04")), ("Stra\u00dfe", ("2", "1", "1", "115.87")),
             ("\u041c\u043e\u0441\u043a\u0432\u0430 ve \u0391\u03b8\u03ae\u03bd\u03b1", ("1", "1", "1", "156.04")),
             ("über", ("2", "1", "1", "115.87"))])
DIGER = S([("ev,su;el", ("3", "1", "1", "75.69")), ("Ev \U0001F600 su.", ("2", "2", "1", "153.43")),
           ("(Gel) \u00abGit\u00bb!", ("2", "2", "1", "153.43")), ("a\U0001F600b", ("1", "1", "1", "156.04"))])
YARI2 = S([(KUTUP, ("6", "1", "1", "-44.84")), ("3.", ("0", "1", "1", "196.22")), ("Anne", ("2", "1", "1", "115.87")),
           ("Anneanne", ("4", "1", "1", "35.52")), ("Bugün hava güzel", ("6", "3", "1", "110.65"))])
YARI1 = S([("Ali eve geldi. Ayşe gitti.", ("10", "5", "2", "112.0")),
           ("Anneanne otomobile anne ile gitti.", ("15", "5", "1", "65.3"))])
NSIFIR0 = S([(A_METIN, ("43", "10", "1", "0")), (B_METIN, ("42", "9", "2", "0"))])
NSIFIR1 = S([(A_METIN, ("43", "10", "1", "0.0")), (B_METIN, ("42", "9", "2", "-0.4"))])
YAKIN = ["metin", "Words", "word", "syllables ", "sentence", "atesman"]
UC = ["metin", "metin ", " "]
UC_SATIR = [["Ev.", "Su aktı.", "Ali geldi."]]


def V(kimlik, durum, kapsar, kehanet, girdi, beklenen=None):
    v = {"id": kimlik, "case": durum, "covers": kapsar, "oracle": kehanet, "input": girdi}
    if beklenen is not None:
        v["expected"] = beklenen
    return v


def TV(kimlik, durum, kapsar, ciftler, ondalik, kehanet=None):
    """Yalnız `metin` sütunlu geçerli vektör."""
    girdi, cikti = ciftler
    return V(kimlik, durum, kapsar, kehanet or kapsar[0], B(T(M, girdi), ondalik), SONUC(M, cikti))


VEKTORLER = [
    # bölümler
    V("contract-example", "typical", ["digit-words", "multi-sentence", "single-sentence", "zero-words"],
      "contract-example", B(T(["no", "metin"], ORNEK[0]), 2), SONUC(["no", "metin"], ORNEK[1])),
    V("single-sentence", "typical", ["single-sentence"], "single-sentence",
      B(T(["no", "metin"], TEK[0]), 1), SONUC(["no", "metin"], TEK[1])),
    V("multi-sentence", "typical", ["multi-sentence"], "multi-sentence",
      B(T(["no", "metin"], COK[0]), 3), SONUC(["no", "metin"], COK[1])),
    V("extra-columns", "typical", ["combining-mark", "duplicate-texts", "extra-columns"], "extra-columns",
      B(T(["no", "not", "metin", "ek"], EKSUT_GIRDI), 2), SONUC(["no", "not", "metin", "ek"], EKSUT_CIKTI)),
    # sınırlar
    TV("decimals-zero", "boundary", ["decimals-range", "half-up-tie"], OND0, 0, "decimals-range"),
    TV("decimals-eight", "boundary", ["decimals-range"], OND8, 8),
    V("decimals-nine", "invalid", ["decimals-range"], "sozlesme", B(T(M, [["Ev."]]), 9)),
    V("decimals-negative", "invalid", ["decimals-range"], "sozlesme", B(T(M, [["Ev."]]), -1)),
    V("decimals-string", "invalid", ["decimals-range"], "sozlesme", B(T(M, [["Ev."]]), "2")),
    V("decimals-bool", "invalid", ["decimals-range"], "sozlesme", B(T(M, [["Ev."]]), True)),
    V("decimals-nine-no-rows", "invalid", ["decimals-range", "no-rows"], "sozlesme", B(T(M, []), 9)),
    V("no-rows", "boundary", ["no-rows"], "no-rows", B(T(["no", "metin"], []), 2), SONUC(["no", "metin"], [])),
    V("no-rows-unknown-column", "invalid", ["no-rows"], "sozlesme", B(T(["no", "metin"], []), 2, "yazi")),
    TV("zero-words", "boundary", ["zero-words"], BOS, 2),
    V("combining-mark-low", "invalid", ["combining-mark"], "sozlesme",
      B(T(M, [["Ev."], ["a\u0300 b"]]), 2)),
    V("combining-mark-high", "invalid", ["combining-mark"], "sozlesme", B(T(M, [["e\u036f"]]), 2)),
    TV("combining-mark-neighbours", "boundary", ["combining-mark"], KOMSU, 2),
    TV("separator-set", "boundary", ["separator-set"], AYIRICI, 2),
    TV("sentence-mark-set", "boundary", ["sentence-mark-set", "unbounded-score"], ISARET, 2, "sentence-mark-set"),
    TV("vowel-set", "boundary", ["unbounded-score", "vowel-set", "zero-words"], SESLI, 2, "vowel-set"),
    V("reserved-words", "invalid", ["reserved-columns"], "sozlesme", B(T(["metin", "words"], [["Ev.", "1"]]), 2)),
    V("reserved-atesman-score-no-rows", "invalid", ["no-rows", "reserved-columns"], "sozlesme",
      B(T(["metin", "atesman_score"], []), 2)),
    V("reserved-near-names", "boundary", ["reserved-columns"], "reserved-columns",
      B(T(YAKIN, [["Ev.", "", "", "", "", ""]]), 2), SONUC(YAKIN, [["Ev.", "", "", "", "", "", "1", "1", "1",
                                                                     "156.04"]])),
    # uçlar
    TV("consecutive-marks", "edge", ["consecutive-marks"], ARDISIK, 2),
    TV("abbreviation-decimal", "edge", ["abbreviation-decimal", "digit-words"], KISALTMA, 2),
    TV("apostrophe-hyphen", "edge", ["apostrophe-hyphen"], KESME, 2),
    TV("dotless-i-case", "edge", ["dotless-i-case"], NOKTASIZ, 2),
    TV("non-turkish-letters", "edge", ["non-turkish-letters"], YABANCI, 2),
    TV("other-chars", "edge", ["other-chars"], DIGER, 2),
    TV("half-up-tie", "edge", ["half-up-tie", "unbounded-score"], YARI2, 2),
    TV("half-up-tie-tenths", "edge", ["half-up-tie"], YARI1, 1),
    TV("negative-zero", "edge", ["negative-zero"], NSIFIR0, 0),
    TV("negative-zero-tenths", "edge", ["negative-zero"], NSIFIR1, 1),
    V("exact-column-trailing-space", "edge", ["exact-column-name"], "exact-column-name",
      B(T(UC, UC_SATIR), 2, "metin "), SONUC(UC, [UC_SATIR[0] + ["3", "2", "1", "133.34"]])),
    V("whitespace-column-name", "edge", ["exact-column-name"], "exact-column-name",
      B(T(UC, UC_SATIR), 2, " "), SONUC(UC, [UC_SATIR[0] + ["4", "2", "1", "113.26"]])),
    V("text-column-case", "invalid", ["exact-column-name"], "sozlesme", B(T(M, [["Ev."]]), 2, "Metin")),
    # önkoşullar ve şema
    V("row-width", "invalid", [], "sozlesme", B(T(["no", "metin"], [["1", "Ev."], ["2"]]), 2)),
    V("non-string-cell", "invalid", [], "sozlesme", B(T(["no", "metin"], [[1, "Ev."]]), 2)),
    V("missing", "invalid", [], "sozlesme", {"table": T(M, [["Ev."]]), "text_column": "metin"}),
    V("extra-field", "invalid", [], "sozlesme", {**B(T(M, [["Ev."]]), 2), "formula": "flesch"}),
]
