from fabrika.sema import SUTUN_ADI, TABLO, TABLO_SONUC

AD = "barthel-index"
SURUM = "0.1.0"
GOMULU = ["tablo.py"]
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Sum the ten Barthel index item scores (0-100 version) per row of the shared table and append the total "
            "and its fixed dependency level label as two new columns. Use it for activities of daily living tables.")
GOVDE = (
    "Her satırda Barthel indeksinin (0–100 sürümü) on madde puanını toplar ve toplam puanı ile bu toplamın "
    "bağımlılık düzeyi etiketini iki yeni sütun olarak en sona ekler. Kaynak: Mahoney ve Barthel (1965) indeksinin "
    "genel yapısı; düzeyler Shah ve arkadaşları (1989) sınıflamasına göre (atıflar bellekten, doğrulanmadı). Form "
    "metni kopyalanmamıştır; izinli puanlar ve sınırlar sayısal olgu olarak verilir. Bu beceri bir toplama ve kesim "
    "noktası sınıflamasıdır; tanı, bakım planı ya da klinik karar değildir. Yalnız 0–100 sürümü uygulanır; 0–20 "
    "sürümü, ince puanlı Shah sürümü ve kurum kesim noktaları kapsam dışıdır.\n\n"
    "Girdi: `table`, `item_columns`, `total_column`, `level_column`; dört alanın hepsi zorunludur, başka alan yoktur. "
    "`item_columns` tam olarak şu on anahtarı taşır: `feeding`, `bathing`, `grooming`, `dressing`, `bowels`, "
    "`bladder`, `toilet_use`, `transfers`, `mobility`, `stairs`; değerleri madde puanlarının bulunduğu sütun "
    "adlarıdır. Anahtar ve sütun sırası önemsizdir.\n\n"
    "- On madde sütunu tabloda vardır ve birbirinden farklıdır; `total_column` ve `level_column` tabloda yoktur ve "
    "birbirinden farklıdır. İstekteki on iki ad boş olamaz ve yalnız boşluktan (`str.isspace()`) oluşamaz. "
    "Eşleşme birebir dizgi eşitliğidir: harf duyarlı, kırpma ve Unicode normalleştirmesi yok.\n"
    "- İzinli puanlar 0'dan maddenin en yüksek puanına kadar 5'in katlarıdır. En yüksek puan: `bathing` ve "
    "`grooming` 5; `feeding`, `dressing`, `bowels`, `bladder`, `toilet_use`, `stairs` 10; `transfers` ve "
    "`mobility` 15. Madde hücresi tam olarak izinli puanın baştaki sıfırsız ondalık yazımıdır (`0`, `5`, `10`, "
    "`15`); ondalık, baştaki sıfır, işaret, boşluk, boş metin ya da başka rakam yazımı geçersizdir.\n"
    "- Toplam on puanın tam sayı toplamıdır (0–100, 5'in katı), başında sıfır olmayan tam sayı metni olarak "
    "yazılır. Düzey: 0–20 `total`, 21–60 `severe`, 61–90 `moderate`, 91–99 `slight`, 100 `independent`.\n"
    "- Sütunlar: girdi sütunları aynı sırayla, sonra `total_column`, sonra `level_column`. Satırlar girdi "
    "sırasıyla; girdi hücreleri değişmez. Adı geçmeyen sütunların hücreleri denetlenmez. Aynı hasta kodu "
    "birden çok satırda olabilir. Satırsız tablo: iki sütun adı eklenir, `rows` boş; ad kuralları yine "
    "doğrulanır.\n\n"
    "Kurala uymayan tek bir hücre ya da alan bütün girdiyi INVALID_INPUT yapar ve kısmi sonuç yazılmaz.")
ANAHTARLAR = ["feeding", "bathing", "grooming", "dressing", "bowels", "bladder", "toilet_use", "transfers",
              "mobility", "stairs"]
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False,
    "required": ["table", "item_columns", "total_column", "level_column"],
    "description": "Puan tablosu, on Barthel maddesinin sütun adları, toplam ve düzey için iki yeni sütun adı.",
    "properties": {
        "table": TABLO,
        "item_columns": {"type": "object", "additionalProperties": False, "required": ANAHTARLAR,
                         "properties": {k: SUTUN_ADI for k in ANAHTARLAR}},
        "total_column": SUTUN_ADI, "level_column": SUTUN_ADI,
    },
}
SONUC_SEMASI = TABLO_SONUC
BOLUMLER = ["key-named-columns", "key-order", "mixed-levels"]
SINIRLAR = ["cell-format", "distinct-names", "item-keys", "item-max-scores", "level-bounds", "multiples-of-five",
            "name-rules", "no-rows"]
UCLAR = ["all-zero-row", "case-sensitive-names", "duplicate-patients", "new-name-case", "unchecked-columns",
         "unreferenced-whitespace-column"]
KAPSAM = {
    "mixed-levels": "Madde sütunları tabloda karışık sırada; toplamlar 10, 35, 70, 80, 95, 100 ve beş düzeyin hepsi.",
    "key-order": "Madde sütunları anahtar sırasında, `item_columns` nesnesi ters anahtar sırasında; ek `servis` ve "
                 "`not` sütunları denetlenmez.",
    "key-named-columns": "Tablo sütunları madde anahtarlarıyla aynı adlı (`feeding` → `feeding`); kimlik sütunu en "
                         "sonda.",
    "item-max-scores": "Her madde en yüksek puanında geçerli (5, 10, 15; hepsi en yüksekte 100); bir üst 5'in katı "
                       "(`bathing`/`grooming` `10`, `stairs` `15`, `transfers` `20`) INVALID_INPUT.",
    "multiples-of-five": "Her maddede `5` ve 15'lik maddelerde `10` geçerli; `7` ve 0–20 sürümü puanları (`1`, `2`, "
                         "`3`) INVALID_INPUT.",
    "level-bounds": "Ulaşılabilen sınır toplamları 0, 20 → `total`; 25, 60 → `severe`; 65, 90 → `moderate`; 95 → "
                    "`slight`; 100 → `independent`.",
    "cell-format": "Yalnız `0`, `5`, `10`, `15` yazımları; `05`, `+5`, `-0`, ` 5`, `` (boş), `5.0`, tam genişlikli "
                   "`１５` ve JSON sayısı INVALID_INPUT.",
    "item-keys": "`item_columns` tam on anahtar, sırası önemsiz; `stairs` eksik ya da fazladan `walking` anahtarı "
                 "INVALID_INPUT.",
    "name-rules": "Baştaki/sondaki boşluklu (` yemek`, `toplam `), `-` ve sıfır genişlikli boşluk (U+200B, "
                  "`isspace` yanlış) adlar geçerli; yalnız boşluk (` `, U+3000) ad INVALID_INPUT.",
    "distinct-names": "Yalnız harf büyüklüğüyle ayrılan yeni ad geçerli; iki madde aynı sütun, `total_column` = "
                      "`level_column`, `total_column` tabloda var INVALID_INPUT.",
    "no-rows": "Satırsız tablo: iki sütun adı eklenir, `rows` boş; tabloda olmayan madde sütunu satırsızken de "
               "INVALID_INPUT.",
    "all-zero-row": "Bütün madde puanları `0` olan satır 0–100 sürümü olarak okunur: `0`, `total`.",
    "case-sensitive-names": "Tabloda hem `Yemek` hem `yemek` var; `yemek` madde sütunudur, `Yemek` hücreleri (`x`, "
                            "`7`) denetlenmez; `yemek ` (sondaki boşluk) tabloda yok, INVALID_INPUT.",
    "duplicate-patients": "Aynı hasta kodu üç satırda (ikisi birebir aynı); her satır bağımsız hesaplanır.",
    "new-name-case": "`total_column` `Hasta`, `level_column` `BANYO`; tabloda `hasta` ve `banyo` var, adlar farklı.",
    "unchecked-columns": "Adı geçmeyen sütunlarda boş metin, `abc`, `1`, `-0`, `10.0`, ` ` kabul ve değişmeden "
                         "geçer; aynı sütunda `null` INVALID_INPUT.",
    "unreferenced-whitespace-column": "Tabloda adı ` ` (tek boşluk) olan, hiçbir alanın göstermediği sütun geçerli; "
                                      "ad kuralı yalnız istekteki on iki ada uygulanır.",
}
ORNEK_GECERLI = "mixed-levels"
ORNEK_GECERSIZ = "bathing-over-max"
OGRETI = ("Barthel toplamı on madde puanının düz tam sayı toplamıdır; puanlar 5'in katlarıdır ve her maddenin kendi "
          "üst sınırı vardır (5, 10 ya da 15), on üst sınırın toplamı 100'dür. Düzey toplamdan sabit kapalı "
          "aralıklarla okunur: 20'ye kadar total, 60'a kadar severe, 90'a kadar moderate, 95 slight, 100 "
          "independent. Tek bir izinsiz puan yazımı bütün tabloyu reddeder.")
KAYNAK = ("Barthel indeksi genel yapısı: Mahoney FI, Barthel DW (1965), Maryland State Medical Journal; düzey "
          "sınırları Shah S, Vanclay F, Cooper B (1989), Journal of Clinical Epidemiology (atıflar sözleşmedeki "
          "gibi, bellekten, doğrulanmadı). Form metni ve madde tanımları kopyalanmadı; izinli puanlar ve sınırlar "
          "sözleşmedeki sayısal tablodur. Beklenen toplamlar beceri koşusundan önce elle, satır satır toplanarak "
          "bulundu; ayrıca yalnız aritmetik denetimi için ayrı küçük bir kesin toplama betiğiyle karşılaştırıldı "
          "(beceri kodu değil). Ortak `fabrika/tablo.py` gömülü.")

BEKLENEN_MD = """# Önceden belirlenmiş beklenen sonuçlar

Elle hesaplandı: her satırda on madde puanı toplandı, toplam düzey tablosuna yerleştirildi (0–20 `total`,
21–60 `severe`, 61–90 `moderate`, 91–99 `slight`, 100 `independent`). Puanlar aşağıda anahtar sırasıyla
yazılır: feeding, bathing, grooming, dressing, bowels, bladder, toilet_use, transfers, mobility, stairs.
Aksi belirtilmedikçe sütunlar hasta, yemek, banyo, bakim, giyinme, bagirsak, mesane, tuvalet, transfer,
hareket, merdiven; yeni sütunlar barthel_toplam, bagimlilik.

Notlar (sözleşmenin kendisi ya da vektörlere yazılamayan noktalar):
- Girdide tam sayı alanı yoktur; JSON `2.0` yazımı sorunu bu beceride doğmaz.
- İstekte yinelenen anahtar `INVALID_JSON`'dır (çağrı sözleşmesi); vectors.json nesne olduğu için bu durum
  vektörle yazılamaz, burada sınanmadı.
- Ortak tablonun `rows` alanına satır sayısı sınırı konmadı; satırsız tablo geçerlidir.
- Yalnız boşluk ad kuralı istekteki on iki ada uygulanır; tablodaki gösterilmeyen ` ` adlı sütun geçerlidir.
- U+200B (sıfır genişlikli boşluk) için Python `str.isspace()` yanlıştır; bu ad geçerli sayıldı. U+3000
  (ideografik boşluk) için doğrudur; o ad geçersizdir.

## mixed-levels
Sütun sırası kod, merdiven, yemek, hareket, banyo, transfer, bakim, tuvalet, giyinme, mesane, bagirsak.
K-11: 10, 0, 5, 5, 10, 10, 5, 10, 10, 5 → 70 → `moderate`.
K-12: 5, 0, 0, 5, 10, 5, 0, 5, 5, 0 → 35 → `severe`.
K-13: 0, 0, 0, 0, 5, 0, 0, 5, 0, 0 → 10 → `total`.
K-14: 10, 5, 5, 10, 10, 10, 10, 15, 15, 5 → 95 → `slight`.
K-15: 10, 5, 5, 10, 10, 10, 10, 15, 15, 10 → 100 → `independent`.
K-16: 10, 0, 5, 10, 10, 10, 5, 15, 10, 5 → 80 → `moderate`.
Yeni sütunlar toplam, duzey en sonda.

## key-order
Sütunlar no, anahtar sırasında on madde, servis, not; `item_columns` ters anahtar sırasıyla yazıldı; yeni sütunlar
puan, duzey.
A-1: 10, 5, 5, 10, 10, 10, 10, 10, 10, 0 → 80 → `moderate`.
A-2: 0, 0, 0, 5, 10, 10, 5, 10, 5, 0 → 45 → `severe`.
A-3: 5, 0, 0, 0, 0, 0, 0, 0, 0, 0 → 5 → `total`.
servis (`Dahiliye`, boş) ve not (boş, `?`, `10.0`) denetlenmez.

## key-named-columns
Sütunlar feeding … stairs (anahtar adlarıyla), sonra id; yeni sütunlar total, level.
B7: 10, 5, 5, 10, 10, 10, 10, 15, 5, 5 → 85 → `moderate`. B8: 5, 0, 5, 5, 10, 10, 5, 10, 0, 0 → 50 → `severe`.

## item-max-scores
M-1: hepsi en yüksekte 10+5+5+10+10+10+10+15+15+10 → 100 → `independent`.
M-2: yalnız transfers 15 → 15 → `total`. M-3: yalnız mobility 15 → 15 → `total`.
M-4: yalnız bathing 5 ve grooming 5 → 10 → `total`.
M-5: 10'luk altı madde (feeding, dressing, bowels, bladder, toilet_use, stairs) 10 → 60 → `severe`.
Dış: bathing `10`, grooming `10`, stairs `15`, transfers `20` → INVALID_INPUT.

## multiples-of-five
F-1: on maddenin hepsi 5 → 50 → `severe`. F-2: transfers 10, mobility 10, diğerleri 0 → 20 → `total`.
Dış: feeding `7`; 0–20 sürümüyle puanlanmış satır 2, 1, 1, 2, 2, 2, 2, 3, 3, 2 → INVALID_INPUT.

## level-bounds
L-0: hepsi 0 → 0 → `total`.
L-20: grooming 5, transfers 15 → 20 → `total`.
L-25: feeding 10, transfers 15 → 25 → `severe`.
L-60: feeding 10, bowels 10, bladder 10, transfers 15, mobility 15 → 60 → `severe`.
L-65: L-60'a bathing 5 → 65 → `moderate`.
L-90: hepsi en yüksekte, yalnız transfers 5 → 100 − 10 = 90 → `moderate`.
L-95: hepsi en yüksekte, yalnız mobility 10 → 100 − 5 = 95 → `slight`.
L-100: hepsi en yüksekte → 100 → `independent`.

## no-rows
rows [] → sütunlar + toplam, seviye; rows []. Dış: satırsızken feeding `Yemek` (tabloda yok) → INVALID_INPUT.

## name-rules
Sütunlar hasta, ` yemek` (baştaki boşluk), U+200B, bakim, giyinme, bagirsak, mesane, tuvalet, transfer, hareket,
merdiven; feeding ` yemek`, bathing U+200B; yeni adlar `toplam ` (sondaki boşluk) ve `-`.
N-1: 10, 5, 0, 0, 10, 10, 0, 5, 0, 0 → 40 → `severe`.
Dış: total_column ` `; stairs U+3000 adlı (tabloda var) sütunu gösteriyor → INVALID_INPUT.

## distinct-names
Geçerli taraf new-name-case vektöründe. Dış: mobility `transfer` (transfers ile aynı sütun); total_column =
level_column = `sonuc`; total_column `hasta` (tabloda var) → INVALID_INPUT.

## cell-format
Geçerli yazımlar `0`, `5`, `10`, `15` (item-max-scores). Dış: grooming `05`, feeding `+5`, bathing `-0`,
dressing ` 5`, stairs boş metin, bowels `5.0`, transfers tam genişlikli `１５`, bladder JSON sayısı 10 →
INVALID_INPUT.

## item-keys
key-order vektöründe on anahtar ters sırada geçerli. Dış: `stairs` anahtarı yok; on anahtara ek `walking` →
INVALID_INPUT.

## all-zero-row
level-bounds L-0 satırı: on madde `0` → `0`, `total` (0–20 sürümü olarak yorumlanmaz).

## case-sensitive-names
Sütunlar hasta, Yemek, yemek, banyo … merdiven; feeding `yemek`.
C-1: Yemek `x`; 10, 5, 5, 10, 10, 10, 10, 15, 15, 10 → 100 → `independent`.
C-2: Yemek `7`; yalnız transfers 5 → 5 → `total`. `Yemek` hücreleri denetlenmez.
Dış: feeding `yemek ` (sondaki boşluk; tabloda yalnız `yemek`) → INVALID_INPUT.

## duplicate-patients
D-1: hepsi en yüksekte → 100 → `independent`. D-1: stairs 0 → 90 → `moderate`. D-1: hepsi en yüksekte → 100 →
`independent`. Yineleme denetlenmez, satırlar ayrı.

## new-name-case
total_column `Hasta`, level_column `BANYO` (tabloda `hasta`, `banyo`). E-1: 10, 0, 0, 5, 10, 10, 5, 10, 5, 0 → 55
→ `severe`.

## unchecked-columns
Sütunlar not, hasta, on madde, tarih.
U-1: not boş, tarih `abc`; 5, 0, 5, 5, 5, 10, 5, 10, 5, 0 → 50 → `severe`.
U-2: not `10.0`, tarih `-0`; hepsi en yüksekte → 100 → `independent`.
U-3: not ` `, tarih `1`; yalnız bladder 5 → 5 → `total`.
Dış: not sütununda `null` → INVALID_INPUT (bütün hücreler metin).

## unreferenced-whitespace-column
Sütunlar hasta, ` `, on madde. W-1: ` ` hücresi boş; 10, 5, 5, 10, 10, 10, 10, 15, 10, 10 → 95 → `slight`.
W-2: ` ` hücresi ` `; yalnız mobility 5 → 5 → `total`.
"""

T = lambda sutunlar, satirlar: {"columns": sutunlar, "rows": satirlar}  # noqa: E731
TR = ["yemek", "banyo", "bakim", "giyinme", "bagirsak", "mesane", "tuvalet", "transfer", "hareket", "merdiven"]
ESLEME = dict(zip(ANAHTARLAR, TR))
EN_YUKSEK = [10, 5, 5, 10, 10, 10, 10, 15, 15, 10]
SUTUN = ["hasta"] + TR
YENI = ["barthel_toplam", "bagimlilik"]


def P(puanlar):
    return [str(p) for p in puanlar]


def B(satirlar, sutunlar=SUTUN, esleme=None, toplam="barthel_toplam", duzey="bagimlilik"):
    return {"table": T(sutunlar, satirlar), "item_columns": dict(ESLEME if esleme is None else esleme),
            "total_column": toplam, "level_column": duzey}


def SONUC(satirlar, sutunlar=SUTUN, yeni=YENI):
    return {"table": T(sutunlar + yeni, satirlar)}


def ESL(**degisen):
    e = dict(ESLEME)
    e.update(degisen)
    return e


def DEGIS(puanlar, **degisen):
    """Varsayılan sütun düzeninde bir satırın tek hücresini değiştirir (geçersiz vektörler için)."""
    satir = ["Z-1"] + P(puanlar)
    for anahtar, deger in degisen.items():
        satir[1 + ANAHTARLAR.index(anahtar)] = deger
    return satir


MAKS = list(EN_YUKSEK)
TABAN = [10, 5, 5, 5, 10, 10, 5, 10, 10, 5]

# mixed-levels: tablo sırası kod, merdiven, yemek, hareket, banyo, transfer, bakim, tuvalet, giyinme, mesane, bagirsak
KARISIK_SUTUN = ["kod", "merdiven", "yemek", "hareket", "banyo", "transfer", "bakim", "tuvalet", "giyinme", "mesane",
                 "bagirsak"]
KARISIK = [  # kod, merdiven, yemek, hareket, banyo, transfer, bakim, tuvalet, giyinme, mesane, bagirsak
    ["K-11", "5", "10", "10", "0", "10", "5", "5", "5", "10", "10"],
    ["K-12", "0", "5", "5", "0", "5", "0", "0", "5", "5", "10"],
    ["K-13", "0", "0", "0", "0", "5", "0", "0", "0", "0", "5"],
    ["K-14", "5", "10", "15", "5", "15", "5", "10", "10", "10", "10"],
    ["K-15", "10", "10", "15", "5", "15", "5", "10", "10", "10", "10"],
    ["K-16", "5", "10", "10", "0", "15", "5", "5", "10", "10", "10"],
]
KARISIK_SONUC = [["70", "moderate"], ["35", "severe"], ["10", "total"], ["95", "slight"], ["100", "independent"],
                 ["80", "moderate"]]

SIRALI_SUTUN = ["no"] + TR + ["servis", "not"]
SIRALI = [["A-1"] + P([10, 5, 5, 10, 10, 10, 10, 10, 10, 0]) + ["Dahiliye", ""],
          ["A-2"] + P([0, 0, 0, 5, 10, 10, 5, 10, 5, 0]) + ["", "?"],
          ["A-3"] + P([5, 0, 0, 0, 0, 0, 0, 0, 0, 0]) + ["Dahiliye", "10.0"]]
TERS = {k: ESLEME[k] for k in reversed(ANAHTARLAR)}

ANAHTAR_SUTUN = ANAHTARLAR + ["id"]
ANAHTAR_SATIR = [P([10, 5, 5, 10, 10, 10, 10, 15, 5, 5]) + ["B7"], P([5, 0, 5, 5, 10, 10, 5, 10, 0, 0]) + ["B8"]]

UST = [["M-1"] + P(MAKS), ["M-2"] + P([0, 0, 0, 0, 0, 0, 0, 15, 0, 0]), ["M-3"] + P([0, 0, 0, 0, 0, 0, 0, 0, 15, 0]),
       ["M-4"] + P([0, 5, 5, 0, 0, 0, 0, 0, 0, 0]), ["M-5"] + P([10, 0, 0, 10, 10, 10, 10, 0, 0, 10])]
BES = [["F-1"] + P([5] * 10), ["F-2"] + P([0, 0, 0, 0, 0, 0, 0, 10, 10, 0])]
SINIR = [["L-0"] + P([0] * 10), ["L-20"] + P([0, 0, 5, 0, 0, 0, 0, 15, 0, 0]),
         ["L-25"] + P([10, 0, 0, 0, 0, 0, 0, 15, 0, 0]), ["L-60"] + P([10, 0, 0, 0, 10, 10, 0, 15, 15, 0]),
         ["L-65"] + P([10, 5, 0, 0, 10, 10, 0, 15, 15, 0]), ["L-90"] + P([10, 5, 5, 10, 10, 10, 10, 5, 15, 10]),
         ["L-95"] + P([10, 5, 5, 10, 10, 10, 10, 15, 10, 10]), ["L-100"] + P(MAKS)]

ZWSP = "\u200b"
AD_SUTUN = ["hasta", " yemek", ZWSP] + TR[2:]
AD_SATIR = [["N-1"] + P([10, 5, 0, 0, 10, 10, 0, 5, 0, 0])]

HARF_SUTUN = ["hasta", "Yemek"] + TR
HARF = [["C-1", "x"] + P(MAKS), ["C-2", "7"] + P([0, 0, 0, 0, 0, 0, 0, 5, 0, 0])]
YINELENEN = [["D-1"] + P(MAKS), ["D-1"] + P([10, 5, 5, 10, 10, 10, 10, 15, 15, 0]), ["D-1"] + P(MAKS)]
YENI_AD = [["E-1"] + P([10, 0, 0, 5, 10, 10, 5, 10, 5, 0])]
DENETSIZ_SUTUN = ["not", "hasta"] + TR + ["tarih"]
DENETSIZ = [["", "U-1"] + P([5, 0, 5, 5, 5, 10, 5, 10, 5, 0]) + ["abc"],
            ["10.0", "U-2"] + P(MAKS) + ["-0"],
            [" ", "U-3"] + P([0, 0, 0, 0, 0, 5, 0, 0, 0, 0]) + ["1"]]
BOSLUK_SUTUN = ["hasta", " "] + TR
BOSLUK = [["W-1", ""] + P([10, 5, 5, 10, 10, 10, 10, 15, 10, 10]), ["W-2", " "] + P([0, 0, 0, 0, 0, 0, 0, 0, 5, 0])]


def EK(satirlar, sonuclar):
    return [s + list(r) for s, r in zip(satirlar, sonuclar)]


def GEC(**degisen):
    return B([DEGIS(TABAN, **degisen)])


VEKTORLER = [
    # bölümler
    {"id": "mixed-levels", "case": "typical", "covers": ["mixed-levels"], "oracle": "mixed-levels",
     "input": B(KARISIK, KARISIK_SUTUN, toplam="toplam", duzey="duzey"),
     "expected": SONUC(EK(KARISIK, KARISIK_SONUC), KARISIK_SUTUN, ["toplam", "duzey"])},
    {"id": "key-order", "case": "typical", "covers": ["item-keys", "key-order", "unchecked-columns"],
     "oracle": "key-order", "input": B(SIRALI, SIRALI_SUTUN, TERS, "puan", "duzey"),
     "expected": SONUC(EK(SIRALI, [["80", "moderate"], ["45", "severe"], ["5", "total"]]), SIRALI_SUTUN,
                       ["puan", "duzey"])},
    {"id": "key-named-columns", "case": "typical", "covers": ["key-named-columns"], "oracle": "key-named-columns",
     "input": B(ANAHTAR_SATIR, ANAHTAR_SUTUN, {k: k for k in ANAHTARLAR}, "total", "level"),
     "expected": SONUC(EK(ANAHTAR_SATIR, [["85", "moderate"], ["50", "severe"]]), ANAHTAR_SUTUN,
                       ["total", "level"])},
    # sınırlar: en yüksek puan
    {"id": "item-max-scores", "case": "boundary", "covers": ["cell-format", "item-max-scores"],
     "oracle": "item-max-scores", "input": B(UST),
     "expected": SONUC(EK(UST, [["100", "independent"], ["15", "total"], ["15", "total"], ["10", "total"],
                                ["60", "severe"]]))},
    {"id": "bathing-over-max", "case": "invalid", "covers": ["item-max-scores"], "oracle": "sozlesme",
     "input": GEC(bathing="10")},
    {"id": "grooming-over-max", "case": "invalid", "covers": ["item-max-scores"], "oracle": "sozlesme",
     "input": GEC(grooming="10")},
    {"id": "stairs-over-max", "case": "invalid", "covers": ["item-max-scores"], "oracle": "sozlesme",
     "input": GEC(stairs="15")},
    {"id": "transfers-over-max", "case": "invalid", "covers": ["item-max-scores"], "oracle": "sozlesme",
     "input": GEC(transfers="20")},
    # sınırlar: 5'in katları
    {"id": "multiples-of-five", "case": "boundary", "covers": ["multiples-of-five"], "oracle": "multiples-of-five",
     "input": B(BES), "expected": SONUC(EK(BES, [["50", "severe"], ["20", "total"]]))},
    {"id": "not-multiple-of-five", "case": "invalid", "covers": ["multiples-of-five"], "oracle": "sozlesme",
     "input": GEC(feeding="7")},
    {"id": "zero-twenty-row", "case": "invalid", "covers": ["multiples-of-five"], "oracle": "sozlesme",
     "input": B([["Y-1"] + P([2, 1, 1, 2, 2, 2, 2, 3, 3, 2])])},
    # sınırlar: düzey
    {"id": "level-bounds", "case": "boundary", "covers": ["all-zero-row", "level-bounds"], "oracle": "level-bounds",
     "input": B(SINIR),
     "expected": SONUC(EK(SINIR, [["0", "total"], ["20", "total"], ["25", "severe"], ["60", "severe"],
                                  ["65", "moderate"], ["90", "moderate"], ["95", "slight"],
                                  ["100", "independent"]]))},
    # sınırlar: satırsız
    {"id": "no-rows", "case": "boundary", "covers": ["no-rows"], "oracle": "no-rows",
     "input": B([], toplam="toplam", duzey="seviye"), "expected": SONUC([], yeni=["toplam", "seviye"])},
    {"id": "no-rows-missing-item-column", "case": "invalid", "covers": ["case-sensitive-names", "no-rows"],
     "oracle": "sozlesme", "input": B([], esleme=ESL(feeding="Yemek"))},
    # sınırlar: ad kuralları
    {"id": "name-rules", "case": "boundary", "covers": ["name-rules"], "oracle": "name-rules",
     "input": B(AD_SATIR, AD_SUTUN, ESL(feeding=" yemek", bathing=ZWSP), "toplam ", "-"),
     "expected": SONUC(EK(AD_SATIR, [["40", "severe"]]), AD_SUTUN, ["toplam ", "-"])},
    {"id": "total-whitespace-name", "case": "invalid", "covers": ["name-rules"], "oracle": "sozlesme",
     "input": B([DEGIS(TABAN)], toplam=" ")},
    {"id": "item-ideographic-space-name", "case": "invalid", "covers": ["name-rules"], "oracle": "sozlesme",
     "input": B([DEGIS(TABAN)], SUTUN[:10] + ["\u3000"], ESL(stairs="\u3000"))},
    # sınırlar: farklı adlar
    {"id": "two-items-one-column", "case": "invalid", "covers": ["distinct-names"], "oracle": "sozlesme",
     "input": B([DEGIS(TABAN)], esleme=ESL(mobility="transfer"))},
    {"id": "total-equals-level", "case": "invalid", "covers": ["distinct-names"], "oracle": "sozlesme",
     "input": B([DEGIS(TABAN)], toplam="sonuc", duzey="sonuc")},
    {"id": "total-column-exists", "case": "invalid", "covers": ["distinct-names"], "oracle": "sozlesme",
     "input": B([DEGIS(TABAN)], toplam="hasta")},
    # sınırlar: hücre yazımı
    {"id": "cell-leading-zero", "case": "invalid", "covers": ["cell-format"], "oracle": "sozlesme",
     "input": GEC(grooming="05")},
    {"id": "cell-plus-sign", "case": "invalid", "covers": ["cell-format"], "oracle": "sozlesme",
     "input": GEC(feeding="+5")},
    {"id": "cell-negative-zero", "case": "invalid", "covers": ["cell-format"], "oracle": "sozlesme",
     "input": GEC(bathing="-0")},
    {"id": "cell-leading-space", "case": "invalid", "covers": ["cell-format"], "oracle": "sozlesme",
     "input": GEC(dressing=" 5")},
    {"id": "cell-empty", "case": "invalid", "covers": ["cell-format"], "oracle": "sozlesme",
     "input": GEC(stairs="")},
    {"id": "cell-decimal-point", "case": "invalid", "covers": ["cell-format"], "oracle": "sozlesme",
     "input": GEC(bowels="5.0")},
    {"id": "cell-fullwidth-digits", "case": "invalid", "covers": ["cell-format"], "oracle": "sozlesme",
     "input": GEC(transfers="\uff11\uff15")},
    {"id": "cell-json-number", "case": "invalid", "covers": ["cell-format"], "oracle": "sozlesme",
     "input": B([DEGIS(TABAN)[:6] + [10] + DEGIS(TABAN)[7:]])},
    # sınırlar: anahtarlar
    {"id": "item-key-missing", "case": "invalid", "covers": ["item-keys"], "oracle": "sozlesme",
     "input": B([DEGIS(TABAN)], esleme={k: v for k, v in ESLEME.items() if k != "stairs"})},
    {"id": "item-key-extra", "case": "invalid", "covers": ["item-keys"], "oracle": "sozlesme",
     "input": B([DEGIS(TABAN)], esleme=ESL(walking="hareket"))},
    # uçlar
    {"id": "case-sensitive-names", "case": "edge", "covers": ["case-sensitive-names"],
     "oracle": "case-sensitive-names", "input": B(HARF, HARF_SUTUN),
     "expected": SONUC(EK(HARF, [["100", "independent"], ["5", "total"]]), HARF_SUTUN)},
    {"id": "item-name-trailing-space", "case": "invalid", "covers": ["case-sensitive-names"], "oracle": "sozlesme",
     "input": B([DEGIS(TABAN)], esleme=ESL(feeding="yemek "))},
    {"id": "duplicate-patients", "case": "edge", "covers": ["duplicate-patients"], "oracle": "duplicate-patients",
     "input": B(YINELENEN),
     "expected": SONUC(EK(YINELENEN, [["100", "independent"], ["90", "moderate"], ["100", "independent"]]))},
    {"id": "new-name-case", "case": "edge", "covers": ["distinct-names", "new-name-case"], "oracle": "new-name-case",
     "input": B(YENI_AD, toplam="Hasta", duzey="BANYO"),
     "expected": SONUC(EK(YENI_AD, [["55", "severe"]]), yeni=["Hasta", "BANYO"])},
    {"id": "unchecked-columns", "case": "edge", "covers": ["unchecked-columns"], "oracle": "unchecked-columns",
     "input": B(DENETSIZ, DENETSIZ_SUTUN),
     "expected": SONUC(EK(DENETSIZ, [["50", "severe"], ["100", "independent"], ["5", "total"]]), DENETSIZ_SUTUN)},
    {"id": "unchecked-column-null", "case": "invalid", "covers": ["unchecked-columns"], "oracle": "sozlesme",
     "input": B([[None, "U-9"] + P(TABAN) + ["abc"]], DENETSIZ_SUTUN)},
    {"id": "unreferenced-whitespace-column", "case": "edge", "covers": ["unreferenced-whitespace-column"],
     "oracle": "unreferenced-whitespace-column", "input": B(BOSLUK, BOSLUK_SUTUN),
     "expected": SONUC(EK(BOSLUK, [["95", "slight"], ["5", "total"]]), BOSLUK_SUTUN)},
    # şema
    {"id": "extra-top-field", "case": "invalid", "oracle": "sozlesme",
     "input": {**B([DEGIS(TABAN)]), "version": "0-100"}},
    {"id": "missing-level-column", "case": "invalid", "oracle": "sozlesme",
     "input": {k: v for k, v in B([DEGIS(TABAN)]).items() if k != "level_column"}},
]
