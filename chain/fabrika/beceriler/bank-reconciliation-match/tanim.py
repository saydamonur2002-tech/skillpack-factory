from fabrika.sema import ONDALIK, SUTUN_ADI, TABLO, TABLO_SONUC

AD = "bank-reconciliation-match"
SURUM = "0.1.0"
GOMULU = ["tablo.py"]
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Match bank statement lines one-to-one with ledger cash entries by exact signed amount and a maximum day "
            "gap, greedily in bank order, and list matched pairs and open items of both sides in one table.")
GOVDE = (
    "Banka hareketlerini (`bank`) defter kayıtlarıyla (`book`) tutar eşitliği ve en çok verilen gün farkı kuralıyla "
    "birebir eşleştirir; eşleşen çiftleri ve iki taraftaki açık kalemleri tek tabloda listeler.\n\n"
    "Girdi: `bank`, `book` (ortak tablolar), `bank_id_column`, `bank_date_column`, `bank_amount_column`, "
    "`book_id_column`, `book_date_column`, `book_amount_column`, `max_day_gap` (0–31 JSON tam sayısı), "
    "`out_status_column`, `out_bank_id_column`, `out_book_id_column`, `out_bank_date_column`, "
    "`out_book_date_column`, `out_amount_column`, `out_day_gap_column`; başka alan yok, eksik alan yok.\n\n"
    "- `bank_*_column` adları `bank` tablosunda, `book_*_column` adları `book` tablosunda vardır; her tablonun üç "
    "adı kendi içinde farklıdır (iki tablo arasında aynı ad kullanılabilir). Sütun adı eşleşmesi birebir dizgi "
    "eşitliğidir (harf duyarlı, kırpma yok).\n"
    "- Yedi `out_*_column` adı boş değildir, yalnız boşluktan oluşmaz (Python `str.isspace()`) ve birbirinden "
    "farklıdır; girdi tablolarındaki adlarla aynı olabilir.\n"
    "- Kimlik hücresi boş ya da yalnız boşluk olamaz ve kendi tablosunda benzersizdir (birebir, harf duyarlı). "
    "Banka ve defter kimliklerinin aynı olması sorun değildir.\n"
    "- Tarih hücresi `^[0-9]{4}-[0-9]{2}-[0-9]{2}$` biçiminde, 0001–9999 yılları arasında geçerli Gregoryen "
    "günüdür (artık yıl: 4'e bölünen, 100'e bölünüyorsa ayrıca 400'e bölünen yıl).\n"
    "- Tutar hücresi işaretli ondalık metindir (`^-?[0-9]{1,32}(\\.[0-9]{1,8})?$`); giriş artı, çıkış eksi, işaret "
    "çevrilmez. Eşitlik sayısal ve kesindir (`100` = `100.00`, `-0` = `0`); tolerans yoktur. Sıfır geçerlidir.\n"
    "- Gün farkı = defter tarihi − banka tarihi (işaretli, takvim günü).\n"
    "- Eşleştirme açgözlüdür: banka satırları girdi sırasıyla bir kez işlenir; adaylar henüz eşleşmemiş, tutarı "
    "kesin eşit ve |gün farkı| ≤ `max_day_gap` olan defter satırlarıdır. |gün farkı| en küçük olan, eşitlikte "
    "defterde önce gelen seçilir. Seçim geri alınmaz.\n"
    "- Açıklama ve diğer sütunlar kullanılmaz, denetlenmez ve çıktıya taşınmaz.\n"
    "- Çıkış sütunları: durum, banka kimliği, defter kimliği, banka tarihi, defter tarihi, tutar, gün farkı "
    "(`out_*` adlarıyla bu sırayla). Önce banka satırları banka sırasıyla (`eslesti` ya da `bankada_acik`), sonra "
    "eşleşmemiş defter satırları defter sırasıyla (`defterde_acik`); boş kalan hücreler `\"\"`.\n"
    "- Kimlik ve tarih aynen yazılır. Tutar en kısa biçimde (sondaki kesir sıfırları ve boş nokta atılır, `-0` "
    "yazılmaz); gün farkı başında sıfırsız tam sayı metnidir, sıfır `0`.\n"
    "- Satırsız tablolar: ikisi de satırsızsa yedi sütunlu satırsız sonuç; biri satırsızsa öbürünün satırları açık "
    "kalemdir.\n\n"
    "Önkoşullar: bütün istek alanları satır olmasa da doğrulanır; her satır kendi tablosunun başlık "
    "genişliğindedir. Kurala uymayan tek bir hücre bütün girdiyi INVALID_INPUT yapar.\n\n"
    "Kapsam dışı: kısmi ödeme, bir-çok ya da çok-çok eşleştirme, toplu hareket bölme, kur farkı, banka masrafı ve "
    "faiz ayrıştırması, açıklama ile eşleştirme, düzeltilmiş bakiye hesabı. Beceri denetim görüşü, hile tespiti, "
    "vergi ya da hukuki görüş vermez.")
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False,
    "required": ["bank", "book", "bank_id_column", "bank_date_column", "bank_amount_column", "book_id_column",
                 "book_date_column", "book_amount_column", "max_day_gap", "out_status_column",
                 "out_bank_id_column", "out_book_id_column", "out_bank_date_column", "out_book_date_column",
                 "out_amount_column", "out_day_gap_column"],
    "description": "Banka ve defter tabloları, her tablonun kimlik/tarih/tutar sütun adları, en çok gün farkı ve "
                   "yedi çıkış sütunu adı.",
    "properties": {
        "bank": TABLO, "book": TABLO,
        "bank_id_column": SUTUN_ADI, "bank_date_column": SUTUN_ADI, "bank_amount_column": SUTUN_ADI,
        "book_id_column": SUTUN_ADI, "book_date_column": SUTUN_ADI, "book_amount_column": SUTUN_ADI,
        "max_day_gap": {"type": "integer", "minimum": 0, "maximum": 31},
        "out_status_column": SUTUN_ADI, "out_bank_id_column": SUTUN_ADI, "out_book_id_column": SUTUN_ADI,
        "out_bank_date_column": SUTUN_ADI, "out_book_date_column": SUTUN_ADI, "out_amount_column": SUTUN_ADI,
        "out_day_gap_column": SUTUN_ADI,
    },
}
SONUC_SEMASI = TABLO_SONUC
BOLUMLER = ["all-matched", "mixed-match", "no-match"]
SINIRLAR = ["amount-digits-max", "date-range", "day-gap-limit", "leap-year", "max-day-gap-range", "no-rows"]
UCLAR = ["equal-decimal-forms", "exact-ids", "extra-columns-ignored", "greedy-no-backtrack", "one-to-one",
         "shared-column-names", "sign-sensitive", "tie-earlier-book"]
KAPSAM = {
    "mixed-match": "Sözleşme Örnek 1: eşleşen, bankada açık ve defterde açık kalemler birlikte.",
    "all-matched": "Her banka satırı bir defter satırıyla eşleşir; defterde açık kalem kalmaz.",
    "no-match": "Hiç eşleşme yok: tutar farkı ya da gün farkı sınır dışı; bütün satırlar açık kalem.",
    "max-day-gap-range": "`max_day_gap` 0 ve 31 geçerli; 32, -1, `\"2\"` ve `true` INVALID_INPUT.",
    "day-gap-limit": "|gün farkı| = `max_day_gap` aday (0 ve ±31), bir fazlası aday değil (1 ve ±32, Örnek 1'de -4).",
    "no-rows": "İki tablo, yalnız banka ya da yalnız defter satırsız; satırsızken de çıkış adı kuralı uygulanır.",
    "amount-digits-max": "32 tam ve 8 kesir basamaklı tutar geçerli ve kesin karşılaştırılır; 33 tam ya da 9 kesir "
                         "basamak INVALID_INPUT.",
    "date-range": "0001-01-01 ve 9999-12-31 geçerli; 0000 yılı INVALID_INPUT.",
    "leap-year": "2000 ve 2024 artık yıl (02-28 → 03-01 iki gün), 2100 değil (bir gün); 1900-02-29 ve "
                 "2026-04-31 INVALID_INPUT; yıl dönümünde fark 1.",
    "greedy-no-backtrack": "Önceki banka satırının seçimi, sonraki satır için daha iyi toplam eşleşme olsa da geri "
                           "alınmaz.",
    "tie-earlier-book": "|−d| = |+d| eşitliğinde defterde önce gelen satır seçilir.",
    "one-to-one": "Eşleşmiş defter satırı sonraki banka satırlarına aday olmaz; aynı tutarlı üçüncü banka satırı "
                  "açık kalır.",
    "sign-sensitive": "`100` ile `-100`, `-100.5` ile `100.50` eşleşmez; işaret çevrilmez.",
    "equal-decimal-forms": "`-0` = `0.00`, `45.10` = `45.1`, `-3` = `-3.000`; tutar en kısa biçimde, `-0` yerine "
                           "`0` yazılır.",
    "exact-ids": "`B1`, `b1` ve ` B1` ayrı kimliklerdir; banka ve defterde aynı kimlik sorun değildir; kimlikler "
                 "aynen yazılır.",
    "extra-columns-ignored": "Diğer sütunlar (`1,5 TL`, boş, tarih benzeri bozuk metin) denetlenmez ve taşınmaz; "
                             "sütun konumları farklı olabilir.",
    "shared-column-names": "İki tablo aynı sütun adlarını kullanır; çıkış adları girdi adlarıyla aynı olabilir.",
}
ORNEK_GECERLI = "contract-example-1"
ORNEK_GECERSIZ = "book-id-duplicate"
OGRETI = ("Banka mutabakatında ekstre satırı, aynı işaretli tutarı taşıyan ve tarihi en çok `max_day_gap` gün "
          "uzaktaki defter kaydıyla eşlenir. Banka satırları sırayla bir kez işlenir; adaylardan gün farkı mutlak "
          "değerce en küçük olan, eşitlikte defterde önce gelen alınır ve bu seçim geri alınmaz. Eşleşmeyen banka "
          "satırları bankada, eşleşmeyen defter satırları defterde açık kalem olarak listelenir. Tek bir kural dışı "
          "hücre bütün girdiyi geçersiz kılar.")
KAYNAK = ("Banka mutabakatının genel tanımı: banka ekstresindeki hareketlerle işletme defterindeki nakit kayıtlarının "
          "karşılaştırılması ve karşılığı olmayan kalemlerin ayrılması (ABD Hazinesi Treasury Financial Manual "
          "mutabakat bölümleri; ABD hükümeti belgesi, kamu malı). Eşleştirme kuralı sözleşmenin kendi belirlenimli "
          "tanımıdır. Beklenen tablolar beceri koşusundan önce elle, her banka satırı için defter tablosu baştan "
          "sona taranarak yazıldı; gün farkları ve tutar biçimleri yalnız aritmetik denetimi için ayrı bir "
          "`datetime`/`fractions` hesabıyla karşılaştırıldı (beceri kodu değil). Sözleşmenin iki elle hesaplanmış "
          "örneği aynen vektördür. Ortak `fabrika/tablo.py` gömülü.")

N32 = "3" + "0" * 31

BEKLENEN_MD = """# Önceden belirlenmiş beklenen sonuçlar

Elle yazıldı. Her banka satırı için defter tablosu baştan sona taranır; henüz eşleşmemiş, tutarı sayısal olarak
kesin eşit ve |defter tarihi − banka tarihi| ≤ `max_day_gap` olan satırlardan |fark| en küçük, eşitlikte defterde
önce gelen seçilir. Çıkış: banka satırları banka sırasıyla (`eslesti` / `bankada_acik`), sonra eşleşmemiş defter
satırları defter sırasıyla (`defterde_acik`). Tutar en kısa biçimde, gün farkı işaretli tam sayı metni.

Varsayımlar ve notlar:
- Sonuç `{"table": {...}}` biçimindedir (sözleşmenin Başarı satırı).
- `max_day_gap` için JSON `2.0` sözleşmeye göre geçersizdir; ama vectors.json JCS ile yazıldığından `2.0` `2`
  olarak yazılır ve girdi geçerli hâle gelir. Bu yüzden bu durum için vektör yazılmadı; yalnız burada not edildi.
- Sözleşme tutarın baştaki sıfırlarının (`007`, `00.5`) çıkışta atılıp atılmayacağını açıkça söylemiyor ("en kısa
  biçim" açıklaması yalnız sondaki kesir sıfırlarını ve noktayı sayıyor); bu yüzden hiçbir vektörde baştaki sıfırlı
  tutar yok.
- `N32` = 3 ve ardından 31 sıfır (32 tam basamak).
- Tarih farkları takvim günüdür; 2026 artık yıl değildir (Şubat 28 gün).

## contract-example-1
Sözleşme Örnek 1 aynen; max 3. B1 1500.00: aday F2 (1500), fark 03-01 − 03-02 = −1 → eşleşir, `1500`, `-1`.
B2 −250: F1 −250.00 (fark −2) ve F3 −250 (fark +1); |1| < |2| → F3, `1`. B3 −250: kalan F1, fark 03-01 − 03-05
= −4, |4| > 3 → `bankada_acik`. B4 −12.50: eşit tutar yok → `bankada_acik`, `-12.5`. Defterde açık: F1 `-250`,
F4 `980`. `aciklama` sütunu taşınmaz.

## contract-example-2
Sözleşme Örnek 2 aynen; max 2; iki tablo aynı sütun adlarını kullanır. K1 100: D1 100.0 (2024-02-29 − 2024-03-01
= −1, 2024 artık yıl) ve D2 100 (+1); D3 −100 işaret farklı. |−1| = |+1| → defterde önce gelen D1, `100`, `-1`.
Defterde açık: D2 `100`, D3 `-100`.

## all-matched
max 2. B1 2026-05-04 250.75 → F3 2026-05-04 250.75, fark 0. B2 2026-05-06 −1200 → F1 2026-05-06 −1200.0, fark 0,
`-1200`. B3 2026-05-06 40 → F2 2026-05-05 40.00, fark −1, `40`. Açık kalem yok.

## no-match
max 5. B1 2026-07-01 75: F1 75 fark 07-20 − 07-01 = 19 > 5; F2 75.01 ≠ 75 → açık. B2 −75: eşit tutar yok → açık.
Defterde açık: F1 `75`, F2 `75.01`.

## max-day-gap-zero
max 0. B1 2026-02-10 500: F1 2026-02-11 (fark 1 > 0) aday değil; F2 2026-02-10 (fark 0) → eşleşir, `0`.
Defterde açık: F1.

## max-day-gap-31
max 31. B1 2026-01-01 10 → F1 2026-02-01: 31 gün (Ocak 31 gün) ≤ 31 → `31`. B2 2026-01-01 20 → F2 2026-02-02:
32 > 31 → açık. B3 2026-03-31 30 → F3 2026-02-28: 2026-02-28 − 2026-03-31 = −31 → eşleşir `-31`.
B4 2026-04-01 40 → F4 2026-02-28: −32 → açık. Defterde açık (defter sırası): F2, F4.

## no-rows-both
İki tablo satırsız → yedi çıkış sütunu, `rows` boş.

## no-rows-bank
Banka satırsız. F1 2026-01-05 12.30 → `defterde_acik`, `12.3`; F2 2026-01-06 −0.0 → `0` (`-0` yazılmaz).

## no-rows-book
Defter satırsız. B1 2026-01-05 1000 → `bankada_acik`, `1000` (tam kısımdaki sıfırlar kalır); B2 −0.50 → `-0.5`.

## amount-digits-max
max 1. B1 2026-08-01 N32.12345678 → F1 2026-08-02 aynı tutar, fark 1 → `N32.12345678`, `1`.
B2 2026-08-01 −0.00000001: F2 −0.00000002 eşit değil; F3 2026-08-01 −0.00000001, fark 0 → `-0.00000001`, `0`.
Defterde açık: F2 `-0.00000002`.

## date-range
max 1. B1 0001-01-01 5 → F1 0001-01-02, fark 1. B2 9999-12-31 6 → F2 9999-12-30, fark −1. Açık kalem yok.

## leap-year
max 1. B1 2000-02-28 12.5 → F1 2000-03-01 12.50: 2000 artık yıl (400'e bölünür), fark 2 > 1 → açık.
B2 2100-02-28 7 → F2 2100-03-01: 2100 artık değil (100'e bölünür, 400'e bölünmez), fark 1 → `1`.
B3 2023-12-31 9 → F3 2024-01-01, fark 1 → `1`. B4 2000-02-29 8 → F4 2000-02-29 8.0, fark 0 → `8`, `0`.
Defterde açık: F1 `12.5`.

## greedy-tie-no-backtrack
max 2. B1 2026-09-10 100: F1 2026-09-12 (+2) ve F2 2026-09-08 (−2); |2| = |2| → defterde önce gelen F1, `2`.
B2 2026-09-14 100: kalan F2, fark 09-08 − 09-14 = −6 → açık. (B1–F2 ve B2–F1 iki eşleşme verirdi; seçim geri
alınmaz.) Defterde açık: F2.

## one-to-one
max 3. B1 2026-10-05 60: F1 2026-10-07 (+2), F2 2026-10-05 (0) → F2, `0`. B2 60: kalan F1, +2 → `2`.
B3 60: eşleşmemiş aday kalmadı → açık. Açık defter satırı yok.

## sign-zero-forms
max 1. B1 −0: F1 −100 değil; F2 0.00 eşit, fark 0 → `eslesti`, tutar `0`. B2 100: F1 −100 işaret farklı, F3
100.50 ≠ 100 → açık `100`. B3 −100.5: F3 100.50 işaret farklı; F4 2026-11-03 −100.50, fark 1 → `-100.5`, `1`.
Defterde açık: F1 `-100`, F3 `100.5`.

## exact-ids
Banka ve defter sütunları aynı adlı (id, tarih, tutar); çıkış adları durum, id, fis, tarih, defter_tarihi, tutar,
fark (`id`, `tarih`, `tutar` girdi adlarıyla aynı). max 1. Banka `B1` 10 → defter `f1` 2026-12-02 10, fark 1.
Banka `b1` 20 → defter `B1` 20, fark 0 (banka `B1` ile aynı dizgi; anlamı yok). Banka ` B1` 30 → aday yok, açık;
kimlik baştaki boşlukla aynen yazılır. Açık defter satırı yok.

## extra-columns-ignored
Banka sütunları aciklama, tutar, tarih, ref; defter sütunları tarih, fis, not, tutar (konumlar farklı). max 1.
H-1 2026-04-15 45.10 → Y-9 2026-04-14 45.1, fark −1, `45.1`. H-2 2026-04-16 −3 → Y-8 2026-04-16 −3.000, fark 0,
`-3`. `aciklama` (`1,5 TL`, boş) ve `not` (`2026-99-99`, boş) denetlenmez ve taşınmaz.
"""

OUT = ["durum", "banka_ref", "defter_fis", "banka_tarih", "defter_tarih", "tutar", "gun_farki"]
_OUT_ALAN = ["out_status_column", "out_bank_id_column", "out_book_id_column", "out_bank_date_column",
             "out_book_date_column", "out_amount_column", "out_day_gap_column"]
T = lambda sutunlar, satirlar: {"columns": sutunlar, "rows": satirlar}  # noqa: E731
SONUC = lambda satirlar, sutunlar=OUT: {"table": T(sutunlar, satirlar)}  # noqa: E731
BC = ["ref", "tarih", "tutar"]
DC = ["fis", "tarih", "tutar"]


def R(bank, book, gap, bank_cols=("ref", "tarih", "tutar"), book_cols=("fis", "tarih", "tutar"), out=OUT, **ek):
    g = {"bank": bank, "book": book,
         "bank_id_column": bank_cols[0], "bank_date_column": bank_cols[1], "bank_amount_column": bank_cols[2],
         "book_id_column": book_cols[0], "book_date_column": book_cols[1], "book_amount_column": book_cols[2],
         "max_day_gap": gap}
    g.update(dict(zip(_OUT_ALAN, out)))
    g.update(ek)
    return g


def E(b, d, bt, dt, tutar, fark):
    return ["eslesti", b, d, bt, dt, tutar, fark]


def BA(b, bt, tutar):
    return ["bankada_acik", b, "", bt, "", tutar, ""]


def DA(d, dt, tutar):
    return ["defterde_acik", "", d, "", dt, tutar, ""]


ORNEK1 = {
    "bank": T(["ref", "tarih", "tutar", "aciklama"],
              [["B1", "2026-03-02", "1500.00", "EFT"], ["B2", "2026-03-03", "-250", "POS"],
               ["B3", "2026-03-05", "-250", "POS"], ["B4", "2026-03-10", "-12.50", "masraf"]]),
    "book": T(["fis", "tarih", "tutar"],
              [["F1", "2026-03-01", "-250.00"], ["F2", "2026-03-01", "1500"], ["F3", "2026-03-04", "-250"],
               ["F4", "2026-03-20", "980"]]),
    "bank_id_column": "ref", "bank_date_column": "tarih", "bank_amount_column": "tutar",
    "book_id_column": "fis", "book_date_column": "tarih", "book_amount_column": "tutar", "max_day_gap": 3,
    "out_status_column": "durum", "out_bank_id_column": "banka_ref", "out_book_id_column": "defter_fis",
    "out_bank_date_column": "banka_tarih", "out_book_date_column": "defter_tarih", "out_amount_column": "tutar",
    "out_day_gap_column": "gun_farki"}
OUT2 = ["durum", "banka", "defter", "banka_gun", "defter_gun", "tutar", "fark"]
ORNEK2 = {
    "bank": T(["no", "gun", "miktar"], [["K1", "2024-03-01", "100"]]),
    "book": T(["no", "gun", "miktar"],
              [["D1", "2024-02-29", "100.0"], ["D2", "2024-03-02", "100"], ["D3", "2024-03-01", "-100"]]),
    "bank_id_column": "no", "bank_date_column": "gun", "bank_amount_column": "miktar",
    "book_id_column": "no", "book_date_column": "gun", "book_amount_column": "miktar", "max_day_gap": 2,
    "out_status_column": "durum", "out_bank_id_column": "banka", "out_book_id_column": "defter",
    "out_bank_date_column": "banka_gun", "out_book_date_column": "defter_gun", "out_amount_column": "tutar",
    "out_day_gap_column": "fark"}
ORNEK2_DUP = {**ORNEK2, "book": T(["no", "gun", "miktar"],
                                  [["D2", "2024-02-29", "100.0"], ["D2", "2024-03-02", "100"],
                                   ["D3", "2024-03-01", "-100"]])}
KUCUK_B = T(BC, [["B1", "2026-08-01", "5"]])
KUCUK_D = T(DC, [["F1", "2026-08-01", "5"]])
OUT_IDS = ["durum", "id", "fis", "tarih", "defter_tarihi", "tutar", "fark"]

VEKTORLER = [
    # bölümler
    {"id": "contract-example-1", "case": "typical",
     "covers": ["day-gap-limit", "extra-columns-ignored", "greedy-no-backtrack", "mixed-match"],
     "oracle": "contract-example-1", "input": ORNEK1,
     "expected": SONUC([E("B1", "F2", "2026-03-02", "2026-03-01", "1500", "-1"),
                        E("B2", "F3", "2026-03-03", "2026-03-04", "-250", "1"),
                        BA("B3", "2026-03-05", "-250"), BA("B4", "2026-03-10", "-12.5"),
                        DA("F1", "2026-03-01", "-250"), DA("F4", "2026-03-20", "980")])},
    {"id": "all-matched", "case": "typical", "covers": ["all-matched", "equal-decimal-forms"],
     "oracle": "all-matched",
     "input": R(T(BC, [["B1", "2026-05-04", "250.75"], ["B2", "2026-05-06", "-1200"], ["B3", "2026-05-06", "40"]]),
                T(DC, [["F1", "2026-05-06", "-1200.0"], ["F2", "2026-05-05", "40.00"],
                       ["F3", "2026-05-04", "250.75"]]), 2),
     "expected": SONUC([E("B1", "F3", "2026-05-04", "2026-05-04", "250.75", "0"),
                        E("B2", "F1", "2026-05-06", "2026-05-06", "-1200", "0"),
                        E("B3", "F2", "2026-05-06", "2026-05-05", "40", "-1")])},
    {"id": "no-match", "case": "typical", "covers": ["no-match"], "oracle": "no-match",
     "input": R(T(BC, [["B1", "2026-07-01", "75"], ["B2", "2026-07-02", "-75"]]),
                T(DC, [["F1", "2026-07-20", "75"], ["F2", "2026-07-02", "75.01"]]), 5),
     "expected": SONUC([BA("B1", "2026-07-01", "75"), BA("B2", "2026-07-02", "-75"),
                        DA("F1", "2026-07-20", "75"), DA("F2", "2026-07-02", "75.01")])},
    # sınırlar
    {"id": "max-day-gap-zero", "case": "boundary", "covers": ["day-gap-limit", "max-day-gap-range"],
     "oracle": "max-day-gap-zero",
     "input": R(T(BC, [["B1", "2026-02-10", "500"]]),
                T(DC, [["F1", "2026-02-11", "500"], ["F2", "2026-02-10", "500"]]), 0),
     "expected": SONUC([E("B1", "F2", "2026-02-10", "2026-02-10", "500", "0"), DA("F1", "2026-02-11", "500")])},
    {"id": "max-day-gap-31", "case": "boundary", "covers": ["day-gap-limit", "max-day-gap-range"],
     "oracle": "max-day-gap-31",
     "input": R(T(BC, [["B1", "2026-01-01", "10"], ["B2", "2026-01-01", "20"], ["B3", "2026-03-31", "30"],
                       ["B4", "2026-04-01", "40"]]),
                T(DC, [["F1", "2026-02-01", "10"], ["F2", "2026-02-02", "20"], ["F3", "2026-02-28", "30"],
                       ["F4", "2026-02-28", "40"]]), 31),
     "expected": SONUC([E("B1", "F1", "2026-01-01", "2026-02-01", "10", "31"), BA("B2", "2026-01-01", "20"),
                        E("B3", "F3", "2026-03-31", "2026-02-28", "30", "-31"), BA("B4", "2026-04-01", "40"),
                        DA("F2", "2026-02-02", "20"), DA("F4", "2026-02-28", "40")])},
    {"id": "max-day-gap-32", "case": "invalid", "covers": ["max-day-gap-range"], "oracle": "sozlesme",
     "input": {**ORNEK2, "max_day_gap": 32}},
    {"id": "max-day-gap-negative", "case": "invalid", "covers": ["max-day-gap-range"], "oracle": "sozlesme",
     "input": R(KUCUK_B, KUCUK_D, -1)},
    {"id": "max-day-gap-string", "case": "invalid", "covers": ["max-day-gap-range"], "oracle": "sozlesme",
     "input": R(KUCUK_B, KUCUK_D, "2")},
    {"id": "max-day-gap-bool", "case": "invalid", "covers": ["max-day-gap-range"], "oracle": "sozlesme",
     "input": R(KUCUK_B, KUCUK_D, True)},
    {"id": "no-rows-both", "case": "boundary", "covers": ["no-rows"], "oracle": "no-rows-both",
     "input": R(T(BC, []), T(DC, []), 3), "expected": SONUC([])},
    {"id": "no-rows-bank", "case": "boundary", "covers": ["equal-decimal-forms", "no-rows"],
     "oracle": "no-rows-bank",
     "input": R(T(BC, []), T(DC, [["F1", "2026-01-05", "12.30"], ["F2", "2026-01-06", "-0.0"]]), 3),
     "expected": SONUC([DA("F1", "2026-01-05", "12.3"), DA("F2", "2026-01-06", "0")])},
    {"id": "no-rows-book", "case": "boundary", "covers": ["no-rows"], "oracle": "no-rows-book",
     "input": R(T(BC, [["B1", "2026-01-05", "1000"], ["B2", "2026-01-05", "-0.50"]]), T(DC, []), 3),
     "expected": SONUC([BA("B1", "2026-01-05", "1000"), BA("B2", "2026-01-05", "-0.5")])},
    {"id": "no-rows-out-duplicate", "case": "invalid", "covers": ["no-rows"], "oracle": "sozlesme",
     "input": R(T(BC, []), T(DC, []), 3, out=["durum", "ref", "fis", "tarih", "defter_tarih", "tutar", "tarih"])},
    {"id": "amount-digits-max", "case": "boundary", "covers": ["amount-digits-max"], "oracle": "amount-digits-max",
     "input": R(T(BC, [["B1", "2026-08-01", N32 + ".12345678"], ["B2", "2026-08-01", "-0.00000001"]]),
                T(DC, [["F1", "2026-08-02", N32 + ".12345678"], ["F2", "2026-08-01", "-0.00000002"],
                       ["F3", "2026-08-01", "-0.00000001"]]), 1),
     "expected": SONUC([E("B1", "F1", "2026-08-01", "2026-08-02", N32 + ".12345678", "1"),
                        E("B2", "F3", "2026-08-01", "2026-08-01", "-0.00000001", "0"),
                        DA("F2", "2026-08-01", "-0.00000002")])},
    {"id": "amount-integer-digits-33", "case": "invalid", "covers": ["amount-digits-max"], "oracle": "sozlesme",
     "input": R(T(BC, [["B1", "2026-08-01", N32 + "0"]]), KUCUK_D, 1)},
    {"id": "amount-fraction-digits-9", "case": "invalid", "covers": ["amount-digits-max"], "oracle": "sozlesme",
     "input": R(KUCUK_B, T(DC, [["F1", "2026-08-01", "5"], ["F2", "2026-08-01", "0.000000001"]]), 1)},
    {"id": "date-range", "case": "boundary", "covers": ["date-range"], "oracle": "date-range",
     "input": R(T(BC, [["B1", "0001-01-01", "5"], ["B2", "9999-12-31", "6"]]),
                T(DC, [["F1", "0001-01-02", "5"], ["F2", "9999-12-30", "6"]]), 1),
     "expected": SONUC([E("B1", "F1", "0001-01-01", "0001-01-02", "5", "1"),
                        E("B2", "F2", "9999-12-31", "9999-12-30", "6", "-1")])},
    {"id": "date-year-0000", "case": "invalid", "covers": ["date-range"], "oracle": "sozlesme",
     "input": R(T(BC, [["B1", "0000-12-31", "5"]]), KUCUK_D, 1)},
    {"id": "leap-year", "case": "boundary", "covers": ["leap-year"], "oracle": "leap-year",
     "input": R(T(BC, [["B1", "2000-02-28", "12.5"], ["B2", "2100-02-28", "7"], ["B3", "2023-12-31", "9"],
                       ["B4", "2000-02-29", "8"]]),
                T(DC, [["F1", "2000-03-01", "12.50"], ["F2", "2100-03-01", "7"], ["F3", "2024-01-01", "9"],
                       ["F4", "2000-02-29", "8.0"]]), 1),
     "expected": SONUC([BA("B1", "2000-02-28", "12.5"), E("B2", "F2", "2100-02-28", "2100-03-01", "7", "1"),
                        E("B3", "F3", "2023-12-31", "2024-01-01", "9", "1"),
                        E("B4", "F4", "2000-02-29", "2000-02-29", "8", "0"), DA("F1", "2000-03-01", "12.5")])},
    {"id": "date-1900-02-29", "case": "invalid", "covers": ["leap-year"], "oracle": "sozlesme",
     "input": R(KUCUK_B, T(DC, [["F1", "2026-08-01", "5"], ["F2", "1900-02-29", "6"]]), 1)},
    {"id": "date-april-31", "case": "invalid", "covers": ["leap-year"], "oracle": "sozlesme",
     "input": R(T(BC, [["B1", "2026-04-31", "5"]]), KUCUK_D, 1)},
    {"id": "date-format", "case": "invalid", "oracle": "sozlesme",
     "input": R(T(BC, [["B1", "2026-8-01", "5"]]), KUCUK_D, 1)},
    # uçlar
    {"id": "contract-example-2", "case": "edge",
     "covers": ["leap-year", "shared-column-names", "sign-sensitive", "tie-earlier-book"],
     "oracle": "contract-example-2", "input": ORNEK2,
     "expected": SONUC([E("K1", "D1", "2024-03-01", "2024-02-29", "100", "-1"), DA("D2", "2024-03-02", "100"),
                        DA("D3", "2024-03-01", "-100")], OUT2)},
    {"id": "greedy-tie-no-backtrack", "case": "edge", "covers": ["greedy-no-backtrack", "tie-earlier-book"],
     "oracle": "greedy-tie-no-backtrack",
     "input": R(T(BC, [["B1", "2026-09-10", "100"], ["B2", "2026-09-14", "100"]]),
                T(DC, [["F1", "2026-09-12", "100"], ["F2", "2026-09-08", "100"]]), 2),
     "expected": SONUC([E("B1", "F1", "2026-09-10", "2026-09-12", "100", "2"), BA("B2", "2026-09-14", "100"),
                        DA("F2", "2026-09-08", "100")])},
    {"id": "one-to-one", "case": "edge", "covers": ["one-to-one"], "oracle": "one-to-one",
     "input": R(T(BC, [["B1", "2026-10-05", "60"], ["B2", "2026-10-05", "60"], ["B3", "2026-10-05", "60"]]),
                T(DC, [["F1", "2026-10-07", "60"], ["F2", "2026-10-05", "60"]]), 3),
     "expected": SONUC([E("B1", "F2", "2026-10-05", "2026-10-05", "60", "0"),
                        E("B2", "F1", "2026-10-05", "2026-10-07", "60", "2"), BA("B3", "2026-10-05", "60")])},
    {"id": "sign-zero-forms", "case": "edge", "covers": ["equal-decimal-forms", "sign-sensitive"],
     "oracle": "sign-zero-forms",
     "input": R(T(BC, [["B1", "2026-11-02", "-0"], ["B2", "2026-11-02", "100"], ["B3", "2026-11-02", "-100.5"]]),
                T(DC, [["F1", "2026-11-02", "-100"], ["F2", "2026-11-02", "0.00"], ["F3", "2026-11-02", "100.50"],
                       ["F4", "2026-11-03", "-100.50"]]), 1),
     "expected": SONUC([E("B1", "F2", "2026-11-02", "2026-11-02", "0", "0"), BA("B2", "2026-11-02", "100"),
                        E("B3", "F4", "2026-11-02", "2026-11-03", "-100.5", "1"),
                        DA("F1", "2026-11-02", "-100"), DA("F3", "2026-11-02", "100.5")])},
    {"id": "exact-ids", "case": "edge", "covers": ["exact-ids", "shared-column-names"], "oracle": "exact-ids",
     "input": R(T(["id", "tarih", "tutar"], [["B1", "2026-12-01", "10"], ["b1", "2026-12-01", "20"],
                                            [" B1", "2026-12-01", "30"]]),
                T(["id", "tarih", "tutar"], [["B1", "2026-12-01", "20"], ["f1", "2026-12-02", "10"]]), 1,
                bank_cols=("id", "tarih", "tutar"), book_cols=("id", "tarih", "tutar"), out=OUT_IDS),
     "expected": SONUC([E("B1", "f1", "2026-12-01", "2026-12-02", "10", "1"),
                        E("b1", "B1", "2026-12-01", "2026-12-01", "20", "0"), BA(" B1", "2026-12-01", "30")],
                       OUT_IDS)},
    {"id": "extra-columns-ignored", "case": "edge", "covers": ["equal-decimal-forms", "extra-columns-ignored"],
     "oracle": "extra-columns-ignored",
     "input": R(T(["aciklama", "tutar", "tarih", "ref"], [["", "45.10", "2026-04-15", "H-1"],
                                                          ["1,5 TL", "-3", "2026-04-16", "H-2"]]),
                T(["tarih", "fis", "not", "tutar"], [["2026-04-14", "Y-9", "2026-99-99", "45.1"],
                                                     ["2026-04-16", "Y-8", "", "-3.000"]]), 1),
     "expected": SONUC([E("H-1", "Y-9", "2026-04-15", "2026-04-14", "45.1", "-1"),
                        E("H-2", "Y-8", "2026-04-16", "2026-04-16", "-3", "0")])},
    # önkoşullar ve şema
    {"id": "book-id-duplicate", "case": "invalid", "oracle": "sozlesme", "input": ORNEK2_DUP},
    {"id": "bank-id-whitespace", "case": "invalid", "oracle": "sozlesme",
     "input": R(T(BC, [["  ", "2026-08-01", "5"]]), KUCUK_D, 1)},
    {"id": "book-id-empty", "case": "invalid", "oracle": "sozlesme",
     "input": R(KUCUK_B, T(DC, [["F1", "2026-08-01", "5"], ["", "2026-08-03", "9"]]), 1)},
    {"id": "bank-columns-not-distinct", "case": "invalid", "oracle": "sozlesme",
     "input": R(KUCUK_B, KUCUK_D, 1, bank_cols=("ref", "tarih", "tarih"))},
    {"id": "column-name-case", "case": "invalid", "oracle": "sozlesme",
     "input": R(KUCUK_B, KUCUK_D, 1, book_cols=("Fis", "tarih", "tutar"))},
    {"id": "out-column-whitespace", "case": "invalid", "oracle": "sozlesme",
     "input": R(KUCUK_B, KUCUK_D, 1, out=["durum", "banka_ref", "defter_fis", "banka_tarih", "defter_tarih",
                                          "tutar", "\t"])},
    {"id": "amount-plus-sign", "case": "invalid", "oracle": "sozlesme",
     "input": R(KUCUK_B, T(DC, [["F1", "2026-08-01", "+5"]]), 1)},
    {"id": "row-width", "case": "invalid", "oracle": "sozlesme",
     "input": R(KUCUK_B, T(DC, [["F1", "2026-08-01", "5"], ["F2", "2026-08-01"]]), 1)},
    {"id": "cell-not-string", "case": "invalid", "oracle": "sozlesme",
     "input": R(T(BC, [["B1", "2026-08-01", 5]]), KUCUK_D, 1)},
    {"id": "extra-field", "case": "invalid", "oracle": "sozlesme",
     "input": R(KUCUK_B, KUCUK_D, 1, description_column="aciklama")},
    {"id": "missing-field", "case": "invalid", "oracle": "sozlesme",
     "input": {k: v for k, v in R(KUCUK_B, KUCUK_D, 1).items() if k != "out_day_gap_column"}},
]
