# aql-sampling-plan 0.1.0 sözleşmesi

Görev: her satırda parti büyüklüğü, muayene seviyesi ve AQL değerinden tek örneklemeli normal muayene planını (örneklem adedi, kabul ve ret sayısı) bulur ve sonucu sabit adlı yeni sütunlar olarak en sona ekler. Kaynak: MIL-STD-105E (10 Mayıs 1989, ABD Savunma Bakanlığı; kamu malı) Tablo I (örneklem büyüklüğü kod harfleri) ve Tablo II-A (normal muayene, tek örnekleme, ana tablo). Not: ISO 2859-1 ve ANSI/ASQ Z1.4 aynı kod harfi ve plan değerlerini taşır; bu yalnız bilgi notudur, kaynak olarak kullanılmaz ve tabloları kopyalanmaz.

Girdi: `{"table": ortak tablo, "lot_size_column": ad, "level": {"column": ad} | {"constant": metin}, "aql": {"column": ad} | {"constant": ondalık metin}}`; başka alan yok; `level` ve `aql` nesnelerinde tam olarak birer alan. Sütundan verilen adlar (`lot_size_column` ve varsa `level.column`, `aql.column`) birbirinden farklıdır.

Kapsam: yalnız plan seçimi. Sıkılaştırılmış/gevşetilmiş muayene, geçiş kuralları, çift ve çoklu örnekleme, sınırlı (limit) numaralar ve muayene sonucuna göre kabul/ret kararı kapsam dışıdır (karar ayrı adımdır, ör. table-threshold-flag).

## Girdi değerleri

- Parti büyüklüğü: ondalık metin, tam sayı değerli (`500.0` = 500, `500.5` geçersiz), ≥ 2. Üst sınır yoktur (desenin 32 tam basamağı).
- Muayene seviyesi: tam olarak şu yedi metinden biri, birebir dizgi eşitliğiyle (harf duyarlı, kırpma yok): `S-1`, `S-2`, `S-3`, `S-4`, `I`, `II`, `III`. `ii`, `II `, `S1`, `2` geçersizdir.
- AQL: ondalık metin; sayısal değeri şu 26 değerden birine eşit olmalıdır: 0.010, 0.015, 0.025, 0.040, 0.065, 0.10, 0.15, 0.25, 0.40, 0.65, 1.0, 1.5, 2.5, 4.0, 6.5, 10, 15, 25, 40, 65, 100, 150, 250, 400, 650, 1000. Karşılaştırma sayısal değerle yapılır (`1` = `1.0` = `1.00`, `0.01` = `0.010`); listede olmayan değer (`2`, `3.0`, `0.005`) geçersizdir. AQL'nin "yüzde uygunsuz" ya da "yüz birimde uygunsuzluk" olarak okunması tabloyu değiştirmez; beceri ayırt etmez.
- `constant` olarak verilen seviye ve AQL satır olmasa da doğrulanır. `level.constant` metin, `aql.constant` ondalık metin olmalıdır (sayı, `null` geçersiz).

## Tablo I: kod harfi (parti büyüklüğü aralığı uçları dahil)

| Parti | S-1 | S-2 | S-3 | S-4 | I | II | III |
|---|---|---|---|---|---|---|---|
| 2–8 | A | A | A | A | A | A | B |
| 9–15 | A | A | A | A | A | B | C |
| 16–25 | A | A | B | B | B | C | D |
| 26–50 | A | B | B | C | C | D | E |
| 51–90 | B | B | C | C | C | E | F |
| 91–150 | B | B | C | D | D | F | G |
| 151–280 | B | C | D | E | E | G | H |
| 281–500 | B | C | D | E | F | H | J |
| 501–1200 | C | C | E | F | G | J | K |
| 1201–3200 | C | D | E | G | H | K | L |
| 3201–10000 | C | D | F | G | J | L | M |
| 10001–35000 | C | D | F | H | K | M | N |
| 35001–150000 | D | E | G | J | L | N | P |
| 150001–500000 | D | E | G | J | M | P | Q |
| 500001 ve üstü | D | E | H | K | N | Q | R |

## Tablo II-A: kod harfi → örneklem adedi n ve Ac/Re ya da ok

Hücre `Ac/Re` plandır; `↓`: aynı AQL sütununda aşağı doğru ilk plan kullanılır; `↑`: aynı sütunda yukarı doğru ilk plan kullanılır. Ok izlenince örneklem adedi de varılan satırın (yeni kod harfinin) n değeridir. Oklar zincirlenir (bir ok hücresinden geçilip ilk plan hücresine varılır).

| Kod | n | 0.010 | 0.015 | 0.025 | 0.040 | 0.065 | 0.10 | 0.15 | 0.25 | 0.40 | 0.65 | 1.0 | 1.5 | 2.5 | 4.0 | 6.5 | 10 | 15 | 25 | 40 | 65 | 100 | 150 | 250 | 400 | 650 | 1000 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| A | 2 | ↓ | ↓ | ↓ | ↓ | ↓ | ↓ | ↓ | ↓ | ↓ | ↓ | ↓ | ↓ | ↓ | ↓ | 0/1 | ↓ | ↓ | 1/2 | 2/3 | 3/4 | 5/6 | 7/8 | 10/11 | 14/15 | 21/22 | 30/31 |
| B | 3 | ↓ | ↓ | ↓ | ↓ | ↓ | ↓ | ↓ | ↓ | ↓ | ↓ | ↓ | ↓ | ↓ | 0/1 | ↑ | ↓ | 1/2 | 2/3 | 3/4 | 5/6 | 7/8 | 10/11 | 14/15 | 21/22 | 30/31 | 44/45 |
| C | 5 | ↓ | ↓ | ↓ | ↓ | ↓ | ↓ | ↓ | ↓ | ↓ | ↓ | ↓ | ↓ | 0/1 | ↑ | ↓ | 1/2 | 2/3 | 3/4 | 5/6 | 7/8 | 10/11 | 14/15 | 21/22 | 30/31 | 44/45 | ↑ |
| D | 8 | ↓ | ↓ | ↓ | ↓ | ↓ | ↓ | ↓ | ↓ | ↓ | ↓ | ↓ | 0/1 | ↑ | ↓ | 1/2 | 2/3 | 3/4 | 5/6 | 7/8 | 10/11 | 14/15 | 21/22 | 30/31 | 44/45 | ↑ | ↑ |
| E | 13 | ↓ | ↓ | ↓ | ↓ | ↓ | ↓ | ↓ | ↓ | ↓ | ↓ | 0/1 | ↑ | ↓ | 1/2 | 2/3 | 3/4 | 5/6 | 7/8 | 10/11 | 14/15 | 21/22 | 30/31 | 44/45 | ↑ | ↑ | ↑ |
| F | 20 | ↓ | ↓ | ↓ | ↓ | ↓ | ↓ | ↓ | ↓ | ↓ | 0/1 | ↑ | ↓ | 1/2 | 2/3 | 3/4 | 5/6 | 7/8 | 10/11 | 14/15 | 21/22 | ↑ | ↑ | ↑ | ↑ | ↑ | ↑ |
| G | 32 | ↓ | ↓ | ↓ | ↓ | ↓ | ↓ | ↓ | ↓ | 0/1 | ↑ | ↓ | 1/2 | 2/3 | 3/4 | 5/6 | 7/8 | 10/11 | 14/15 | 21/22 | ↑ | ↑ | ↑ | ↑ | ↑ | ↑ | ↑ |
| H | 50 | ↓ | ↓ | ↓ | ↓ | ↓ | ↓ | ↓ | 0/1 | ↑ | ↓ | 1/2 | 2/3 | 3/4 | 5/6 | 7/8 | 10/11 | 14/15 | 21/22 | ↑ | ↑ | ↑ | ↑ | ↑ | ↑ | ↑ | ↑ |
| J | 80 | ↓ | ↓ | ↓ | ↓ | ↓ | ↓ | 0/1 | ↑ | ↓ | 1/2 | 2/3 | 3/4 | 5/6 | 7/8 | 10/11 | 14/15 | 21/22 | ↑ | ↑ | ↑ | ↑ | ↑ | ↑ | ↑ | ↑ | ↑ |
| K | 125 | ↓ | ↓ | ↓ | ↓ | ↓ | 0/1 | ↑ | ↓ | 1/2 | 2/3 | 3/4 | 5/6 | 7/8 | 10/11 | 14/15 | 21/22 | ↑ | ↑ | ↑ | ↑ | ↑ | ↑ | ↑ | ↑ | ↑ | ↑ |
| L | 200 | ↓ | ↓ | ↓ | ↓ | 0/1 | ↑ | ↓ | 1/2 | 2/3 | 3/4 | 5/6 | 7/8 | 10/11 | 14/15 | 21/22 | ↑ | ↑ | ↑ | ↑ | ↑ | ↑ | ↑ | ↑ | ↑ | ↑ | ↑ |
| M | 315 | ↓ | ↓ | ↓ | 0/1 | ↑ | ↓ | 1/2 | 2/3 | 3/4 | 5/6 | 7/8 | 10/11 | 14/15 | 21/22 | ↑ | ↑ | ↑ | ↑ | ↑ | ↑ | ↑ | ↑ | ↑ | ↑ | ↑ | ↑ |
| N | 500 | ↓ | ↓ | 0/1 | ↑ | ↓ | 1/2 | 2/3 | 3/4 | 5/6 | 7/8 | 10/11 | 14/15 | 21/22 | ↑ | ↑ | ↑ | ↑ | ↑ | ↑ | ↑ | ↑ | ↑ | ↑ | ↑ | ↑ | ↑ |
| P | 800 | ↓ | 0/1 | ↑ | ↓ | 1/2 | 2/3 | 3/4 | 5/6 | 7/8 | 10/11 | 14/15 | 21/22 | ↑ | ↑ | ↑ | ↑ | ↑ | ↑ | ↑ | ↑ | ↑ | ↑ | ↑ | ↑ | ↑ | ↑ |
| Q | 1250 | 0/1 | ↑ | ↓ | 1/2 | 2/3 | 3/4 | 5/6 | 7/8 | 10/11 | 14/15 | 21/22 | ↑ | ↑ | ↑ | ↑ | ↑ | ↑ | ↑ | ↑ | ↑ | ↑ | ↑ | ↑ | ↑ | ↑ | ↑ |
| R | 2000 | ↑ | ↑ | 1/2 | 2/3 | 3/4 | 5/6 | 7/8 | 10/11 | 14/15 | 21/22 | ↑ | ↑ | ↑ | ↑ | ↑ | ↑ | ↑ | ↑ | ↑ | ↑ | ↑ | ↑ | ↑ | ↑ | ↑ | ↑ |

Tablonun kuralı (yukarıdaki ızgarayla aynıdır; ızgara bağlayıcıdır): kod harfi sırası r (A=0, B=1, …, H=7, J=8, …, N=12, P=13, Q=14, R=15; I ve O harfi yok), AQL sırası c (0.010=0, …, 1000=25), s = r + c. s ≤ 13: ↓; s = 14: 0/1; s = 15: ↑ (yalnız A satırında ↓); s = 16: ↓ (yalnız R satırında ↑); s = 17…24: sırasıyla 1/2, 2/3, 3/4, 5/6, 7/8, 10/11, 14/15, 21/22; s = 25: 30/31 ve s = 26: 44/45 yalnız A–E satırlarında, F–R satırlarında ↑; s ≥ 27: ↑. A/10 (↓, C satırına) ve R/0.015 (↑, P satırına) hücreleri tablonun kenarında ters yöndeki ok yerine plan bulunan yöne gösterir.

## Çıkış

- Girdi sütunları ve satır sırası aynen korunur; adı geçmeyen sütunlar denetlenmez ve hücreleri aynen taşınır. Sona sırasıyla sabit adlı altı sütun eklenir:
  - `code_letter`: Tablo I'den bulunan kod harfi.
  - `plan_code_letter`: oklar izlendikten sonra planın bulunduğu satırın kod harfi (ok yoksa `code_letter` ile aynı).
  - `sample_size`: `plan_code_letter` satırının n değeri.
  - `accept`: Ac; `reject`: Re.
  - `inspect_all`: `sample_size` ≥ parti büyüklüğü ise `yes`, değilse `no` (MIL-STD-105E notu: örneklem parti büyüklüğüne eşit ya da büyükse %100 muayene yapılır). `sample_size`, `accept`, `reject` bu durumda da tablodaki plan değerleridir; parti büyüklüğüne indirilmez.
- `sample_size`, `accept`, `reject` ondalıksız tam sayı metnidir (`50`, `0`); işaret ve nokta yok.
- Satırsız tablo: yalnız altı sütun adı eklenir (sabit `level` ve `aql` yine doğrulanır).
- Altı sabit addan biri girdi tablosunda zaten varsa girdi geçersizdir.

## Örnekler (elle hesap)

Girdi:

```json
{"table": {"columns": ["lot", "qty", "lvl", "aql"],
           "rows": [["P1", "500", "II", "2.5"],
                    ["P2", "120", "II", "1.0"],
                    ["P3", "8", "III", "0.65"],
                    ["P4", "200", "S-2", "4"],
                    ["P5", "1000000", "III", "0.015"]]},
 "lot_size_column": "qty", "level": {"column": "lvl"}, "aql": {"column": "aql"}}
```

- P1: 281–500, II → H; H/2.5 (s = 7 + 12 = 19) → 3/4, n = 50; 50 < 500 → `no`.
- P2: 91–150, II → F; F/1.0 (s = 15) ↑ → E 0/1, n = 13; `no`.
- P3: 2–8, III → B; B/0.65 (s = 10) ↓ → F 0/1 (ilk plan), n = 20; 20 ≥ 8 → `yes`.
- P4: 151–280, S-2 → C; C/4.0 (s = 15) ↑ → B 0/1, n = 3; `no`.
- P5: 500001+, III → R; R/0.015 ↑ → Q ↑ → P 0/1, n = 800; `no`.

Çıkış:

```json
{"table": {"columns": ["lot", "qty", "lvl", "aql", "code_letter", "plan_code_letter", "sample_size", "accept", "reject", "inspect_all"],
           "rows": [["P1", "500", "II", "2.5", "H", "H", "50", "3", "4", "no"],
                    ["P2", "120", "II", "1.0", "F", "E", "13", "0", "1", "no"],
                    ["P3", "8", "III", "0.65", "B", "F", "20", "0", "1", "yes"],
                    ["P4", "200", "S-2", "4", "C", "B", "3", "0", "1", "no"],
                    ["P5", "1000000", "III", "0.015", "R", "P", "800", "0", "1", "no"]]}}
```

İkinci örnek (sabitlerle): `{"table": {"columns": ["qty"], "rows": [["10"], ["50"]]}, "lot_size_column": "qty", "level": {"constant": "S-1"}, "aql": {"constant": "1000"}}` → satır 1: 9–15, S-1 → A; A/1000 → 30/31, n = 2; `no`. Satır 2: 26–50, S-1 → A; aynı plan. Çıkış satırları `["10", "A", "A", "2", "30", "31", "no"]`, `["50", "A", "A", "2", "30", "31", "no"]`.

## Geçersizlik ve ortak kurallar

- Ondalık metin deseni `^-?[0-9]{1,32}(\.[0-9]{1,8})?$` (nokta ayraç; `-0` sıfırdır). Boş hücre (`""`) ya da boşluk içeren hücre (`" 500"`) desene uymaz, geçersizdir.
- Parti büyüklüğü < 2, tam sayı değerli olmayan, seviye listesi dışı, AQL listesi dışı her değer geçersizdir.
- Her satır başlık genişliğindedir; sütun adları boş değil ve benzersizdir; adı geçen sütunlar tabloda vardır.
- Kurala uymayan tek bir hücre (adı geçen sütunlarda) bütün girdiyi INVALID_INPUT yapar.
- Hata: şemaya ya da bu koşullara uymayan girdi `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2.
- Belirlenimli: tablolar sözleşmeye gömülü sabittir; kayan nokta yok; aynı girdi her ortamda bayt bayt aynı çıktıyı verir.
