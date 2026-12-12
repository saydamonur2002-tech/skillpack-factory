from fabrika.sema import ONDALIK, SUTUN_ADI, TABLO, TABLO_SONUC

AD = "aql-sampling-plan"
SURUM = "0.1.0"
GOMULU = ["tablo.py"]
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Find the single sampling normal inspection plan (code letter, sample size, accept and reject numbers) "
            "per row from lot size, inspection level and AQL with the MIL-STD-105E tables. Use it for incoming "
            "and final inspection plans.")
GOVDE = (
    "Her satırda parti büyüklüğü, muayene seviyesi ve AQL değerinden tek örneklemeli normal muayene planını bulur "
    "ve sonucu sabit adlı altı yeni sütun olarak en sona ekler. Kaynak: MIL-STD-105E (1989, ABD Savunma "
    "Bakanlığı, kamu malı) Tablo I (örneklem büyüklüğü kod harfleri) ve Tablo II-A (normal muayene, tek "
    "örnekleme).\n\n"
    "Girdi: `table`, `lot_size_column`, `level` (`{\"column\": ad}` ya da `{\"constant\": metin}`) ve `aql` "
    "(`{\"column\": ad}` ya da `{\"constant\": ondalık metin}`); başka alan yoktur; `level` ve `aql` nesnelerinde "
    "tam olarak birer alan. Sütundan verilen adlar birbirinden farklıdır.\n\n"
    "- Parti büyüklüğü: ondalık metin (`^-?[0-9]{1,32}(\\.[0-9]{1,8})?$`, nokta ayraç), tam sayı değerli "
    "(`500.0` = 500, `500.5` geçersiz), ≥ 2; üst sınır yok.\n"
    "- Muayene seviyesi: birebir `S-1`, `S-2`, `S-3`, `S-4`, `I`, `II`, `III` (harf duyarlı, kırpma yok).\n"
    "- AQL: sayısal değeri 0.010, 0.015, 0.025, 0.040, 0.065, 0.10, 0.15, 0.25, 0.40, 0.65, 1.0, 1.5, 2.5, 4.0, "
    "6.5, 10, 15, 25, 40, 65, 100, 150, 250, 400, 650, 1000 değerlerinden biri (`1` = `1.0`, `0.01` = `0.010`).\n"
    "- Tablo I parti aralığı ve seviyeden kod harfini verir; Tablo II-A kod harfi ve AQL hücresinde `Ac/Re` "
    "planını ya da oku verir. `↓` aynı AQL sütununda aşağıdaki ilk plana, `↑` yukarıdaki ilk plana gider; oklar "
    "zincirlenir ve örneklem adedi varılan satırın n değeridir.\n"
    "- Eklenen sütunlar sırasıyla: `code_letter`, `plan_code_letter`, `sample_size`, `accept`, `reject`, "
    "`inspect_all` (`sample_size` ≥ parti büyüklüğü ise `yes`, değilse `no`; plan değerleri parti büyüklüğüne "
    "indirilmez). Sayılar ondalıksız tam sayı metnidir.\n"
    "- Sıkılaştırılmış/gevşetilmiş muayene, çift/çoklu örnekleme ve kabul/ret kararı kapsam dışıdır.\n\n"
    "Önkoşullar: her satır başlık genişliğindedir; adı geçen sütunlar tabloda vardır; altı sabit addan biri "
    "tabloda varsa girdi geçersizdir. Adı geçmeyen sütunlar denetlenmez. Sabit seviye ve AQL satır olmasa da "
    "doğrulanır. Kurala uymayan tek bir hücre bütün girdiyi INVALID_INPUT yapar. Satırsız tablo: yalnız altı "
    "sütun adı eklenir.")
SEVIYE = {"type": "string"}
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False, "required": ["table", "lot_size_column", "level", "aql"],
    "description": "Tablo, parti büyüklüğü sütunu, muayene seviyesi ve AQL (her biri sütun ya da sabit).",
    "properties": {
        "table": TABLO, "lot_size_column": SUTUN_ADI,
        "level": {"oneOf": [
            {"type": "object", "additionalProperties": False, "required": ["column"], "properties": {"column": SUTUN_ADI}},
            {"type": "object", "additionalProperties": False, "required": ["constant"],
             "properties": {"constant": SEVIYE}}]},
        "aql": {"oneOf": [
            {"type": "object", "additionalProperties": False, "required": ["column"], "properties": {"column": SUTUN_ADI}},
            {"type": "object", "additionalProperties": False, "required": ["constant"],
             "properties": {"constant": {"type": "string", "pattern": ONDALIK}}}]},
    },
}
SONUC_SEMASI = TABLO_SONUC
BOLUMLER = ["column-inputs", "constant-inputs", "mixed-inputs", "special-levels"]
SINIRLAR = ["aql-list-ends", "inspect-all-equality", "lot-band-edges", "lot-integer-valued", "lot-size-min",
            "no-rows"]
UCLAR = ["a-row-down", "equal-decimal-forms", "exact-level-text", "long-down-chain", "r-row-up",
         "reserved-names", "untouched-columns", "upper-right-up"]
KAPSAM = {
    "column-inputs": "Seviye ve AQL satır sütunlarından; farklı parti, seviye ve AQL birleşimleri (sözleşme "
                     "örneği dahil).",
    "constant-inputs": "Seviye `II` ve AQL `1.5` sabit; dört parti büyüklüğü.",
    "mixed-inputs": "Seviye sütundan ve AQL sabit; seviye sabit ve AQL sütundan.",
    "special-levels": "Yedi seviyenin hepsi aynı partide: 600000 adet AQL 2.5 ve 16 adet AQL 25.",
    "lot-size-min": "Parti 2 (ve `2.0`) geçerli, `inspect_all` `yes`; 1 ve `-0` INVALID_INPUT.",
    "lot-band-edges": "Seviye II, AQL 1.0: Tablo I'in her aralık sınırının iki yanı (8/9 … 500000/500001) ve 32 "
                      "basamaklı parti.",
    "lot-integer-valued": "`500.0`, `0500`, `500.00000000` geçerli; `500.5` ve `500.00000001` INVALID_INPUT.",
    "inspect-all-equality": "Örneklem = parti (50/50) `yes`; parti 51 ile aynı n = 50 `no`.",
    "aql-list-ends": "Listenin uçları 0.010 ve 1000 geçerli; 0.005, 1500 ve liste arası 2 INVALID_INPUT.",
    "no-rows": "Satırsız tablo: altı sütun adı eklenir; sabit seviye `IV` ya da sabit AQL `3.0` satırsızken de "
               "INVALID_INPUT.",
    "a-row-down": "A satırında s = 15 hücresi (A/10) aşağı C'ye; A/15 aşağı B'ye.",
    "r-row-up": "R satırında s = 15 ve 16 yukarı (R/0.010 → Q, R/0.015 → P); Q/0.025 aşağı R'ye.",
    "upper-right-up": "Sağ üst ok bölgesi: 30/31 ve 44/45 yalnız A–E satırlarında; F/100 → E, F/400 → D, "
                      "F/1000 ve R/1000 → B.",
    "long-down-chain": "Parti 2 ile AQL 0.010 ve 0.015: A'dan Q'ya ve P'ye uzun aşağı zincir, `inspect_all` "
                       "`yes`.",
    "equal-decimal-forms": "AQL `1` = `1.00`, `0.01` = `0.0100`, `010` = 10, `1000.00000000`, `0.4`; parti "
                           "`0500` = `500.0` = 500.",
    "exact-level-text": "`ii` (sütunda) ve `II ` (sabitte) seviye değildir: INVALID_INPUT.",
    "untouched-columns": "Adı geçmeyen sütunlardaki boş, boşluklu ve metin hücreler denetlenmez, aynen taşınır.",
    "reserved-names": "Tabloda `accept` ya da `code_letter` adlı (adı geçmeyen) sütun varsa INVALID_INPUT.",
}
ORNEK_GECERLI = "contract-example"
ORNEK_GECERSIZ = "level-lowercase"
OGRETI = ("Önce Tablo I parti büyüklüğü aralığı ve muayene seviyesinden kod harfini verir. Sonra Tablo II-A'da "
          "kod harfi satırı ile AQL sütununun kesiştiği hücre okunur: hücrede plan varsa o kullanılır; ok varsa "
          "aynı AQL sütununda okun yönünde ilk plana gidilir ve örneklem adedi de o satırdan alınır. Örneklem "
          "parti büyüklüğünden küçük değilse bütün parti muayene edilir.")
KAYNAK = ("MIL-STD-105E (10 Mayıs 1989, ABD Savunma Bakanlığı, kamu malı): Tablo I örneklem büyüklüğü kod harfleri "
          "ve Tablo II-A normal muayene tek örnekleme ana tablosu; değerler sözleşmeye gömülü ızgaradan okundu. "
          "Beklenen satırlar beceri koşusundan önce elle, kod harfi sırası r ve AQL sırası c ile s = r + c "
          "hesaplanıp ızgarada ok izlenerek bulundu; ayrıca yalnız denetim için sözleşmedeki ızgara ile s kuralının "
          "birbirini tuttuğu ve her elle bulunan hücrenin ızgarada aynı olduğu ayrı bir okuma betiğiyle karşılaştırıldı "
          "(beceri kodu değil). Ortak `fabrika/tablo.py` gömülü.")

BEKLENEN_MD = """# Önceden belirlenmiş beklenen sonuçlar

Elle hesaplandı. Kod harfi sırası r: A0 B1 C2 D3 E4 F5 G6 H7 J8 K9 L10 M11 N12 P13 Q14 R15; örneklem n: A2 B3 C5
D8 E13 F20 G32 H50 J80 K125 L200 M315 N500 P800 Q1250 R2000. AQL sırası c: 0.010=0, 0.015=1, 0.025=2, 0.040=3,
0.065=4, 0.10=5, 0.15=6, 0.25=7, 0.40=8, 0.65=9, 1.0=10, 1.5=11, 2.5=12, 4.0=13, 6.5=14, 10=15, 15=16, 25=17,
40=18, 65=19, 100=20, 150=21, 250=22, 400=23, 650=24, 1000=25. s = r + c; s ≤ 13 ↓; 14 0/1; 15 ↑ (A'da ↓);
16 ↓ (R'de ↑); 17…24: 1/2, 2/3, 3/4, 5/6, 7/8, 10/11, 14/15, 21/22; 25 30/31 ve 26 44/45 yalnız A–E, F–R'de ↑;
≥ 27 ↑. Her hücre sözleşmedeki ızgarayla da tek tek karşılaştırıldı.
Eklenen sütunlar: code_letter, plan_code_letter, sample_size, accept, reject, inspect_all.

Varsayımlar (sözleşme açıkça söylemiyor):
- Sonuç `{"table": {...}}` biçimindedir (ortak tablo sonucu).
- Yalnız sözleşmede açık yazılan kurallar sınandı; sözleşmenin sessiz kaldığı bir davranışa dayanan vektör yok.

## contract-example
Sözleşme örneği yeniden elle: P1 500 II → H; H/2.5 s = 7 + 12 = 19 → 3/4, n 50, 50 < 500 no. P2 120 II → F;
F/1.0 s = 15 ↑ → E s 14 0/1, n 13. P3 8 III → B; B/0.65 s = 10 ↓ C 11 D 12 E 13 F 14 → 0/1, n 20, 20 ≥ 8 yes.
P4 200 S-2 → C; C/4.0 s = 15 ↑ → B 0/1, n 3. P5 1000000 III → R; R/0.015 s = 16 ↑ (R) → Q s 15 ↑ → P s 14 0/1,
n 800.

## column-inputs
K1 1500 II → 1201–3200 → K; K/0.65 s = 9 + 9 = 18 → 2/3, n 125, no.
K2 60 I → 51–90 → C; C/4.0 s = 15 ↑ → B s 14 → 0/1, n 3, no.
K3 20000 III → 10001–35000 → N; N/0.25 s = 12 + 7 = 19 → 3/4, n 500, no.
K4 300 S-3 → 281–500 → D; D/1.5 s = 3 + 11 = 14 → 0/1, n 8, no.
K5 12 S-4 → 9–15 → A; A/40 s = 18 → 2/3, n 2, no.
K6 5 II → 2–8 → A; A/0.10 s = 5 ↓ … K s = 14 → 0/1, n 125, 125 ≥ 5 yes.
`not` sütunu (`""`, `x`, `" "`, `-`, `?`, `0`) denetlenmez.

## constant-inputs
Seviye II, AQL 1.5 (c 11). 100 → F s 16 ↓ (F, R değil) → G s 17 1/2, n 32. 800 → J s 19 3/4, n 80.
5000 → L s 21 7/8, n 200. 40 → D s 14 0/1, n 8. Hepsi no.

## mixed-level-column
AQL sabit 0.40 (c 8). 3000 S-1 → C; s 10 ↓ D E F → G s 14 0/1, n 32. 3000 III → L s 18 2/3, n 200.
150 I → D s 11 ↓ → G 0/1, n 32. 151 I → E s 12 ↓ → G 0/1, n 32. Hepsi no.

## mixed-aql-column
Seviye sabit I. 1000 → G (r 6): 0.015 s 7 ↓ … P s 14 0/1, n 800, 800 < 1000 no. 650 s 30 ↑ F 29 E 28 D 27
↑ → C s 26 44/45, n 5. 6.5 s 20 5/6, n 32. 1201 → H: 6.5 s 21 7/8, n 50.

## special-levels-large-lot
Parti 600000 (500001 ve üstü), AQL 2.5 (c 12). S-1 D s 15 ↑ → C 0/1, n 5. S-2 E s 16 ↓ → F s 17 1/2, n 20.
S-3 H s 19 3/4, n 50. S-4 K s 21 7/8, n 125. I N s 24 21/22, n 500. II Q s 26 ↑ (F–R) → P s 25 ↑ → N 21/22,
n 500. III R s 27 ↑ → Q ↑ → P ↑ → N 21/22, n 500. Hepsi no.

## special-levels-small-lot
Parti 16 (16–25), AQL 25 (c 17). S-1 A, S-2 A: s 17 1/2, n 2. S-3 B, S-4 B, I B: s 18 2/3, n 3. II C: s 19 3/4,
n 5. III D: s 20 5/6, n 8. Hepsi < 16 → no.

## lot-size-min
Seviye III, AQL 6.5 (c 14). 2 ve `2.0` → 2–8 III → B; B/6.5 s 15 ↑ → A s 14 0/1, n 2; 2 ≥ 2 yes. 3 → aynı
plan, 2 < 3 no. 8 → no. Parti 1 ve `-0` → INVALID_INPUT (< 2).

## lot-band-edges-low
Seviye II, AQL 1.0 (c 10). 2, 8 → A s 10 ↓ → E s 14 0/1, n 13; 13 ≥ 2 ve 13 ≥ 8 yes. 9 → B s 11 ↓ → E, 13 ≥ 9
yes. 15 → B → E, 13 < 15 no. 16, 25 → C s 12 ↓ → E. 26, 50 → D s 13 ↓ → E. 51, 90 → E s 14 0/1. 91, 150 → F s 15
↑ → E 0/1. Hepsi n 13.

## lot-band-edges-high
Seviye II, AQL 1.0. 151, 280 → G s 16 ↓ → H s 17 1/2, n 50. 281, 500 → H 1/2, n 50. 501, 1200 → J s 18 2/3, n 80.
1201, 3200 → K s 19 3/4, n 125. 3201, 10000 → L s 20 5/6, n 200. 10001, 35000 → M s 21 7/8, n 315.
35001, 150000 → N s 22 10/11, n 500. 150001, 500000 → P s 23 14/15, n 800. 500001 ve 32 dokuz → Q s 24 21/22,
n 1250. Hepsi no.

## lot-integer-valued
Bkz. equal-decimal-forms (`0500`, `500.0`, `500.00000000` geçerli). `500.5` ve `500.00000001` tam sayı değerli
değil → INVALID_INPUT.

## inspect-all-equality
Seviye II, AQL 0.25 (c 7). 49, 50 → D s 10 ↓ E F G → H s 14 0/1, n 50; 50 ≥ 49 ve 50 ≥ 50 yes. 51 → E s 11 ↓
→ H 0/1, n 50; 50 < 51 no.

## aql-list-ends
Seviye I, parti 1000 → G (r 6). 0.010 s 6 ↓ … Q s 14 0/1, n 1250; 1250 ≥ 1000 yes. 1000 s 31 ↑ … E 29, D 28,
C 27 ↑ → B s 26 44/45, n 3; no. 0.005, 1500 ve 2 listede yok → INVALID_INPUT.

## no-rows
Sütunlar lot, qty, lvl, aql (sütun girdileri) ya da qty (sabitler II ve 1.0) → altı ad eklenir, rows [].
Satırsızken sabit seviye `IV` ve sabit AQL `3.0` → INVALID_INPUT.

## a-row-down
Seviye S-1, parti 10 → 9–15 → A. 6.5: s 14 0/1, n 2. 10: s 15 ↓ (A) → B s 16 ↓ → C s 17 1/2, n 5. 15: s 16 ↓
(R değil) → B s 17 1/2, n 3. 25: s 17 1/2, n 2. Hepsi no.

## r-row-up
Parti 600000. III → R: 0.010 s 15 ↑ → Q s 14 0/1, n 1250. 0.015 s 16 ↑ (R) → Q s 15 ↑ → P 0/1, n 800. 0.025 s 17
1/2, n 2000. 1000 s 40 ↑ … B s 26 44/45, n 3. II → Q: 0.025 s 16 ↓ → R s 17 1/2, n 2000. 0.010 s 14 0/1, n 1250.
Hepsi no.

## upper-right-up
Seviye II, parti 100 → F (r 5). 100 s 25 ↑ (F) → E s 24 21/22, n 13. 150 s 26 ↑ → E s 25 30/31, n 13. 250 s 27
↑ → E s 26 44/45, n 13. 400 s 28 ↑ → E 27 ↑ → D s 26 44/45, n 8. 1000 s 30 ↑ … → B s 26 44/45, n 3. Hepsi no.

## long-down-chain
Parti 2. I → A: 0.010 s 0 ↓ … Q s 14 0/1, n 1250 yes; 0.015 → P 0/1, n 800 yes. III → B: 0.010 → Q 0/1, n 1250
yes.

## equal-decimal-forms
Seviye II. Parti `0500`, `500.0`, `500.00000000`, `500` hepsi 500 → H (r 7). AQL `1`, `1.00` = 1.0: s 17 1/2,
n 50, no. `0.01`, `0.0100` = 0.010: s 7 ↓ … Q 0/1, n 1250, yes. `010` = 10: s 22 10/11, n 50. `1000.00000000`:
s 32 ↑ … B 44/45, n 3. `0.4` = 0.40: s 15 ↑ → G s 14 0/1, n 32. Girdi hücreleri olduğu gibi kalır.

## exact-level-text, reserved-names ve diğer geçersizler
`ii`, `II ` → INVALID_INPUT. Tabloda `accept` ya da `code_letter` → INVALID_INPUT. Ayrıca: boş parti hücresi,
boşluklu ` 500`, `level` iki alanlı, `aql.constant` JSON sayısı, aynı sütun hem parti hem AQL, bilinmeyen sütun,
eksik ve fazla alan → INVALID_INPUT.
"""

T = lambda sutunlar, satirlar: {"columns": sutunlar, "rows": satirlar}  # noqa: E731
EKLER = ["code_letter", "plan_code_letter", "sample_size", "accept", "reject", "inspect_all"]
SUT = lambda ad: {"column": ad}  # noqa: E731
SAB = lambda deger: {"constant": deger}  # noqa: E731


def A(tablo, seviye, aql, parti="qty"):
    return {"table": tablo, "lot_size_column": parti, "level": seviye, "aql": aql}


def SONUC(sutunlar, satirlar, planlar):
    return {"table": T(sutunlar + EKLER, [s + p.split() for s, p in zip(satirlar, planlar)])}


QLA = ["lot", "qty", "lvl", "aql"]
QA = ["lot", "qty", "aql"]
QL = ["lot", "qty", "lvl"]
Q1 = ["lot", "qty"]
N32 = "9" * 32

ORNEK = [["P1", "500", "II", "2.5"], ["P2", "120", "II", "1.0"], ["P3", "8", "III", "0.65"],
         ["P4", "200", "S-2", "4"], ["P5", "1000000", "III", "0.015"]]
KOLON = [["K1", "1500", "II", "0.65", ""], ["K2", "60", "I", "4.0", "x"], ["K3", "20000", "III", "0.25", " "],
         ["K4", "300", "S-3", "1.5", "-"], ["K5", "12", "S-4", "40", "?"], ["K6", "5", "II", "0.10", "0"]]
SABIT = [["C1", "100"], ["C2", "800"], ["C3", "5000"], ["C4", "40"]]
KARMA1 = [["M1", "3000", "S-1"], ["M2", "3000", "III"], ["M3", "150", "I"], ["M4", "151", "I"]]
KARMA2 = [["M5", "1000", "0.015"], ["M6", "1000", "650"], ["M7", "1000", "6.5"], ["M8", "1201", "6.5"]]
SEVIYELER = ["S-1", "S-2", "S-3", "S-4", "I", "II", "III"]
BUYUK = [["Y" + str(i + 1), "600000", s] for i, s in enumerate(SEVIYELER)]
KUCUK = [["Z" + str(i + 1), "16", s] for i, s in enumerate(SEVIYELER)]
ASGARI = [["A1", "2"], ["A2", "2.0"], ["A3", "3"], ["A4", "8"]]
ALT = ["2", "8", "9", "15", "16", "25", "26", "50", "51", "90", "91", "150"]
UST = ["151", "280", "281", "500", "501", "1200", "1201", "3200", "3201", "10000", "10001", "35000", "35001",
       "150000", "150001", "500000", "500001", N32]
ESIT = [["E1", "49"], ["E2", "50"], ["E3", "51"]]
UCLAR_AQL = [["U1", "1000", "0.010"], ["U2", "1000", "1000"]]
AROW = [["R1", "10", "6.5"], ["R2", "10", "10"], ["R3", "10", "15"], ["R4", "10", "25"]]
RROW = [["W1", "600000", "III", "0.010"], ["W2", "600000", "III", "0.015"], ["W3", "600000", "III", "0.025"],
        ["W4", "600000", "III", "1000"], ["W5", "600000", "II", "0.025"], ["W6", "600000", "II", "0.010"]]
SAGUST = [["F1", "100", "100"], ["F2", "100", "150"], ["F3", "100", "250"], ["F4", "100", "400"],
          ["F5", "100", "1000"]]
ZINCIR = [["D1", "2", "I", "0.010"], ["D2", "2", "I", "0.015"], ["D3", "2", "III", "0.010"]]
BICIM = [["B1", "0500", "1"], ["B2", "500.0", "1.00"], ["B3", "500.00000000", "0.01"], ["B4", "500", "0.0100"],
         ["B5", "500", "010"], ["B6", "500", "1000.00000000"], ["B7", "500", "0.4"]]

VEKTORLER = [
    # bölümler
    {"id": "contract-example", "case": "typical", "covers": ["column-inputs"], "oracle": "contract-example",
     "input": A(T(QLA, ORNEK), SUT("lvl"), SUT("aql")),
     "expected": SONUC(QLA, ORNEK, ["H H 50 3 4 no", "F E 13 0 1 no", "B F 20 0 1 yes", "C B 3 0 1 no",
                                    "R P 800 0 1 no"])},
    {"id": "column-inputs", "case": "typical", "covers": ["column-inputs", "untouched-columns"],
     "oracle": "column-inputs",
     "input": A(T(QLA + ["not"], KOLON), SUT("lvl"), SUT("aql")),
     "expected": SONUC(QLA + ["not"], KOLON, ["K K 125 2 3 no", "C B 3 0 1 no", "N N 500 3 4 no", "D D 8 0 1 no",
                                              "A A 2 2 3 no", "A K 125 0 1 yes"])},
    {"id": "constant-inputs", "case": "typical", "covers": ["constant-inputs"], "oracle": "constant-inputs",
     "input": A(T(Q1, SABIT), SAB("II"), SAB("1.5")),
     "expected": SONUC(Q1, SABIT, ["F G 32 1 2 no", "J J 80 3 4 no", "L L 200 7 8 no", "D D 8 0 1 no"])},
    {"id": "mixed-level-column", "case": "typical", "covers": ["mixed-inputs"], "oracle": "mixed-level-column",
     "input": A(T(QL, KARMA1), SUT("lvl"), SAB("0.40")),
     "expected": SONUC(QL, KARMA1, ["C G 32 0 1 no", "L L 200 2 3 no", "D G 32 0 1 no", "E G 32 0 1 no"])},
    {"id": "mixed-aql-column", "case": "typical", "covers": ["mixed-inputs"], "oracle": "mixed-aql-column",
     "input": A(T(QA, KARMA2), SAB("I"), SUT("aql")),
     "expected": SONUC(QA, KARMA2, ["G P 800 0 1 no", "G C 5 44 45 no", "G G 32 5 6 no", "H H 50 7 8 no"])},
    {"id": "special-levels-large-lot", "case": "typical", "covers": ["special-levels"],
     "oracle": "special-levels-large-lot",
     "input": A(T(QL, BUYUK), SUT("lvl"), SAB("2.5")),
     "expected": SONUC(QL, BUYUK, ["D C 5 0 1 no", "E F 20 1 2 no", "H H 50 3 4 no", "K K 125 7 8 no",
                                   "N N 500 21 22 no", "Q N 500 21 22 no", "R N 500 21 22 no"])},
    {"id": "special-levels-small-lot", "case": "typical", "covers": ["special-levels"],
     "oracle": "special-levels-small-lot",
     "input": A(T(QL, KUCUK), SUT("lvl"), SAB("25")),
     "expected": SONUC(QL, KUCUK, ["A A 2 1 2 no", "A A 2 1 2 no", "B B 3 2 3 no", "B B 3 2 3 no",
                                   "B B 3 2 3 no", "C C 5 3 4 no", "D D 8 5 6 no"])},
    # sınırlar
    {"id": "lot-size-min", "case": "boundary", "covers": ["lot-size-min"], "oracle": "lot-size-min",
     "input": A(T(Q1, ASGARI), SAB("III"), SAB("6.5")),
     "expected": SONUC(Q1, ASGARI, ["B A 2 0 1 yes", "B A 2 0 1 yes", "B A 2 0 1 no", "B A 2 0 1 no"])},
    {"id": "lot-size-one", "case": "invalid", "covers": ["lot-size-min"], "oracle": "sozlesme",
     "input": A(T(Q1, [["A1", "2"], ["A2", "1"]]), SAB("III"), SAB("6.5"))},
    {"id": "lot-size-negative-zero", "case": "invalid", "covers": ["lot-size-min"], "oracle": "sozlesme",
     "input": A(T(Q1, [["A1", "-0"]]), SAB("II"), SAB("1.0"))},
    {"id": "lot-band-edges-low", "case": "boundary", "covers": ["lot-band-edges"], "oracle": "lot-band-edges-low",
     "input": A(T(Q1, [["L" + p, p] for p in ALT]), SAB("II"), SAB("1.0")),
     "expected": SONUC(Q1, [["L" + p, p] for p in ALT],
                       ["A E 13 0 1 yes", "A E 13 0 1 yes", "B E 13 0 1 yes", "B E 13 0 1 no",
                        "C E 13 0 1 no", "C E 13 0 1 no", "D E 13 0 1 no", "D E 13 0 1 no",
                        "E E 13 0 1 no", "E E 13 0 1 no", "F E 13 0 1 no", "F E 13 0 1 no"])},
    {"id": "lot-band-edges-high", "case": "boundary", "covers": ["lot-band-edges"], "oracle": "lot-band-edges-high",
     "input": A(T(Q1, [["H" + str(i), p] for i, p in enumerate(UST)]), SAB("II"), SAB("1.0")),
     "expected": SONUC(Q1, [["H" + str(i), p] for i, p in enumerate(UST)],
                       ["G H 50 1 2 no", "G H 50 1 2 no", "H H 50 1 2 no", "H H 50 1 2 no",
                        "J J 80 2 3 no", "J J 80 2 3 no", "K K 125 3 4 no", "K K 125 3 4 no",
                        "L L 200 5 6 no", "L L 200 5 6 no", "M M 315 7 8 no", "M M 315 7 8 no",
                        "N N 500 10 11 no", "N N 500 10 11 no", "P P 800 14 15 no", "P P 800 14 15 no",
                        "Q Q 1250 21 22 no", "Q Q 1250 21 22 no"])},
    {"id": "lot-not-integer", "case": "invalid", "covers": ["lot-integer-valued"], "oracle": "sozlesme",
     "input": A(T(Q1, [["X1", "500.5"]]), SAB("II"), SAB("1.0"))},
    {"id": "lot-not-integer-tiny", "case": "invalid", "covers": ["lot-integer-valued"], "oracle": "sozlesme",
     "input": A(T(Q1, [["X1", "500"], ["X2", "500.00000001"]]), SAB("II"), SAB("1.0"))},
    {"id": "inspect-all-equality", "case": "boundary", "covers": ["inspect-all-equality"],
     "oracle": "inspect-all-equality",
     "input": A(T(Q1, ESIT), SAB("II"), SAB("0.25")),
     "expected": SONUC(Q1, ESIT, ["D H 50 0 1 yes", "D H 50 0 1 yes", "E H 50 0 1 no"])},
    {"id": "aql-list-ends", "case": "boundary", "covers": ["aql-list-ends"], "oracle": "aql-list-ends",
     "input": A(T(QA, UCLAR_AQL), SAB("I"), SUT("aql")),
     "expected": SONUC(QA, UCLAR_AQL, ["G Q 1250 0 1 yes", "G B 3 44 45 no"])},
    {"id": "aql-below-list", "case": "invalid", "covers": ["aql-list-ends"], "oracle": "sozlesme",
     "input": A(T(QA, [["U1", "1000", "0.010"], ["U2", "1000", "0.005"]]), SAB("I"), SUT("aql"))},
    {"id": "aql-above-list", "case": "invalid", "covers": ["aql-list-ends"], "oracle": "sozlesme",
     "input": A(T(Q1, [["U1", "1000"]]), SAB("I"), SAB("1500"))},
    {"id": "aql-between-list", "case": "invalid", "covers": ["aql-list-ends"], "oracle": "sozlesme",
     "input": A(T(QA, [["U1", "1000", "2"]]), SAB("I"), SUT("aql"))},
    {"id": "no-rows-columns", "case": "boundary", "covers": ["no-rows"], "oracle": "no-rows",
     "input": A(T(QLA, []), SUT("lvl"), SUT("aql")), "expected": SONUC(QLA, [], [])},
    {"id": "no-rows-constants", "case": "boundary", "covers": ["no-rows"], "oracle": "no-rows",
     "input": A(T(["qty"], []), SAB("II"), SAB("1.0")), "expected": SONUC(["qty"], [], [])},
    {"id": "no-rows-bad-level", "case": "invalid", "covers": ["no-rows"], "oracle": "sozlesme",
     "input": A(T(["qty"], []), SAB("IV"), SAB("1.0"))},
    {"id": "no-rows-bad-aql", "case": "invalid", "covers": ["no-rows"], "oracle": "sozlesme",
     "input": A(T(["qty"], []), SAB("II"), SAB("3.0"))},
    # uçlar
    {"id": "a-row-down", "case": "edge", "covers": ["a-row-down"], "oracle": "a-row-down",
     "input": A(T(QA, AROW), SAB("S-1"), SUT("aql")),
     "expected": SONUC(QA, AROW, ["A A 2 0 1 no", "A C 5 1 2 no", "A B 3 1 2 no", "A A 2 1 2 no"])},
    {"id": "r-row-up", "case": "edge", "covers": ["r-row-up"], "oracle": "r-row-up",
     "input": A(T(QLA, RROW), SUT("lvl"), SUT("aql")),
     "expected": SONUC(QLA, RROW, ["R Q 1250 0 1 no", "R P 800 0 1 no", "R R 2000 1 2 no", "R B 3 44 45 no",
                                   "Q R 2000 1 2 no", "Q Q 1250 0 1 no"])},
    {"id": "upper-right-up", "case": "edge", "covers": ["upper-right-up"], "oracle": "upper-right-up",
     "input": A(T(QA, SAGUST), SAB("II"), SUT("aql")),
     "expected": SONUC(QA, SAGUST, ["F E 13 21 22 no", "F E 13 30 31 no", "F E 13 44 45 no", "F D 8 44 45 no",
                                    "F B 3 44 45 no"])},
    {"id": "long-down-chain", "case": "edge", "covers": ["long-down-chain"], "oracle": "long-down-chain",
     "input": A(T(QLA, ZINCIR), SUT("lvl"), SUT("aql")),
     "expected": SONUC(QLA, ZINCIR, ["A Q 1250 0 1 yes", "A P 800 0 1 yes", "B Q 1250 0 1 yes"])},
    {"id": "equal-decimal-forms", "case": "edge", "covers": ["equal-decimal-forms", "lot-integer-valued"],
     "oracle": "equal-decimal-forms",
     "input": A(T(QA, BICIM), SAB("II"), SUT("aql")),
     "expected": SONUC(QA, BICIM, ["H H 50 1 2 no", "H H 50 1 2 no", "H Q 1250 0 1 yes", "H Q 1250 0 1 yes",
                                   "H H 50 10 11 no", "H B 3 44 45 no", "H G 32 0 1 no"])},
    {"id": "level-lowercase", "case": "invalid", "covers": ["exact-level-text"], "oracle": "sozlesme",
     "input": A(T(QL, [["Z1", "500", "II"], ["Z2", "500", "ii"]]), SUT("lvl"), SAB("1.0"))},
    {"id": "level-trailing-space", "case": "invalid", "covers": ["exact-level-text"], "oracle": "sozlesme",
     "input": A(T(Q1, [["Z1", "500"]]), SAB("II "), SAB("1.0"))},
    {"id": "reserved-accept", "case": "invalid", "covers": ["reserved-names"], "oracle": "sozlesme",
     "input": A(T(["lot", "qty", "accept"], [["Z1", "500", "ok"]]), SAB("II"), SAB("1.0"))},
    {"id": "reserved-code-letter-no-rows", "case": "invalid", "covers": ["reserved-names", "no-rows"],
     "oracle": "sozlesme", "input": A(T(["qty", "code_letter"], []), SAB("II"), SAB("1.0"))},
    # önkoşullar ve şema
    {"id": "lot-cell-empty", "case": "invalid", "oracle": "sozlesme",
     "input": A(T(Q1, [["Z1", "500"], ["Z2", ""]]), SAB("II"), SAB("1.0"))},
    {"id": "lot-cell-space", "case": "invalid", "oracle": "sozlesme",
     "input": A(T(Q1, [["Z1", " 500"]]), SAB("II"), SAB("1.0"))},
    {"id": "level-both-fields", "case": "invalid", "oracle": "sozlesme",
     "input": A(T(QL, [["Z1", "500", "II"]]), {"column": "lvl", "constant": "II"}, SAB("1.0"))},
    {"id": "aql-constant-number", "case": "invalid", "oracle": "sozlesme",
     "input": A(T(Q1, [["Z1", "500"]]), SAB("II"), {"constant": 2.5})},
    {"id": "same-column-twice", "case": "invalid", "oracle": "sozlesme",
     "input": A(T(Q1, [["Z1", "500"]]), SAB("II"), SUT("qty"))},
    {"id": "unknown-level-column", "case": "invalid", "oracle": "sozlesme",
     "input": A(T(Q1, [["Z1", "500"]]), SUT("lvl"), SAB("1.0"))},
    {"id": "missing-aql", "case": "invalid", "oracle": "sozlesme",
     "input": {"table": T(Q1, [["Z1", "500"]]), "lot_size_column": "qty", "level": SAB("II")}},
    {"id": "extra-field", "case": "invalid", "oracle": "sozlesme",
     "input": {**A(T(Q1, [["Z1", "500"]]), SAB("II"), SAB("1.0")), "severity": "normal"}},
]
