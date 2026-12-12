from fabrika.sema import ONDALIK, SUTUN_ADI, TABLO, TABLO_SONUC

AD = "clp-mixture-classify"
SURUM = "0.1.0"
GOMULU = ["tablo.py"]
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Classify each mixture for skin corrosion/irritation with the CLP Annex I Table 3.2.3 additivity rule "
            "(1 percent cut-off, weight 10) and report the sums. A calculation aid, not a binding classification.")
GOVDE = (
    "Bileşen derişimleri ve bileşenlerin deri aşındırma/tahriş sınıflarından, toplama yöntemiyle karışım başına "
    "deri aşındırma/tahriş sınıfını hesaplar. Kaynak: 1272/2008 (AT) Tüzüğü (CLP), Ek I, 3.2.3.3 ve Tablo 3.2.3.\n\n"
    "**Uyarı: bu beceri bir hesap yardımcısıdır; CLP Madde 9 ve Ek I'e göre resmî sınıflandırmanın, güvenlik bilgi "
    "formunun ya da etiket kararının yerine geçmez.** Kapsam dışı: karışımın test verisi, köprüleme, pH, Tablo 3.2.4 "
    "bileşenleri, özel derişim sınırları, 1A/1B/1C alt kategorisine ayırma, göz ve öbür zararlılık sınıfları.\n\n"
    "Girdi: `table`, `mixture_column`, `concentration_column`, `class_column` (üçü birbirinden farklı) ve "
    "`apply_cutoff` (JSON mantıksal değeri, satır olmasa da doğrulanır); başka alan yoktur.\n\n"
    "- Bir satır = bir karışımdaki bir bileşen; satırlar birleştirilmez, kesme satır başına uygulanır. Karışım "
    "hücresi boş olmayan metin, birebir dizgi eşitliği (`K1`, `k1`, `K1 ` ayrı; `\" \"` geçerli).\n"
    "- Derişim ondalık metin (`^-?[0-9]{1,32}(\\.[0-9]{1,8})?$`), 0 ≤ c ≤ 100, yüzde. Karışım başına bütün "
    "satırların derişim toplamı (sınıfsız ve kesme altındakiler dahil) ≤ 100.\n"
    "- Sınıf hücresi tam olarak `Skin Corr. 1`, `Skin Corr. 1A`, `Skin Corr. 1B`, `Skin Corr. 1C`, `Skin Irrit. 2` "
    "ya da `\"\"` (sınıf yok).\n"
    "- `apply_cutoff` true ise yalnız c ≥ 1 satırlar toplamaya girer, false ise hepsi. S1 = aşındırıcı (1, 1A, 1B, "
    "1C) derişim toplamı, S2 = `Skin Irrit. 2` toplamı, W = 10 × S1 + S2. Karar: S1 ≥ 5 → `Skin Corr. 1`, `H314`; "
    "değilse W ≥ 10 → `Skin Irrit. 2`, `H315`; değilse `not classified`, `-`. Kesin hesap, yuvarlama yok; S1, S2, "
    "W en kısa biçimde yazılır (sondaki sıfırlar ve boş nokta atılır, `-0` yazılmaz).\n"
    "- Çıkış sütunları: `mixture_column` (girdideki adıyla), `sum_skin_corr_1`, `sum_skin_irrit_2`, "
    "`weighted_sum`, `classification`, `hazard_statement`; karışımlar ilk görüldükleri sırayla. `mixture_column` "
    "bu beş sabit addan biriyse girdi geçersizdir. Satırsız tablo: altı sütunlu satırsız sonuç.\n\n"
    "Önkoşullar: her satır başlık genişliğindedir; adı geçen sütunlar tabloda vardır; adı geçmeyen sütunlar "
    "denetlenmez ve çıkışa taşınmaz. Adı geçen sütunlarda kurala uymayan tek bir hücre bütün girdiyi INVALID_INPUT "
    "yapar.")
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False,
    "required": ["table", "mixture_column", "concentration_column", "class_column", "apply_cutoff"],
    "description": "Bileşen tablosu, karışım, derişim (yüzde) ve sınıf sütunlarının adları, %1 kesme seçimi.",
    "properties": {
        "table": TABLO, "mixture_column": SUTUN_ADI, "concentration_column": SUTUN_ADI, "class_column": SUTUN_ADI,
        "apply_cutoff": {"type": "boolean"},
    },
}
SONUC_SEMASI = TABLO_SONUC
BOLUMLER = ["cutoff-applied", "cutoff-not-applied"]
SINIRLAR = ["concentration-range", "corr-threshold", "cutoff-one-percent", "fraction-digits-max",
            "irrit-threshold", "mixture-total", "no-rows"]
UCLAR = ["exact-equality", "first-seen-order", "fixed-names-elsewhere", "row-not-merged", "shortest-form",
         "subcategories-summed"]
KAPSAM = {
    "cutoff-applied": "`apply_cutoff` true: %1'in altındaki satırlar toplamaya girmez (sözleşme Örnek 1).",
    "cutoff-not-applied": "`apply_cutoff` false: bütün satırlar girer; kesme kalkınca sınıf değişir (Örnek 2).",
    "corr-threshold": "S1 = 5 `Skin Corr. 1`; S1 = 4.99999999 `Skin Irrit. 2` (W 49.9999999); 4.99999999 + "
                      "0.00000001 kesin 5.",
    "irrit-threshold": "W = 10 `Skin Irrit. 2` (S2 10, S1 1, 0.5 × 10 + 5); W = 9.99999999 `not classified`.",
    "cutoff-one-percent": "Kesme açıkken c = 1 girer, c = 0.99999999 girmez; aynı tablo kesme kapalıyken.",
    "concentration-range": "`0`, `-0`, `100` geçerli; `100.00000001` ve `-0.00000001` INVALID_INPUT.",
    "mixture-total": "Karışım toplamı tam 100 geçerli (kesme altındaki satır dahil); 100.00000001 INVALID_INPUT, "
                     "satırlar dağınık olsa da.",
    "no-rows": "Satırsız tablo: altı sütun, `rows` boş; `apply_cutoff` ve sütun varlığı yine denetlenir.",
    "fraction-digits-max": "8 kesir basamaklı derişim kesin toplanır; 9 basamak INVALID_INPUT.",
    "subcategories-summed": "`Skin Corr. 1`, `1A`, `1B`, `1C` S1'de birlikte toplanır; çıkış alt kategori vermez.",
    "exact-equality": "`K1`, `k1`, `K1 ` ve `\" \"` ayrı karışımlardır; yalnız boşluklu sütun adı olduğu gibi eşlenir.",
    "first-seen-order": "Dağınık satırlar tek grupta toplanır; karışımlar ilk görülme sırasıyla, ada göre değil.",
    "shortest-form": "`2.50` + `2.50` → `5`, `4.0` → `4`, `0.10` → `0.1`, `01.20` → `1.2`, `-0` → `0`.",
    "row-not-merged": "Aynı bileşen iki satırda (0.6 + 0.6): satırlar birleştirilmez, ikisi de kesmeye takılır; "
                      "bütün satırları düşen karışım yine yazılır.",
    "fixed-names-elsewhere": "Sabit çıkış adları girdide başka sütun (ve derişim/sınıf sütunu) olarak bulunabilir; "
                             "adı geçmeyen sütunlar denetlenmez, taşınmaz.",
}
ORNEK_GECERLI = "cutoff-applied"
ORNEK_GECERSIZ = "class-lowercase"
OGRETI = ("Karışımın deri aşındırma/tahriş sınıfı, ilgili bileşenlerin derişimleri toplanarak bulunur: aşındırıcı "
          "bileşenlerin toplamı S1 en az %5 ise karışım `Skin Corr. 1`'dir; değilse 10 × S1 + S2 en az %10 ise "
          "`Skin Irrit. 2`'dir. Kesme açıkken %1'in altındaki bileşen sayılmaz. Hesap kesin ondalıkla yapılır; "
          "sınırlar dahildir. Sonuç resmî sınıflandırmanın yerine geçmez.")
KAYNAK = ("Kural: 1272/2008 (AT) Tüzüğü (CLP) Ek I, 3.2.3.3.1 (%1 kesme), 3.2.3.3.2 (toplama, 10 katsayısı) ve "
          "Tablo 3.2.3, EUR-Lex konsolide metni (2011/833/AB uyarınca yeniden kullanılabilir). Beklenen sonuçlar "
          "beceri koşusundan önce elle hesaplandı; yalnız aritmetik denetimi için `fractions.Fraction` ile toplamlar "
          "karşılaştırıldı (beceri kodu değil). Ortak `fabrika/tablo.py` gömülü.")

BEKLENEN_MD = """# Önceden belirlenmiş beklenen sonuçlar

Elle hesaplandı: karışım başına satırlar toplandı, kesme açıksa c < 1 satırlar düşürüldü; S1 = aşındırıcı (1, 1A,
1B, 1C) toplamı, S2 = `Skin Irrit. 2` toplamı, W = 10 × S1 + S2. Karar sırası: S1 ≥ 5 → `Skin Corr. 1`/`H314`;
W ≥ 10 → `Skin Irrit. 2`/`H315`; değilse `not classified`/`-`. Sayılar en kısa biçimde.
Çıkış satırı: karışım, S1, S2, W, sınıf, H ifadesi. Sütunlar aksi yazılmadıkça karisim, bilesen, yuzde, sinif.

Varsayımlar (sözleşmede açık olanın dışında yok):
- Sonuç `{"table": {...}}` biçimindedir (sözleşmedeki çıktı zarfı).
- Derişim ve sınıf sütunlarının sabit çıkış adlarını taşıması "sabit adların başka bir sütun olarak
  bulunması sorun değildir" maddesine dayanır; yasak yalnız `mixture_column` içindir.

## cutoff-applied
Sözleşme Örnek 1. K1: 0.5 < 1 düşer; S1 = 3, S2 = 4.0 = 4, W = 30 + 4 = 34 → Skin Irrit. 2. K2: 2.5 + 2.50 = 5 →
Skin Corr. 1, S2 0, W 50. K3: 0.8 düşer; S1 0, S2 9.99, W 9.99 < 10 → not classified.
Toplamlar: K1 67.5, K2 5, K3 10.79 (≤ 100).

## cutoff-not-applied
Sözleşme Örnek 2. K1: S1 3 + 0.5 = 3.5, S2 4, W 35 + 4 = 39 → Irrit. K2: 5/0/50 Corr. K3: S1 0.8, S2 9.99,
W 8 + 9.99 = 17.99 → Irrit. K4: 1 + 99 = 100 (geçerli); S1 1, W 10 → Irrit (sınır dahil).

## corr-threshold
Kesme yok. M1: 5 (1) → 5/0/50 Corr. M2: 4.99999999 (1C) → S1 4.99999999, W 49.9999999 → Irrit.
M3: 3 (1B) + 2 (1) → 5/0/50 Corr. M4: 4.99999999 (1A) + 0.00000001 (1B) = 5 kesin → 5/0/50 Corr.

## irrit-threshold
Kesme açık. N1: 10 (Irrit) → 0/10/10 Irrit. N2: 9.99999999 → 0/9.99999999/9.99999999 not classified.
N3: 1 (1A) → S1 1, W 10 → Irrit (S1 < 5). N4: 4 + 6 (Irrit) → 0/10/10 Irrit.
Kesme yok (irrit-threshold-no-cutoff): R1: 0.5 (1) + 5 (Irrit) → 0.5/5/10 Irrit. R2: 0.5 (1) + 4.99999999 →
W 9.99999999 → not classified. R3: 0.99999999 (1B) → W 9.9999999 → not classified.

## cutoff-one-percent
Tablo: C1 1 (1B), 4 (1); C2 0.99999999 (1B), 4 (1); C3 0.99999999 (Irrit), 9.5 (Irrit); C4 1 (Irrit), 9 (Irrit).
Kesme açık: C1 1 girer → S1 5 → 5/0/50 Corr. C2 0.99999999 düşer → S1 4, W 40 → Irrit. C3 düşer → 0/9.5/9.5
not classified. C4 → 0/10/10 Irrit.
Kesme kapalı: C1 5/0/50 Corr. C2 S1 4.99999999, W 49.9999999 → Irrit. C3 S2 10.49999999, W 10.49999999 → Irrit.
C4 0/10/10 Irrit.

## concentration-range
Kesme yok. A: 0 (1), -0 (Irrit) → 0/0/0 not classified (`-0` yazılmaz). B: 100 (1A) → 100/0/1000 Corr.
D: 100 (Irrit) → 0/100/100 Irrit. E: 100 (sınıfsız) → 0/0/0 not classified.
Derişim 100.00000001 ve -0.00000001 (sınıfsız satırda da) → INVALID_INPUT.

## mixture-total
Kesme açık. T1: 60 (sınıfsız) + 40 (Irrit) = 100 → 0/40/40 Irrit. T2: 99.99999999 + 0.00000001 (1) = 100 →
0.00000001 kesmeye takılır → 0/0/0 not classified.
99.99999999 + 0.00000002 = 100.00000001 → INVALID_INPUT (kesme altındaki satır da toplama girer).
Dağınık: K 50 + K 50.00000001 = 100.00000001 (araya L 60) → INVALID_INPUT.

## no-rows
columns [karisim, yuzde, sinif], rows [] → altı sütun, rows []. Satırsızken `apply_cutoff` "true" ve olmayan
sınıf sütunu → INVALID_INPUT.

## fraction-digits-max
Kesme yok. F: 0.12345678 (1), 1.00000001 (Irrit) → S1 0.12345678, S2 1.00000001,
W 1.2345678 + 1.00000001 = 2.23456781 → not classified. Derişim 0.123456789 → INVALID_INPUT.

## subcategories-summed
Kesme yok. Q1: 1 (1) + 1 (1A) + 1 (1B) + 1.5 (1C) = 4.5 → W 45 → Irrit. Q2: 1.25 × 4 (1, 1A, 1B, 1C) = 5 →
5/0/50 Corr.

## exact-equality
Karışım sütununun adı `" "`; kesme yok. K1: 5 (1) → 5/0/50 Corr. k1: 10 (Irrit) → 0/10/10 Irrit.
`K1 `: 0.5 (Irrit) → 0/0.5/0.5 not classified. `" "`: 3 (1B) → 3/0/30 Irrit. Sıra K1, k1, `K1 `, `" "`.

## first-seen-order
Kesme açık. Satırlar Z 2 (1), A 3 (Irrit), Z 2 (1B), B 1 (Irrit), A 3 (Irrit), Z 1 (1C).
Z: 5/0/50 Corr. A: 0/6/6 not classified. B: 0/1/1 not classified. Sıra Z, A, B.

## shortest-form
Kesme yok. V1: 2.50 (1A) + 2.50 (1C) → `5`/`0`/`50` Corr. V2: 4.0 (Irrit) + 0.10 (1) → S1 `0.1`, S2 `4`,
W 1 + 4 = `5` → not classified. V3: -0 (1), 0.000 (Irrit), -0.0 (sınıfsız) → 0/0/0 not classified.
V4: 01.20 (1B) + 0002 (Irrit) → S1 `1.2`, S2 `2`, W 12 + 2 = `14` → Irrit.

## row-not-merged
Kesme açık. P1: Asit X 0.6 (1B), Asit X 0.6 (1B), Su 98.8 (sınıfsız); toplam 100. Her satır ayrı: 0.6 < 1 iki kez
düşer → 0/0/0 not classified (birleştirilseydi 1.2 girerdi, W 12, Irrit). Bütün sınıflı satırları düşen karışım
yine bir çıkış satırı alır.

## fixed-names-elsewhere
Sütunlar hazard_statement, karisim, weighted_sum, classification; karışım `karisim`, derişim `weighted_sum`,
sınıf `classification`, kesme yok. H: 6 (1) + 1 (Irrit) → S1 6, S2 1, W 61 → Corr, H314. `hazard_statement`
sütunundaki `""` ve `junk` denetlenmez ve çıkışa taşınmaz.
"""

T = lambda sutunlar, satirlar: {"columns": sutunlar, "rows": satirlar}  # noqa: E731
S4 = ["karisim", "bilesen", "yuzde", "sinif"]
SO = ["karisim", "sum_skin_corr_1", "sum_skin_irrit_2", "weighted_sum", "classification", "hazard_statement"]
C1, C1A, C1B, C1C, I2 = "Skin Corr. 1", "Skin Corr. 1A", "Skin Corr. 1B", "Skin Corr. 1C", "Skin Irrit. 2"
CORR = ["Skin Corr. 1", "H314"]
IRR = ["Skin Irrit. 2", "H315"]
NC = ["not classified", "-"]


def CL(satirlar, kesme, sutunlar=S4, karisim="karisim", yuzde="yuzde", sinif="sinif"):
    return {"table": T(sutunlar, satirlar), "mixture_column": karisim, "concentration_column": yuzde,
            "class_column": sinif, "apply_cutoff": kesme}


def R(karisim, yuzde, sinif, bilesen="b"):
    return [karisim, bilesen, yuzde, sinif]


def SONUC(satirlar, ilk="karisim"):
    return {"table": T([ilk] + SO[1:], satirlar)}


def SAT(karisim, s1, s2, w, karar):
    return [karisim, s1, s2, w] + karar


ORNEK1 = [["K1", "Asit A", "3", C1B], ["K1", "Yüzey aktif", "4.0", I2], ["K1", "Katkı", "0.5", C1A],
          ["K1", "Su", "60", ""], ["K2", "Baz B", "2.5", C1A], ["K2", "Baz C", "2.50", C1C],
          ["K3", "Asit D", "0.8", C1], ["K3", "Çözücü", "9.99", I2]]
ORNEK2 = ORNEK1 + [["K4", "Asit E", "1", C1B], ["K4", "Su", "99", ""]]
KESME = [R("C1", "1", C1B), R("C1", "4", C1), R("C2", "0.99999999", C1B), R("C2", "4", C1),
         R("C3", "0.99999999", I2), R("C3", "9.5", I2), R("C4", "1", I2), R("C4", "9", I2)]


def TEK(yuzde, sinif="", kesme=False):
    return CL([R("K", "5", C1), R("K", yuzde, sinif)], kesme)


VEKTORLER = [
    {"id": "cutoff-applied", "case": "typical", "covers": ["cutoff-applied"], "oracle": "cutoff-applied",
     "input": CL(ORNEK1, True),
     "expected": SONUC([SAT("K1", "3", "4", "34", IRR), SAT("K2", "5", "0", "50", CORR),
                        SAT("K3", "0", "9.99", "9.99", NC)])},
    {"id": "cutoff-not-applied", "case": "typical", "covers": ["cutoff-not-applied", "irrit-threshold"],
     "oracle": "cutoff-not-applied", "input": CL(ORNEK2, False),
     "expected": SONUC([SAT("K1", "3.5", "4", "39", IRR), SAT("K2", "5", "0", "50", CORR),
                        SAT("K3", "0.8", "9.99", "17.99", IRR), SAT("K4", "1", "0", "10", IRR)])},
    # sınırlar
    {"id": "corr-threshold", "case": "boundary", "covers": ["corr-threshold"], "oracle": "corr-threshold",
     "input": CL([R("M1", "5", C1), R("M2", "4.99999999", C1C), R("M3", "3", C1B), R("M3", "2", C1),
                  R("M4", "4.99999999", C1A), R("M4", "0.00000001", C1B)], False),
     "expected": SONUC([SAT("M1", "5", "0", "50", CORR), SAT("M2", "4.99999999", "0", "49.9999999", IRR),
                        SAT("M3", "5", "0", "50", CORR), SAT("M4", "5", "0", "50", CORR)])},
    {"id": "irrit-threshold", "case": "boundary", "covers": ["cutoff-applied", "irrit-threshold"],
     "oracle": "irrit-threshold",
     "input": CL([R("N1", "10", I2), R("N2", "9.99999999", I2), R("N3", "1", C1A), R("N4", "4", I2),
                  R("N4", "6", I2)], True),
     "expected": SONUC([SAT("N1", "0", "10", "10", IRR), SAT("N2", "0", "9.99999999", "9.99999999", NC),
                        SAT("N3", "1", "0", "10", IRR), SAT("N4", "0", "10", "10", IRR)])},
    {"id": "irrit-threshold-no-cutoff", "case": "boundary", "covers": ["irrit-threshold"],
     "oracle": "irrit-threshold",
     "input": CL([R("R1", "0.5", C1), R("R1", "5", I2), R("R2", "0.5", C1), R("R2", "4.99999999", I2),
                  R("R3", "0.99999999", C1B)], False),
     "expected": SONUC([SAT("R1", "0.5", "5", "10", IRR), SAT("R2", "0.5", "4.99999999", "9.99999999", NC),
                        SAT("R3", "0.99999999", "0", "9.9999999", NC)])},
    {"id": "cutoff-one-percent", "case": "boundary", "covers": ["cutoff-applied", "cutoff-one-percent"],
     "oracle": "cutoff-one-percent", "input": CL(KESME, True),
     "expected": SONUC([SAT("C1", "5", "0", "50", CORR), SAT("C2", "4", "0", "40", IRR),
                        SAT("C3", "0", "9.5", "9.5", NC), SAT("C4", "0", "10", "10", IRR)])},
    {"id": "cutoff-one-percent-off", "case": "boundary", "covers": ["cutoff-not-applied", "cutoff-one-percent"],
     "oracle": "cutoff-one-percent", "input": CL(KESME, False),
     "expected": SONUC([SAT("C1", "5", "0", "50", CORR), SAT("C2", "4.99999999", "0", "49.9999999", IRR),
                        SAT("C3", "0", "10.49999999", "10.49999999", IRR), SAT("C4", "0", "10", "10", IRR)])},
    {"id": "concentration-range", "case": "boundary", "covers": ["concentration-range", "shortest-form"],
     "oracle": "concentration-range",
     "input": CL([R("A", "0", C1), R("A", "-0", I2), R("B", "100", C1A), R("D", "100", I2), R("E", "100", "")],
                 False),
     "expected": SONUC([SAT("A", "0", "0", "0", NC), SAT("B", "100", "0", "1000", CORR),
                        SAT("D", "0", "100", "100", IRR), SAT("E", "0", "0", "0", NC)])},
    {"id": "concentration-above-100", "case": "invalid", "covers": ["concentration-range"], "oracle": "sozlesme",
     "input": CL([R("A", "1", C1), R("B", "100.00000001", "")], False)},
    {"id": "concentration-negative", "case": "invalid", "covers": ["concentration-range"], "oracle": "sozlesme",
     "input": CL([R("A", "1", C1), R("A", "-0.00000001", "")], False)},
    {"id": "mixture-total", "case": "boundary", "covers": ["mixture-total"], "oracle": "mixture-total",
     "input": CL([R("T1", "60", ""), R("T1", "40", I2), R("T2", "99.99999999", ""), R("T2", "0.00000001", C1)],
                 True),
     "expected": SONUC([SAT("T1", "0", "40", "40", IRR), SAT("T2", "0", "0", "0", NC)])},
    {"id": "mixture-total-over", "case": "invalid", "covers": ["mixture-total"], "oracle": "sozlesme",
     "input": CL([R("T", "99.99999999", ""), R("T", "0.00000002", C1)], True)},
    {"id": "mixture-total-over-scattered", "case": "invalid", "covers": ["mixture-total"], "oracle": "sozlesme",
     "input": CL([R("K", "50", ""), R("L", "60", ""), R("K", "50.00000001", "")], False)},
    {"id": "no-rows", "case": "boundary", "covers": ["no-rows"], "oracle": "no-rows",
     "input": CL([], True, ["karisim", "yuzde", "sinif"]), "expected": SONUC([])},
    {"id": "no-rows-cutoff-string", "case": "invalid", "covers": ["no-rows"], "oracle": "sozlesme",
     "input": CL([], "true", ["karisim", "yuzde", "sinif"])},
    {"id": "no-rows-unknown-column", "case": "invalid", "covers": ["no-rows"], "oracle": "sozlesme",
     "input": CL([], True, ["karisim", "yuzde", "sinif"], sinif="class")},
    {"id": "fraction-digits-max", "case": "boundary", "covers": ["fraction-digits-max"],
     "oracle": "fraction-digits-max", "input": CL([R("F", "0.12345678", C1), R("F", "1.00000001", I2)], False),
     "expected": SONUC([SAT("F", "0.12345678", "1.00000001", "2.23456781", NC)])},
    {"id": "fraction-digits-over", "case": "invalid", "covers": ["fraction-digits-max"], "oracle": "sozlesme",
     "input": CL([R("F", "0.123456789", C1)], False)},
    # uçlar
    {"id": "subcategories-summed", "case": "edge", "covers": ["subcategories-summed"],
     "oracle": "subcategories-summed",
     "input": CL([R("Q1", "1", C1), R("Q1", "1", C1A), R("Q1", "1", C1B), R("Q1", "1.5", C1C),
                  R("Q2", "1.25", C1), R("Q2", "1.25", C1A), R("Q2", "1.25", C1B), R("Q2", "1.25", C1C)], False),
     "expected": SONUC([SAT("Q1", "4.5", "0", "45", IRR), SAT("Q2", "5", "0", "50", CORR)])},
    {"id": "exact-equality", "case": "edge", "covers": ["exact-equality"], "oracle": "exact-equality",
     "input": CL([["K1", "5", C1], ["k1", "10", I2], ["K1 ", "0.5", I2], [" ", "3", C1B]], False,
                 [" ", "yuzde", "sinif"], karisim=" "),
     "expected": SONUC([SAT("K1", "5", "0", "50", CORR), SAT("k1", "0", "10", "10", IRR),
                        SAT("K1 ", "0", "0.5", "0.5", NC), SAT(" ", "3", "0", "30", IRR)], " ")},
    {"id": "first-seen-order", "case": "edge", "covers": ["first-seen-order"], "oracle": "first-seen-order",
     "input": CL([R("Z", "2", C1), R("A", "3", I2), R("Z", "2", C1B), R("B", "1", I2), R("A", "3", I2),
                  R("Z", "1", C1C)], True),
     "expected": SONUC([SAT("Z", "5", "0", "50", CORR), SAT("A", "0", "6", "6", NC), SAT("B", "0", "1", "1", NC)])},
    {"id": "shortest-form", "case": "edge", "covers": ["shortest-form"], "oracle": "shortest-form",
     "input": CL([R("V1", "2.50", C1A), R("V1", "2.50", C1C), R("V2", "4.0", I2), R("V2", "0.10", C1),
                  R("V3", "-0", C1), R("V3", "0.000", I2), R("V3", "-0.0", ""), R("V4", "01.20", C1B),
                  R("V4", "0002", I2)], False),
     "expected": SONUC([SAT("V1", "5", "0", "50", CORR), SAT("V2", "0.1", "4", "5", NC),
                        SAT("V3", "0", "0", "0", NC), SAT("V4", "1.2", "2", "14", IRR)])},
    {"id": "row-not-merged", "case": "edge", "covers": ["row-not-merged"], "oracle": "row-not-merged",
     "input": CL([R("P1", "0.6", C1B, "Asit X"), R("P1", "0.6", C1B, "Asit X"), R("P1", "98.8", "", "Su")], True),
     "expected": SONUC([SAT("P1", "0", "0", "0", NC)])},
    {"id": "fixed-names-elsewhere", "case": "edge", "covers": ["fixed-names-elsewhere"],
     "oracle": "fixed-names-elsewhere",
     "input": CL([["", "H", "6", C1], ["junk", "H", "1", I2]], False,
                 ["hazard_statement", "karisim", "weighted_sum", "classification"], yuzde="weighted_sum",
                 sinif="classification"),
     "expected": SONUC([SAT("H", "6", "1", "61", CORR)])},
    # geçersiz
    {"id": "class-lowercase", "case": "invalid", "oracle": "sozlesme",
     "input": CL([R("K1", "3", "skin corr. 1B"), R("K1", "4", I2)], True)},
    {"id": "class-trailing-space", "case": "invalid", "oracle": "sozlesme", "input": TEK("3", "Skin Corr. 1B ")},
    {"id": "class-whitespace", "case": "invalid", "oracle": "sozlesme", "input": TEK("3", " ")},
    {"id": "class-irrit-3", "case": "invalid", "oracle": "sozlesme", "input": TEK("3", "Skin Irrit. 3")},
    {"id": "class-hazard-code", "case": "invalid", "oracle": "sozlesme", "input": TEK("3", "H314")},
    {"id": "class-invalid-below-cutoff", "case": "invalid", "oracle": "sozlesme",
     "input": TEK("0.5", "skin irrit. 2", True)},
    {"id": "concentration-empty", "case": "invalid", "oracle": "sozlesme", "input": TEK("")},
    {"id": "concentration-percent-sign", "case": "invalid", "oracle": "sozlesme", "input": TEK("5%")},
    {"id": "concentration-exponent", "case": "invalid", "oracle": "sozlesme", "input": TEK("1e1")},
    {"id": "mixture-empty", "case": "invalid", "oracle": "sozlesme",
     "input": CL([R("K", "5", C1), R("", "3", I2)], False)},
    {"id": "cutoff-integer", "case": "invalid", "oracle": "sozlesme", "input": CL([R("K", "5", C1)], 1)},
    {"id": "mixture-column-fixed-name", "case": "invalid", "oracle": "sozlesme",
     "input": CL([["K", "5", C1]], False, ["classification", "yuzde", "sinif"], karisim="classification")},
    {"id": "same-column-names", "case": "invalid", "oracle": "sozlesme",
     "input": CL([R("5", "5", C1)], False, yuzde="karisim")},
    {"id": "row-width", "case": "invalid", "oracle": "sozlesme",
     "input": CL([R("K", "5", C1), ["K", "b", "3"]], False)},
    {"id": "missing-cutoff", "case": "invalid", "oracle": "sozlesme",
     "input": {k: v for k, v in CL([R("K", "5", C1)], False).items() if k != "apply_cutoff"}},
    {"id": "extra-field", "case": "invalid", "oracle": "sozlesme",
     "input": {**CL([R("K", "5", C1)], False), "use_scl": False}},
]
