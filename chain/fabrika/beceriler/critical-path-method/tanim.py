from fabrika.sema import SUTUN_ADI, TABLO, TABLO_SONUC

AD = "critical-path-method"
SURUM = "0.1.0"
GOMULU = ["tablo.py"]
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Compute CPM early and late start and finish, total float and critical flag for each activity from "
            "durations and finish-to-start predecessors, appended as six exact columns. Use it for project schedules.")
GOVDE = (
    "İş, süre ve bitiş-başlangıç öncül ilişkilerinden her işin en erken başlama/bitiş (ES, EF), en geç "
    "başlama/bitiş (LS, LF) zamanlarını, toplam bolluğunu ve kritik olup olmadığını kritik yol yöntemiyle (CPM) "
    "hesaplar; altı yeni sütunu en sona ekler.\n\n"
    "Girdi: `table`, `activity_column`, `duration_column`, `predecessors_column`; hepsi zorunlu, başka alan yok; "
    "üç sütun adı birebir dizgi eşitliğiyle birbirinden farklıdır.\n\n"
    "- Bir satır = bir iş. İş kimliği boş olmayan, birebir eşitlikle benzersiz metindir (harf duyarlı, kırpma yok; "
    "`\" \"` geçerli kimliktir); `;` içeremez; ondalık metin olarak denetlenmez.\n"
    "- Süre ondalık metin ve ≥ 0'dır; 0 süreli iş (kilometre taşı) geçerlidir. Birim girdidekidir; takvim hesabı "
    "yoktur.\n"
    "- Öncül hücresi `\"\"` ise öncül yoktur; değilse `;` ile bölünür, kırpılmaz (`\"A; B\"` → `A` ve `\" B\"`). "
    "Boş parça, bilinmeyen öncül ve kendine öncül geçersizdir; aynı kimlik bir hücrede iki kez yazılırsa bir kez "
    "sayılır. İlişki yalnız bitiş-başlangıçtır, gecikme yoktur (`\"A+2\"` bir kimlik olarak aranır). Döngü "
    "geçersizdir.\n"
    "- Hesap kesin ondalıkla: öncülsüz işte ES = 0, değilse öncüllerin EF en büyüğü; EF = ES + süre. "
    "T = bütün EF'lerin en büyüğü. Ardılsız işte LF = T, değilse ardılların LS en küçüğü; LS = LF − süre. "
    "`total_float` = LS − ES; `critical` bolluk tam 0 ise `\"true\"`, değilse `\"false\"`.\n"
    "- Yazım en kısa biçimdir (`4.50`→`4.5`, `6.0`→`6`), negatif sıfır yazılmaz. Yazılacak bir değerin tam kısmı "
    "32 basamağı aşarsa girdi geçersizdir.\n"
    "- Çıkış: girdi sütunları ve hücreleri değişmeden, sonuna `es`, `ef`, `ls`, `lf`, `total_float`, `critical`; "
    "satır sırası girdi sırasıdır. Bu altı ad girdi tablosunda bulunursa girdi geçersizdir. Satırsız tablo: yalnız "
    "altı ad eklenir.\n"
    "- Ondalık metin deseni `^-?[0-9]{1,32}(\\.[0-9]{1,8})?$` (nokta ayraç; `-0` sıfırdır).\n\n"
    "Önkoşullar: her satır başlık genişliğindedir; adı verilen üç sütun tabloda vardır; adı geçmeyen sütunlar "
    "denetlenmez ve olduğu gibi kopyalanır. Kurala uymayan tek bir hücre bütün girdiyi INVALID_INPUT yapar.")
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False,
    "required": ["table", "activity_column", "duration_column", "predecessors_column"],
    "description": "İş tablosu; iş kimliği, süre ve öncül sütunlarının adları.",
    "properties": {
        "table": TABLO, "activity_column": SUTUN_ADI, "duration_column": SUTUN_ADI,
        "predecessors_column": SUTUN_ADI,
    },
}
SONUC_SEMASI = TABLO_SONUC
BOLUMLER = ["multiple-finish", "no-predecessors", "single-finish"]
SINIRLAR = ["float-zero", "fraction-digits-max", "integer-digits-max", "no-rows", "zero-duration"]
UCLAR = ["column-name-exact", "cycle-detection", "duplicate-predecessor", "exact-identity", "lag-as-identity",
         "negative-zero", "numeric-text-identity", "row-order", "shortest-form", "unvalidated-columns"]
KAPSAM = {
    "multiple-finish": "Birden çok ardılsız iş: hepsinde LF = T; T'den önce biten bitiş işi bolluk alır.",
    "no-predecessors": "Hiçbir işin öncülü yok: hepsi 0'da başlar, T en uzun süredir.",
    "single-finish": "Tek bitiş işi; ayrılan ve birleşen yollar, ardılların en küçük LS'i.",
    "float-zero": "Bolluk tam 0 → `true`; `0.00000001` → `false`.",
    "fraction-digits-max": "8 kesir basamaklı süreler geçerli; 9 kesir basamaklı süre INVALID_INPUT.",
    "integer-digits-max": "32 basamaklı EF/LF geçerli; bir toplam 10^32 olursa INVALID_INPUT.",
    "no-rows": "Satırsız tablo: altı ad eklenir; çıkış adı tabloda varsa INVALID_INPUT.",
    "zero-duration": "0 süreli başlangıç/bitiş kilometre taşları geçerli; `-0.00000001` süre INVALID_INPUT.",
    "column-name-exact": "`is` ile `is ` ayrı sütunlardır; `ES` sütunu `es` çıkış adıyla çakışmaz; aynı ad iki "
                         "alana verilirse INVALID_INPUT.",
    "cycle-detection": "Elmas (iki yol aynı işte birleşir) döngü değildir; A↔B ve A→C→D→A INVALID_INPUT.",
    "duplicate-predecessor": "`A;A` ve `A;B;A` öncül hücreleri yinelenmeyi bir kez sayar.",
    "exact-identity": "`A` ile `a`, `\" B\"` ile `B` ayrı işlerdir; `\" \"` geçerli kimliktir; `A; B` kırpılmaz.",
    "lag-as-identity": "`A+2` gecikme değil kimliktir: o adlı iş varsa geçerli, yoksa INVALID_INPUT.",
    "negative-zero": "`-0` ve `-0.0` süreleri 0'dır; sonuçlarda `-0` yazılmaz.",
    "numeric-text-identity": "`1`, `01`, `1.0`, `0`, `-0` kimlikleri metin olarak ayrı işlerdir.",
    "row-order": "Öncül ardılından sonraki satırda olabilir; satır sırası korunur.",
    "shortest-form": "`2.50`, `007.50`, `0.250` süreleri: sonuçlar en kısa biçimde, girdi hücreleri aynen.",
    "unvalidated-columns": "Adı geçmeyen sütunlardaki boş ya da `;` içeren hücreler denetlenmez, kopyalanır; "
                           "iş sütunu ilk sütun olmak zorunda değildir.",
}
ORNEK_GECERLI = "contract-example-1"
ORNEK_GECERSIZ = "cycle-three"
OGRETI = ("İleri geçişte her iş öncüllerinin en geç bittiği anda başlar; proje süresi en büyük bitiştir. Geri "
          "geçişte her iş ardıllarının en erken geç-başlamasında bitmek zorundadır; ardılsız işler proje sonunda "
          "biter. Geç ve erken başlama farkı toplam bolluktur; bolluğu tam sıfır olan işler kritiktir. Kimlikler "
          "birebir metindir; öncül hücresi `;` ile bölünür ve kırpılmaz; döngü ya da tanımsız öncül bütün girdiyi "
          "reddeder.")
KAYNAK = ("CPM ileri/geri geçiş tanımları ve toplam bolluk (total float) tanımı; kamu malı ABD GAO Schedule "
          "Assessment Guide (GAO-16-89G). Beklenen satırlar beceri koşusundan önce elle, iş iş ileri ve geri "
          "geçişle bulundu; yalnız aritmetik denetimi için EF = ES + süre, LS = LF − süre ve bolluk eşitlikleri "
          "`decimal` ile ayrıca karşılaştırıldı (beceri kodu değil). Ortak `fabrika/tablo.py` gömülü.")

N = "9" * 32
ALTI = "6" + "0" * 31
UCDOKUZ = "3" + "9" * 31
N_YARIM = "9" * 31 + "8.5"

BEKLENEN_MD = f"""# Önceden belirlenmiş beklenen sonuçlar

Elle hesaplandı. İleri geçiş: öncülsüz iş ES 0, öncüllü iş ES = öncüllerin EF en büyüğü, EF = ES + süre;
T = EF'lerin en büyüğü. Geri geçiş: ardılsız iş LF = T, ardıllı iş LF = ardılların LS en küçüğü, LS = LF − süre.
Bolluk TF = LS − ES (= LF − EF); TF tam 0 ise critical `true`. Her satır (ES, EF, LS, LF, TF, critical) olarak
yazıldı; sonuç sütunları girdi sütunlarının ardından es, ef, ls, lf, total_float, critical.

Biçim (fabrika ortak kuralı): sonuç `{{"table": {{...}}}}`; girdi hücreleri aynen kalır (`2.00`, `007.50`, `-0`).
Sütun adları, aksi yazılmadıkça: is, sure, oncul.

Sözleşmenin sessiz kaldığı noktalar (bu noktaları sınayan vektör yazılmadı):
- İş kimliğinde `;` dışındaki denetim karakterleri, satır sonu ya da Unicode normalleştirme için ayrı kural yok.
- Aynı girdide birden çok kural ihlali varsa hangisinin bildirileceği yazılmamış; hata kodu tek olduğu için
  vektörler tek ihlal taşır.
- `critical` ve diğer çıkış adlarının harf duyarlılığı yalnız genel "sütun adları birebir eşleşir" kuralından
  çıkar; `ES` sütunlu vektör bu genel kurala dayanır.
- Tam sayı alanı yoktur; JSON `2.0` tuzağı bu beceride doğmaz (bütün sayılar metin hücresidir).

## contract-example-1
Sözleşme örnek 1'in aynısı. A 0,3,0,3,0; B 3,5,6.5,8.5,3.5; C 3,7,3,7,0; D 7,8,8.5,9.5,1.5; E 7,9.5,7,9.5,0.
T = 9.5; D ve E bitiş işi; C'nin LF'i min(8.5, 7) = 7.

## contract-example-2
Sözleşme örnek 2'nin aynısı (topolojik olmayan sıra, `A;A`, `2.00`). END 3.25,3.25,3.25,3.25,0;
A 0,1.25,0,1.25,0; B 1.25,3.25,1.25,3.25,0; C 0,0.5,2.75,3.25,2.75 (false).

## contract-example-3
Satırsız tablo → columns [is, sure, oncul, es, ef, ls, lf, total_float, critical], rows [].
Geçersiz taraf: satırsız tabloda `lf` sütunu → INVALID_INPUT.

## burst-merge
A 4 ""; B 6 A; C 3 A; D 2 C; E 5 B;D; F 1 E.
İleri: A 0–4; B 4–10; C 4–7; D 7–9; E max(10, 9) = 10–15; F 15–16. T = 16.
Geri: F LF 16 LS 15; E LF 15 LS 10; D LF 10 LS 8; C LF 8 LS 5; B LF 10 LS 4; A LF min(4, 5) = 4, LS 0.
TF: A 0, B 0, C 1, D 1, E 0, F 0. Kritik A–B–E–F.

## no-predecessors
X 2, Y 5, Z 0, hepsi öncülsüz ve ardılsız. T = 5; hepsinde LF 5.
X 0,2,3,5,3 false; Y 0,5,0,5,0 true; Z 0,0,5,5,5 false.

## isolated-activity
A 3 ""; B 4 A; Z 2 "". T = 7. A 0,3,0,3,0; B 3,7,3,7,0; Z 0,2,5,7,5 false (bitiş işi, T'den önce biter).

## float-zero
A 1 ""; B 0.99999999 ""; C 0 A;B. İleri: C ES max(1, 0.99999999) = 1, EF 1; T = 1.
A 0,1,0,1,0 true; B 0,0.99999999,0.00000001,1,0.00000001 false; C 1,1,1,1,0 true.

## fraction-digits-max
A 0.00000001 ""; B 0.12345678 A; C 0.5 "". İleri: A 0–0.00000001; B 0.00000001–0.12345679; C 0–0.5. T = 0.5.
Geri: B LF 0.5, LS 0.5 − 0.12345678 = 0.37654322; A LF 0.37654322, LS 0.37654321; C LF 0.5, LS 0.
TF: A 0.37654321, B 0.37654322 − 0.00000001 = 0.37654321, C 0.
Geçersiz taraf: süre `0.000000001` (9 kesir basamağı) → INVALID_INPUT.

## integer-digits-max
N = {N} (32 dokuz). A {ALTI} (6·10^31) ""; B {UCDOKUZ} (4·10^31 − 1) A; X 0.5 "".
İleri: A 0–6·10^31; B 6·10^31–N (6·10^31 + 4·10^31 − 1 = 10^32 − 1 = N, 32 basamak); X 0–0.5. T = N.
Geri: B LF N LS 6·10^31; A LF 6·10^31 LS 0; X LF N, LS N − 0.5 = {N_YARIM}, TF aynı.
Geçersiz taraf: A N ""; B 1 A → EF(B) = 10^32 (33 basamak) → INVALID_INPUT.

## milestones
S 0 ""; A 3 S; F 0 A. S 0,0,0,0,0; A 0,3,0,3,0; F 3,3,3,3,0; hepsi true.
Geçersiz taraf: süre `-0.00000001` → INVALID_INPUT.

## reversed-chain
Satır sırası C 4 B; B 3 A; A 2 "". A 0,2,0,2,0; B 2,5,2,5,0; C 5,9,5,9,0; satırlar C, B, A sırasıyla kalır.

## split-without-trim
A 2 ""; `" B"` 3 ""; C 1 `A; B` → öncüller `A` ve `" B"`. C ES max(2, 3) = 3, EF 4; T = 4.
A 0,2,1,3,1 false; `" B"` 0,3,0,3,0 true; C 3,4,3,4,0 true.
Geçersiz taraf: işler A, B (boşluksuz), C `A; B` → `" B"` yok → INVALID_INPUT.

## case-and-space-identity
A 5 ""; a 1 ""; X 1 a; `" "` 2 ""; P 1 `" "`. T = 5.
A 0,5,0,5,0 true. X 1,2,4,5,3 false; a LF 4, LS 3 → 0,1,3,4,3 false. P 2,3,4,5,2 false; `" "` LF 4 LS 2 →
0,2,2,4,2 false.

## numeric-text-identity
`1` 2 ""; `01` 3 `1`; `1.0` 1 `01`; `0` 4 ""; `-0` 1 `0`. Kimlikler metin; `1` ≠ `01` ≠ `1.0`, `0` ≠ `-0`.
İleri: 1 0–2; 01 2–5; 1.0 5–6; 0 0–4; -0 4–5. T = 6.
Geri: 1.0 LF 6 LS 5; 01 LF 5 LS 2; 1 LF 2 LS 0; -0 LF 6 LS 5; 0 LF 5 LS 1.
TF: 1, 01, 1.0 → 0; 0 → 1; -0 → 1.

## lag-as-identity
A 2 ""; `A+2` 1 A; B 3 `A+2`. A 0,2,0,2,0; A+2 2,3,2,3,0; B 3,6,3,6,0; hepsi true.
Geçersiz taraf: `A+2` adlı iş yokken B'nin öncülü `A+2` → INVALID_INPUT.

## diamond
A 1 ""; B 2 A; C 2 A; D 1 B;C. A 0,1,0,1,0; B 1,3,1,3,0; C 1,3,1,3,0; D 3,4,3,4,0. İki kritik yol A–B–D ve
A–C–D; D iki yoldan ulaşılır ama döngü yoktur.
Geçersiz taraf: A↔B (A öncülü B, B öncülü A) ve sözleşme örnek 4'teki A→C→D→A.

## shortest-form
A `2.50` ""; B `1.50` A; C `007.50` ""; D `0.250` C.
İleri: A 0–2.5; B 2.5–4; C 0–7.5; D 7.5–7.75. T = 7.75.
Geri: B LF 7.75 LS 6.25; A LF 6.25 LS 3.75; D LF 7.75 LS 7.5; C LF 7.5 LS 0.
A 0,2.5,3.75,6.25,3.75; B 2.5,4,6.25,7.75,3.75; C 0,7.5,0,7.5,0; D 7.5,7.75,7.5,7.75,0.

## negative-zero
S `-0` ""; A 2 S; B `-0.0` A. S 0,0,0,0,0; A 0,2,0,2,0; B 2,2,2,2,0; hepsi true, `-0` yazılmaz.

## unvalidated-columns
Sütunlar not, oncul, sure, is (iş sütunu sonda). A 3 ""; B 2 A; C 1.5 "". `not` hücreleri `""`, `abc;;`, `-`
denetlenmez. T = 5. A 0,3,0,3,0; B 3,5,3,5,0; C 0,1.5,3.5,5,3.5 false.

## column-name-exact
Sütunlar is, `is `, sure, oncul, ES; activity_column `is `. A 1 ""; B 2 A. A 0,1,0,1,0; B 1,3,1,3,0.
`is` ve `ES` adı geçmeyen sütunlardır; `ES` ile `es` farklı addır.
Geçersiz taraf: activity_column ve duration_column ikisi de `x` → INVALID_INPUT.

## duplicate-predecessor
A 2 ""; B 1 ""; C 3 `A;B;A` (= A;B). C ES 2 EF 5; T = 5.
A 0,2,0,2,0 true; B 0,1,1,2,1 false; C 2,5,2,5,0 true.
"""

T = lambda sutunlar, satirlar: {"columns": sutunlar, "rows": satirlar}  # noqa: E731
ISO = ["is", "sure", "oncul"]
CIKIS = ["es", "ef", "ls", "lf", "total_float", "critical"]


def CPM(satirlar, sutunlar=ISO, a="is", d="sure", p="oncul"):
    return {"table": T(sutunlar, [list(s) for s in satirlar]), "activity_column": a, "duration_column": d,
            "predecessors_column": p}


def GEC(vid, case, covers, satirlar, sonuclar, sutunlar=ISO, a="is", d="sure", p="oncul", oracle=None):
    sonuc = []
    for s, r in zip(satirlar, sonuclar):
        es, ef, ls, lf, tf = r
        sonuc.append(list(s) + [es, ef, ls, lf, tf, "true" if tf == "0" else "false"])
    return {"id": vid, "case": case, "covers": covers, "oracle": oracle or vid,
            "input": CPM(satirlar, sutunlar, a, d, p), "expected": {"table": T(sutunlar + CIKIS, sonuc)}}


def RED(vid, girdi, covers=()):
    return {"id": vid, "case": "invalid", "covers": list(covers), "oracle": "sozlesme", "input": girdi}


O1 = [("A", "3", ""), ("B", "2", "A"), ("C", "4", "A"), ("D", "1", "B;C"), ("E", "2.5", "C")]


def O1_DEGIS(i, satir):
    s = list(O1)
    s[i] = satir
    return CPM(s)


VEKTORLER = [
    GEC("contract-example-1", "typical", ["multiple-finish"], O1,
        [("0", "3", "0", "3", "0"), ("3", "5", "6.5", "8.5", "3.5"), ("3", "7", "3", "7", "0"),
         ("7", "8", "8.5", "9.5", "1.5"), ("7", "9.5", "7", "9.5", "0")]),
    GEC("contract-example-2", "typical", ["duplicate-predecessor", "row-order", "shortest-form", "single-finish"],
        [("END", "0", "B;C", ""), ("A", "1.25", "", "kazı"), ("B", "2.00", "A;A", ""), ("C", "0.5", "", "")],
        [("3.25", "3.25", "3.25", "3.25", "0"), ("0", "1.25", "0", "1.25", "0"), ("1.25", "3.25", "1.25", "3.25", "0"),
         ("0", "0.5", "2.75", "3.25", "2.75")], sutunlar=["id", "d", "pre", "not"], a="id", d="d", p="pre"),
    GEC("contract-example-3", "boundary", ["no-rows"], [], []),
    GEC("burst-merge", "typical", ["single-finish"],
        [("A", "4", ""), ("B", "6", "A"), ("C", "3", "A"), ("D", "2", "C"), ("E", "5", "B;D"), ("F", "1", "E")],
        [("0", "4", "0", "4", "0"), ("4", "10", "4", "10", "0"), ("4", "7", "5", "8", "1"), ("7", "9", "8", "10", "1"),
         ("10", "15", "10", "15", "0"), ("15", "16", "15", "16", "0")]),
    GEC("no-predecessors", "typical", ["multiple-finish", "no-predecessors", "zero-duration"],
        [("X", "2", ""), ("Y", "5", ""), ("Z", "0", "")],
        [("0", "2", "3", "5", "3"), ("0", "5", "0", "5", "0"), ("0", "0", "5", "5", "5")]),
    GEC("isolated-activity", "typical", ["multiple-finish"], [("A", "3", ""), ("B", "4", "A"), ("Z", "2", "")],
        [("0", "3", "0", "3", "0"), ("3", "7", "3", "7", "0"), ("0", "2", "5", "7", "5")]),
    # sınırlar
    GEC("float-zero", "boundary", ["float-zero"], [("A", "1", ""), ("B", "0.99999999", ""), ("C", "0", "A;B")],
        [("0", "1", "0", "1", "0"), ("0", "0.99999999", "0.00000001", "1", "0.00000001"), ("1", "1", "1", "1", "0")]),
    GEC("fraction-digits-max", "boundary", ["fraction-digits-max"],
        [("A", "0.00000001", ""), ("B", "0.12345678", "A"), ("C", "0.5", "")],
        [("0", "0.00000001", "0.37654321", "0.37654322", "0.37654321"),
         ("0.00000001", "0.12345679", "0.37654322", "0.5", "0.37654321"), ("0", "0.5", "0", "0.5", "0")]),
    GEC("integer-digits-max", "boundary", ["integer-digits-max"], [("A", ALTI, ""), ("B", UCDOKUZ, "A"), ("X", "0.5", "")],
        [("0", ALTI, "0", ALTI, "0"), (ALTI, N, ALTI, N, "0"), ("0", "0.5", N_YARIM, N, N_YARIM)]),
    GEC("milestones", "boundary", ["zero-duration"], [("S", "0", ""), ("A", "3", "S"), ("F", "0", "A")],
        [("0", "0", "0", "0", "0"), ("0", "3", "0", "3", "0"), ("3", "3", "3", "3", "0")]),
    # uçlar
    GEC("reversed-chain", "edge", ["row-order", "single-finish"], [("C", "4", "B"), ("B", "3", "A"), ("A", "2", "")],
        [("5", "9", "5", "9", "0"), ("2", "5", "2", "5", "0"), ("0", "2", "0", "2", "0")]),
    GEC("split-without-trim", "edge", ["exact-identity"], [("A", "2", ""), (" B", "3", ""), ("C", "1", "A; B")],
        [("0", "2", "1", "3", "1"), ("0", "3", "0", "3", "0"), ("3", "4", "3", "4", "0")]),
    GEC("case-and-space-identity", "edge", ["exact-identity"],
        [("A", "5", ""), ("a", "1", ""), ("X", "1", "a"), (" ", "2", ""), ("P", "1", " ")],
        [("0", "5", "0", "5", "0"), ("0", "1", "3", "4", "3"), ("1", "2", "4", "5", "3"), ("0", "2", "2", "4", "2"),
         ("2", "3", "4", "5", "2")]),
    GEC("numeric-text-identity", "edge", ["numeric-text-identity"],
        [("1", "2", ""), ("01", "3", "1"), ("1.0", "1", "01"), ("0", "4", ""), ("-0", "1", "0")],
        [("0", "2", "0", "2", "0"), ("2", "5", "2", "5", "0"), ("5", "6", "5", "6", "0"), ("0", "4", "1", "5", "1"),
         ("4", "5", "5", "6", "1")]),
    GEC("lag-as-identity", "edge", ["lag-as-identity"], [("A", "2", ""), ("A+2", "1", "A"), ("B", "3", "A+2")],
        [("0", "2", "0", "2", "0"), ("2", "3", "2", "3", "0"), ("3", "6", "3", "6", "0")]),
    GEC("diamond", "edge", ["cycle-detection"], [("A", "1", ""), ("B", "2", "A"), ("C", "2", "A"), ("D", "1", "B;C")],
        [("0", "1", "0", "1", "0"), ("1", "3", "1", "3", "0"), ("1", "3", "1", "3", "0"), ("3", "4", "3", "4", "0")]),
    GEC("shortest-form", "edge", ["shortest-form"],
        [("A", "2.50", ""), ("B", "1.50", "A"), ("C", "007.50", ""), ("D", "0.250", "C")],
        [("0", "2.5", "3.75", "6.25", "3.75"), ("2.5", "4", "6.25", "7.75", "3.75"), ("0", "7.5", "0", "7.5", "0"),
         ("7.5", "7.75", "7.5", "7.75", "0")]),
    GEC("negative-zero", "edge", ["negative-zero", "zero-duration"], [("S", "-0", ""), ("A", "2", "S"), ("B", "-0.0", "A")],
        [("0", "0", "0", "0", "0"), ("0", "2", "0", "2", "0"), ("2", "2", "2", "2", "0")]),
    GEC("unvalidated-columns", "edge", ["unvalidated-columns"],
        [("", "", "3", "A"), ("abc;;", "A", "2", "B"), ("-", "", "1.5", "C")],
        [("0", "3", "0", "3", "0"), ("3", "5", "3", "5", "0"), ("0", "1.5", "3.5", "5", "3.5")],
        sutunlar=["not", "oncul", "sure", "is"]),
    GEC("column-name-exact", "edge", ["column-name-exact"], [("x", "A", "1", "", ""), ("y", "B", "2", "A", "9")],
        [("0", "1", "0", "1", "0"), ("1", "3", "1", "3", "0")], sutunlar=["is", "is ", "sure", "oncul", "ES"], a="is "),
    GEC("duplicate-predecessor", "edge", ["duplicate-predecessor"], [("A", "2", ""), ("B", "1", ""), ("C", "3", "A;B;A")],
        [("0", "2", "0", "2", "0"), ("0", "1", "1", "2", "1"), ("2", "5", "2", "5", "0")]),
    # geçersiz
    RED("cycle-three", O1_DEGIS(0, ("A", "3", "D")), ["cycle-detection"]),
    RED("cycle-two", CPM([("A", "1", "B"), ("B", "1", "A"), ("C", "1", "")]), ["cycle-detection"]),
    RED("unknown-predecessor", O1_DEGIS(1, ("B", "2", "X"))),
    RED("self-predecessor", O1_DEGIS(1, ("B", "2", "B"))),
    RED("empty-part-trailing", O1_DEGIS(1, ("B", "2", "A;"))),
    RED("duplicate-identity", O1_DEGIS(4, ("A", "2.5", "")), ["exact-identity"]),
    RED("identity-semicolon", O1_DEGIS(4, ("E;1", "2.5", "C"))),
    RED("empty-identity", O1_DEGIS(4, ("", "2.5", "C"))),
    RED("duration-negative", O1_DEGIS(4, ("E", "-0.00000001", "C")), ["zero-duration"]),
    RED("duration-empty", O1_DEGIS(4, ("E", "", "C"))),
    RED("duration-comma", O1_DEGIS(4, ("E", "2,5", "C"))),
    RED("duration-nine-fraction", O1_DEGIS(4, ("E", "0.000000001", "C")), ["fraction-digits-max"]),
    RED("result-overflow", CPM([("A", N, ""), ("B", "1", "A")]), ["integer-digits-max"]),
    RED("output-column-present", CPM([("A", "3", "", "")], sutunlar=ISO + ["critical"])),
    RED("no-rows-output-column", CPM([], sutunlar=ISO + ["lf"]), ["no-rows"]),
    RED("same-column-names", CPM([("5", ""), ("7", "")], sutunlar=["x", "p"], a="x", d="x", p="p"),
        ["column-name-exact"]),
    RED("split-space-unknown", CPM([("A", "2", ""), ("B", "3", ""), ("C", "1", "A; B")]), ["exact-identity"]),
    RED("lag-unknown", CPM([("A", "2", ""), ("B", "3", "A+2")]), ["lag-as-identity"]),
    RED("extra-field", {**CPM(O1), "start": "0"}),
]
