from fabrika.sema import SUTUN_ADI, TABLO, TABLO_SONUC

AD = "table-running-total"
SURUM = "0.1.0"
GOMULU = ["tablo.py"]
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Append the exact running total of a decimal column, in row order and optionally restarted per group, "
            "as a new column of the shared table. Use it for cumulative quantities, balances and stock levels.")
GOVDE = (
    "`value_column` değerlerinin satır sırasıyla birikimli toplamını `output_column` adıyla tablonun sonuna ekler; "
    "`group_column` verilirse toplam her grupta ayrı birikir. Diğer sütunlar ve satır sırası değişmez. "
    "`group_column` isteğe bağlıdır ve `value_column` ile aynı olamaz.\n\n"
    "- Bir satırın sonucu: aynı seriden (grup yoksa bütün tablo; varsa aynı grup hücresi, birebir dizgi eşitliği) o "
    "satıra kadar, o satır dahil, gelen bütün değerlerin kesin toplamı. Gruplar araya karışabilir; her grup kendi "
    "ilk satırında sıfırdan başlar. Sıralama yapılmaz.\n"
    "- Negatif değerler kabul edilir; yuvarlama yoktur.\n"
    "- Yazım: toplam, o satıra kadar toplanan aynı seri hücrelerinin (o satır dahil) yazılı kesir basamağı sayısının "
    "en büyüğü kadar kesir basamağıyla yazılır (`1.5`, `2` → `1.5`, `3.5`; `2`, `1.25`, `1` → `2`, `3.25`, `4.25`). "
    "Negatif sıfır yazılmaz (`1.0`, `-1.0` → `1.0`, `0.0`).\n"
    "- Değerler ondalık metindir (`^-?[0-9]{1,32}(\\.[0-9]{1,8})?$`, nokta ayraç; `-0` sıfırdır ve çıkışta `-0` "
    "yazılmaz).\n\n"
    "Önkoşullar: bir ara toplam 32 tam basamağı aşarsa girdi geçersizdir. Her satır başlık genişliğindedir; adı "
    "geçen sütunlar tabloda vardır; `output_column` tabloda yoktur. Kurala uymayan tek bir hücre bütün girdiyi "
    "INVALID_INPUT yapar. Satırsız tablo: yalnız sütun adı eklenir.")
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False, "required": ["table", "value_column", "output_column"],
    "description": "Tablo, değer sütunu, yeni sütunun adı ve isteğe bağlı grup sütunu.",
    "properties": {"table": TABLO, "value_column": SUTUN_ADI, "output_column": SUTUN_ADI,
                   "group_column": SUTUN_ADI},
}
SONUC_SEMASI = TABLO_SONUC
BOLUMLER = ["grouped", "ungrouped"]
SINIRLAR = ["fraction-digits-max", "integer-digits-max", "no-rows"]
UCLAR = ["exact-group-match", "interleaved-groups", "leading-zeros", "negative-values", "negative-zero",
         "running-scale"]
KAPSAM = {
    "ungrouped": "Grup yok: bütün tablo tek seri; artı, eksi ve kesirli değerler.",
    "grouped": "İki grup araya karışık; her grup kendi toplamı ve kendi kesir basamağıyla.",
    "integer-digits-max": "32 tam basamaklı ara toplam (kesirli `N.99999999` dahil) geçerli; ayrı gruplarda N + N "
                          "toplanmaz. 10^32'ye ulaşan ara toplam, sonradan geri düşse de, INVALID_INPUT.",
    "fraction-digits-max": "8 kesir basamaklı değer geçerli; 9 kesir basamağı INVALID_INPUT.",
    "no-rows": "Satırsız tablo: yalnız sonuç sütun adı eklenir; grup sütunu yine tabloda olmalı.",
    "running-scale": "Kesir basamağı o satıra kadarki serinin en büyüğü; sonraki daha az basamaklı değer onu "
                     "düşürmez; gruplar birbirinin basamağını etkilemez.",
    "interleaved-groups": "Üç grup araya karışık; her grup ilk satırında sıfırdan başlar, satırlar sıralanmaz.",
    "exact-group-match": "Grup eşitliği birebir dizgi: `A`, `a`, `A ` ayrı; `1` ile `01` ayrı gruplardır.",
    "negative-values": "Eksi değerler toplamı düşürür, toplam eksiye ve sıfıra iner.",
    "negative-zero": "Sıfır toplam `-` ile yazılmaz: `-0` → `0`; `1.0`, `-1.0` → `0.0`; `-0.5`, `0.5` → `0.00`.",
    "leading-zeros": "Baştaki sıfırlar desene uyar ve değeri değiştirmez (`007`, `-002`); hücreler olduğu gibi kalır.",
}
ORNEK_GECERLI = "grouped"
ORNEK_GECERSIZ = "value-cell-empty"
OGRETI = ("Her satırın sonucu, kendi serisinde o satıra kadar gelen değerlerin kesin toplamıdır; seri grup yoksa "
          "bütün tablo, varsa aynı grup hücresi. Yazımda kesir basamağı, serinin o satıra kadarki en çok basamaklı "
          "hücresidir. Sıfır eksi işaretsiz yazılır; 32 tam basamağı aşan tek bir ara toplam ya da kurala uymayan "
          "tek bir hücre bütün girdiyi geçersiz kılar.")
KAYNAK = ("Birikimli (koşan) toplam tanımı: s_i = x_1 + … + x_i, gruplu biçimde her grup için ayrı (SQL "
          "`SUM(x) OVER (PARTITION BY g ORDER BY satır)` ile aynı anlam). Ölçek kuralı: ondalık toplamada sonucun "
          "üssü işlenen üslerinin küçüğüdür (General Decimal Arithmetic Specification). Beklenen toplamlar beceri "
          "koşusundan önce elle satır satır toplandı; yalnız aritmetik denetimi için `fractions.Fraction` ile "
          "karşılaştırıldı (beceri kodu değil). Ortak `fabrika/tablo.py` gömülü.")

N = "9" * 32
BEKLENEN_MD = """# Önceden belirlenmiş beklenen sonuçlar

Elle hesaplandı: her seri için satır satır toplandı; her satırda o seride o ana kadar görülen en çok kesir
basamağı kadar basamakla yazıldı. Sonuç ortak tablo sonucu `{"table": {...}}` biçimindedir; yeni sütun en sona
eklenir. Değer ve grup sütunu dışındaki sütunlara yalnız desene uyan değerler konuldu; bkz. sessiz noktalar.

N = 99999999999999999999999999999999 (32 dokuz).

## ungrouped
10 → 10 (0 basamak); +2.5 → 12.5 (1); +(-4) → 8.5 (1); +0.25 → 8.75 (2); +1 → 9.75 (2).

## grouped
depo A: 5 → 5; B: 3 → 3; A: +2 → 7; A: +1.5 → 8.5 (A'da 1 basamak); B: +4 → 7 (B'de 0 basamak).

## integer-digits-max
Grupsuz: N → N; +(-1) → 99999999999999999999999999999998; +1 → N; +0.99999999 → N.99999999 (tam kısım 32
basamak, 8 kesir).
Gruplu: A N → N; B N → N (A ile toplanmaz); A -N → 0; B -1 → 99999999999999999999999999999998.
Hemen dışı (INVALID_INPUT): N, 1 → 10^32; N, 1, -1 → ikinci ara toplam 10^32 (son toplam N olsa da);
-N, -1 → -10^32; N.5, 0.5 → 10^32; gruplu A N, B 1, A 1 → A'nın ara toplamı 10^32.

## fraction-digits-max
0.00000001 → 0.00000001; +0.00000002 → 0.00000003; +1 → 1.00000003.
Hemen dışı: `0.000000001` (9 kesir basamağı) → INVALID_INPUT.

## no-rows
columns [kod, miktar], rows [] → columns [kod, miktar, toplam], rows []; `group_column` kod ile de aynı.
Satırsız ama bilinmeyen `group_column` → INVALID_INPUT.

## running-scale
Grupsuz: 2 → 2 (0); +1.25 → 3.25 (2); +1 → 4.25 (2 kalır); +1.000 → 5.250 (3); +3 → 8.250 (3).
Gruplu: A 1.50 → 1.50; B 1 → 1; B 2 → 3 (B 0 basamak); A 1 → 2.50 (A 2 basamak).

## interleaved-groups
X 1 → 1; Y 10 → 10; Z 100 → 100; X 2 → 3; Z 200 → 300; Y 20 → 30; X 3 → 6.

## exact-group-match
A 1 → 1; a 10 → 10; `A ` 100 → 100; A 1000 → 1001; `1` 5 → 5; `01` 6 → 6; `1` 7 → 12.

## negative-values
5 → 5; -7.5 → -2.5; +2.5 → 0.0; -1 → -1.0.

## negative-zero
-0 → 0; +1.0 → 1.0; +(-1.0) → 0.0; +(-0.00) → 0.00; +(-0.5) → -0.50; +0.5 → 0.00.

## leading-zeros
007 → 7; +0.50 → 7.50; +(-002) → 5.50.

## Sessiz noktalar (vektör yazılmadı)
- Grup hücresi için kural yok: boş grup hücresi (`""`) geçerli bir grup mu.
- Değer ve grup sütunu dışındaki hücreler denetlenir mi.
- Desenin düzenli ifade lehçesi (sondaki satır sonu).
"""

T = lambda sutunlar, satirlar: {"columns": sutunlar, "rows": satirlar}  # noqa: E731
SONUC = lambda sutunlar, satirlar: {"table": T(sutunlar, satirlar)}  # noqa: E731
EK = lambda satirlar, sonuclar: [s + [r] for s, r in zip(satirlar, sonuclar)]  # noqa: E731


def RT(tablo, deger="miktar", cikti="toplam", grup=None):
    istek = {"table": tablo, "value_column": deger, "output_column": cikti}
    if grup is not None:
        istek["group_column"] = grup
    return istek


def DUZ(degerler, sonuclar):
    """Grupsuz: sütunlar kod, miktar; kod 1, 2, ..."""
    satirlar = [[str(i + 1), d] for i, d in enumerate(degerler)]
    return RT(T(["kod", "miktar"], satirlar)), SONUC(["kod", "miktar", "toplam"], EK(satirlar, sonuclar))


def GRUPLU(ciftler, sonuclar):
    """Gruplu: sütunlar depo, miktar."""
    satirlar = [[g, d] for g, d in ciftler]
    return RT(T(["depo", "miktar"], satirlar), grup="depo"), SONUC(["depo", "miktar", "toplam"],
                                                                  EK(satirlar, sonuclar))


def V(kimlik, durum, kapsam, kehanet, ikili):
    girdi, beklenen = ikili
    return {"id": kimlik, "case": durum, "covers": kapsam, "oracle": kehanet, "input": girdi, "expected": beklenen}


def G(kimlik, girdi, kapsam=()):
    return {"id": kimlik, "case": "invalid", "covers": list(kapsam), "oracle": "sozlesme", "input": girdi}


def DUZ_G(degerler):
    return DUZ(degerler, degerler)[0]


def GRUPLU_G(ciftler):
    return GRUPLU(ciftler, [c[1] for c in ciftler])[0]


KM = ["kod", "miktar"]
VEKTORLER = [
    V("ungrouped", "typical", ["ungrouped"], "ungrouped",
      DUZ(["10", "2.5", "-4", "0.25", "1"], ["10", "12.5", "8.5", "8.75", "9.75"])),
    V("grouped", "typical", ["grouped"], "grouped",
      GRUPLU([("A", "5"), ("B", "3"), ("A", "2"), ("A", "1.5"), ("B", "4")], ["5", "3", "7", "8.5", "7"])),
    # sınırlar
    V("integer-digits-max", "boundary", ["integer-digits-max", "ungrouped"], "integer-digits-max",
      DUZ([N, "-1", "1", "0.99999999"], [N, "9" * 31 + "8", N, N + ".99999999"])),
    V("integer-digits-max-grouped", "boundary", ["grouped", "integer-digits-max"], "integer-digits-max",
      GRUPLU([("A", N), ("B", N), ("A", "-" + N), ("B", "-1")], [N, N, "0", "9" * 31 + "8"])),
    G("integer-digits-over", DUZ_G([N, "1"]), ["integer-digits-max"]),
    G("integer-digits-over-intermediate", DUZ_G([N, "1", "-1"]), ["integer-digits-max"]),
    G("integer-digits-over-negative", DUZ_G(["-" + N, "-1"]), ["integer-digits-max"]),
    G("integer-digits-over-fraction-carry", DUZ_G([N + ".5", "0.5"]), ["integer-digits-max"]),
    G("integer-digits-over-in-group", GRUPLU_G([("A", N), ("B", "1"), ("A", "1")]), ["integer-digits-max"]),
    V("fraction-digits-max", "boundary", ["fraction-digits-max"], "fraction-digits-max",
      DUZ(["0.00000001", "0.00000002", "1"], ["0.00000001", "0.00000003", "1.00000003"])),
    G("fraction-digits-over", DUZ_G(["1", "0.000000001"]), ["fraction-digits-max"]),
    {"id": "no-rows", "case": "boundary", "covers": ["no-rows", "ungrouped"], "oracle": "no-rows",
     "input": RT(T(KM, [])), "expected": SONUC(KM + ["toplam"], [])},
    {"id": "no-rows-grouped", "case": "boundary", "covers": ["grouped", "no-rows"], "oracle": "no-rows",
     "input": RT(T(KM, []), grup="kod"), "expected": SONUC(KM + ["toplam"], [])},
    G("no-rows-unknown-group", RT(T(KM, []), grup="depo"), ["no-rows"]),
    G("no-rows-unknown-value", RT(T(KM, []), deger="adet"), ["no-rows"]),
    # uçlar
    V("running-scale", "edge", ["running-scale"], "running-scale",
      DUZ(["2", "1.25", "1", "1.000", "3"], ["2", "3.25", "4.25", "5.250", "8.250"])),
    V("running-scale-grouped", "edge", ["running-scale"], "running-scale",
      GRUPLU([("A", "1.50"), ("B", "1"), ("B", "2"), ("A", "1")], ["1.50", "1", "3", "2.50"])),
    V("interleaved-groups", "edge", ["interleaved-groups"], "interleaved-groups",
      GRUPLU([("X", "1"), ("Y", "10"), ("Z", "100"), ("X", "2"), ("Z", "200"), ("Y", "20"), ("X", "3")],
             ["1", "10", "100", "3", "300", "30", "6"])),
    V("exact-group-match", "edge", ["exact-group-match"], "exact-group-match",
      GRUPLU([("A", "1"), ("a", "10"), ("A ", "100"), ("A", "1000"), ("1", "5"), ("01", "6"), ("1", "7")],
             ["1", "10", "100", "1001", "5", "6", "12"])),
    V("negative-values", "edge", ["negative-values"], "negative-values",
      DUZ(["5", "-7.5", "2.5", "-1"], ["5", "-2.5", "0.0", "-1.0"])),
    V("negative-zero", "edge", ["negative-zero"], "negative-zero",
      DUZ(["-0", "1.0", "-1.0", "-0.00", "-0.5", "0.5"], ["0", "1.0", "0.0", "0.00", "-0.50", "0.00"])),
    V("leading-zeros", "edge", ["leading-zeros"], "leading-zeros",
      DUZ(["007", "0.50", "-002"], ["7", "7.50", "5.50"])),
    # önkoşullar ve şema
    G("value-cell-empty", DUZ_G(["1", ""])),
    G("value-not-decimal", DUZ_G(["1", "2", "abc"])),
    G("value-exponent", DUZ_G(["1e2"])),
    G("value-comma", DUZ_G(["1,5"])),
    G("unknown-value-column", RT(T(KM, [["1", "2"]]), deger="adet")),
    G("unknown-group-column", RT(T(KM, [["1", "2"]]), grup="depo")),
    G("group-equals-value", RT(T(KM, [["1", "2"]]), grup="miktar")),
    G("output-exists", RT(T(KM, [["1", "2"]]), cikti="kod")),
    G("group-column-empty-name", RT(T(KM, [["1", "2"]]), grup="")),
    G("group-column-null", {**RT(T(KM, [["1", "2"]])), "group_column": None}),
    G("row-width", RT(T(KM, [["1", "2"], ["3"]]))),
    G("missing-output-column", {"table": T(KM, [["1", "2"]]), "value_column": "miktar"}),
    G("extra-field", {**RT(T(KM, [["1", "2"]])), "order_by": "kod"}),
]
