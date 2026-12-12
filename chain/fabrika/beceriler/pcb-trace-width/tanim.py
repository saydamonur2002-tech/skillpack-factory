from fabrika.sema import ONDALIK, SUTUN_ADI, TABLO, TABLO_SONUC

AD = "pcb-trace-width"
SURUM = "0.1.0"
GOMULU = ["tablo.py"]
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Compute the required PCB conductor width in mil and mm per row from current, allowed temperature rise, "
            "copper thickness and layer with the IPC-2221 curve fit, and append both as new columns of the shared table.")
GOVDE = (
    "Her satırda akım, izin verilen sıcaklık artışı, bakır kalınlığı ve katman türünden IPC-2221 eğri uydurma "
    "formülüyle (I = k·ΔT^0.44·A^0.725; dış katman k = 0.048, iç katman k = 0.024) gereken iletken iz genişliğini "
    "hesaplar ve `width_mil`, `width_mm` adlı iki yeni sütun olarak tablonun sonuna ekler. Diğer sütunlar ve satır "
    "sırası değişmez.\n\n"
    "Girdi: `table`, `current` (A), `temp_rise` (°C), `copper_thickness_um` (µm), `layer` ve `decimals` (0–8); "
    "her parametre `{\"column\": ad}` ya da `{\"constant\": değer}` nesnesidir (tam olarak bir alan); başka alan "
    "yoktur. Sayısal değerler ondalık metindir (`^-?[0-9]{1,32}(\\.[0-9]{1,8})?$`, nokta ayraç; `-0` sıfırdır). "
    "`layer` birebir, harf duyarlı `external` ya da `internal` metnidir.\n\n"
    "Geçerlilik aralığı (sınırlar dahil): 0 < I ≤ 35, 10 ≤ ΔT ≤ 100, 17.5 ≤ t ≤ 105 ve yuvarlanmamış genişlik "
    "W50 ≤ 400 mil. Aralık dışı satır INVALID_INPUT'tur. Sabitler satır olmasa da doğrulanır; dört parametre de "
    "sabitse 400 mil sınırı da satırsız denetlenir.\n\n"
    "Hesap yolu: prec=50, ROUND_HALF_EVEN bağlamında sırasıyla ln I, ln k, ln ΔT, 0.44·ln ΔT, fark, 0.725'e bölme, "
    "exp (kesit A, mil²), ×25.4, t'ye bölme (W50, mil), ×0.0254 (M50, mm). `width_mil` W50'den, `width_mm` M50'den "
    "`decimals` kesir basamağına yarımda sıfırdan uzağa yuvarlanır ve tam o kadar kesir basamağıyla yazılır "
    "(`decimals` 0 ise nokta yok). Yuvarlanmış sonucun sıfır olması geçerlidir.\n\n"
    "Önkoşullar: `column` adları tabloda var ve birbirinden farklı; `width_mil` ya da `width_mm` tabloda yok "
    "(satır olmasa da; harf farkı çakışma sayılmaz); her satır başlık genişliğinde. Adı geçmeyen sütunlar "
    "denetlenmez. Kurala uymayan tek bir hücre bütün girdiyi INVALID_INPUT yapar. Satırsız tablo: yalnız iki "
    "sütun adı eklenir.")
SAYI = {"oneOf": [
    {"type": "object", "additionalProperties": False, "required": ["column"], "properties": {"column": SUTUN_ADI}},
    {"type": "object", "additionalProperties": False, "required": ["constant"],
     "properties": {"constant": {"type": "string", "pattern": ONDALIK}}}]}
KATMAN = {"oneOf": [
    {"type": "object", "additionalProperties": False, "required": ["column"], "properties": {"column": SUTUN_ADI}},
    {"type": "object", "additionalProperties": False, "required": ["constant"],
     "properties": {"constant": {"enum": ["external", "internal"]}}}]}
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False,
    "required": ["table", "current", "temp_rise", "copper_thickness_um", "layer", "decimals"],
    "description": "Tablo; akım (A), sıcaklık artışı (°C), bakır kalınlığı (µm) ve katman, her biri sütun ya da "
                   "sabit; kesir basamağı.",
    "properties": {
        "table": TABLO, "current": SAYI, "temp_rise": SAYI, "copper_thickness_um": SAYI, "layer": KATMAN,
        "decimals": {"type": "integer", "minimum": 0, "maximum": 8},
    },
}
SONUC_SEMASI = TABLO_SONUC
BOLUMLER = ["all-column", "all-constant", "mixed-column-constant"]
SINIRLAR = ["current-range", "decimals-range", "fraction-digits-max", "no-rows", "temp-rise-range",
            "thickness-range", "width-limit"]
UCLAR = ["duplicate-rows", "equal-decimal-forms", "layer-text-exact", "name-rules", "rounds-to-zero",
         "unreferenced-cells", "width-mm-from-unrounded"]
KAPSAM = {
    "all-constant": "Dört parametre sabit: 1 A, 10 °C, 35 µm, dış katman → 11.83 mil, 0.30 mm.",
    "all-column": "Dört parametre sütundan; iç ve dış katman, satırdan satıra farklı değerler.",
    "mixed-column-constant": "Akım ve sıcaklık artışı sütundan, kalınlık ve katman sabit; aynı ağ adı iki "
                             "satırda.",
    "current-range": "I = 35 ve 0.00000001 geçerli; 0, -0 ve 35.00000001 INVALID_INPUT.",
    "temp-rise-range": "ΔT = 10 ve 100 geçerli; 9.99999999 ve 100.00000001 (satırsız 5 de) INVALID_INPUT.",
    "thickness-range": "t = 17.5 ve 105 µm geçerli; 17.49999999 ve 105.00000001 INVALID_INPUT.",
    "width-limit": "W50 = 399.9999996… (I = 12.84338846) geçerli, `400.00` yazılır; I = 12.84338847 ile "
                   "W50 = 400.00000004 > 400 INVALID_INPUT (yuvarlanmış değer 400.00 olsa da); bir satırda 15 A ve "
                   "dört sabitle satırsız 15 A da INVALID_INPUT.",
    "decimals-range": "`decimals` 0 (noktasız) ve 8 geçerli; 9 ve -1 INVALID_INPUT.",
    "fraction-digits-max": "8 kesir basamaklı I, ΔT ve t kesin işlenir; 9 kesir basamağı INVALID_INPUT.",
    "no-rows": "Satırsız tablo: yalnız `width_mil`, `width_mm` eklenir; sabit ΔT 5, `inner` katman ve tabloda "
               "`width_mm` adı satırsızken de INVALID_INPUT.",
    "layer-text-exact": "Katman hücresi `External` ya da boş metin INVALID_INPUT (birebir, harf duyarlı).",
    "width-mm-from-unrounded": "`width_mm` M50'den yuvarlanır: 5.71 mil → 0.14 mm (0.1450… değil 0.14498…), "
                               "13.58 mil → 0.35 mm.",
    "rounds-to-zero": "Çok küçük akımda W50 > 0 ama yuvarlanmış değer `0.00`; 0.19 mil iken mm `0.00`.",
    "equal-decimal-forms": "`01.0`, `010`, `035.00000000`, 32 basamaklı `000…01` değerleriyle hesaplanır; "
                           "hücreler olduğu gibi kalır.",
    "name-rules": "Yalnız boşluktan oluşan ad (`\" \"`) geçerli sütundur; `I` ile `i` ayrı; tabloda `Width_mil`, "
                  "`width_MM` çakışma sayılmaz.",
    "unreferenced-cells": "Adı geçmeyen sütundaki boş ve harfli hücreler denetlenmez, aynen taşınır.",
    "duplicate-rows": "Aynı ağ adı iki satırda: satırlar bağımsız hesaplanır, birleştirilmez.",
}
ORNEK_GECERLI = "all-constant"
ORNEK_GECERSIZ = "width-limit-over"
OGRETI = ("IPC-2221 eğrisi I = k·ΔT^0.44·A^0.725 kesit alanı A için logaritmayla çözülür; genişlik A'nın bakır "
          "kalınlığına (mil) bölümüdür. Bütün adımlar 50 basamaklı ondalık bağlamda sözleşmedeki sırayla yapılır ve "
          "yalnız sonda yarımda sıfırdan uzağa yuvarlanır; mm değeri yuvarlanmış mil değerinden değil, "
          "yuvarlanmamış W50'den türetilir. Geçerlilik aralığı dışındaki tek bir satır bütün girdiyi reddeder.")
KAYNAK = ("Formül ve sabitler: yaygın yayımlanmış IPC-2221 akım taşıma eğrisi uydurması I = k·ΔT^0.44·A^0.725 "
          "(dış k = 0.048, iç k = 0.024); eğrilerin kamu malı kökeni ABD NBS 1950'ler ölçümleri ve MIL-STD-275 "
          "iletken akım grafikleri. Geçerlilik aralığı ve hesap yolu sözleşmeden (0.1.0). Beklenen değerler beceri "
          "koşusundan önce, sözleşmenin hesap yolu adım adım izlenerek elle bulundu; aritmetik yalnız `decimal` ile "
          "ayrı bir küçük denetim hesabıyla (prec=50, ayrıca yuvarlamanın yarıya yakın olmadığını görmek için "
          "prec=90) denetlendi (beceri kodu değil). Sözleşmedeki örnek değerler bu denetimde basamak basamak "
          "doğrulandı. Ortak `fabrika/tablo.py` gömülü.")

BEKLENEN_MD = """# Önceden belirlenmiş beklenen sonuçlar

Elle hesaplandı: sözleşmenin hesap yolu (prec=50, ROUND_HALF_EVEN) adım adım izlendi:
lI = ln I, lk = ln k, lT = ln ΔT, u = 0.44·lT, w = (lI − lk) − u, x = w/0.725, A = exp x (mil²),
W50 = A·25.4/t (mil), M50 = W50·0.0254 (mm). Sonra W50 ve M50 ayrı ayrı `decimals` basamağına yarımda sıfırdan
uzağa yuvarlandı. Değerler en çok 50 anlamlı basamakla, gerekirse kısaltılarak yazıldı. Hiçbir beklenen değer
yuvarlama yarısına yakın değildir (en yakını 400.00 satırı: 2. kesirden sonraki kısım 0.99996…, yarıdan uzak);
prec=90 ile yapılan ayrı hesap aynı yuvarlanmış sonuçları verdi.

ln 0.048 = -3.0365542680742461229898006412978606458538133706225;
ln 0.024 = -3.7297014486341914324070327627560372139293135049828; ln 10 = 2.3025850929940456840179914546843642076011014886288.

Varsayımlar (sözleşme açıkça söylemiyor):
- `decimals` için `2.0` sözleşmede geçersiz yazılıdır; ama JCS (RFC 8785) `2.0` sayısını `2` olarak yazdığından
  `tests/vectors.json` içinde bu girdi ifade edilemez; vektör yazılmadı.
- W50 = 400 tam eşitliği bu girdi deseniyle (aşkın sayılar) elde edilemez; sınır 400'ün hemen altı ve üstüyle
  sınandı.
- 32 tam basamak sınırı aralık içinde oluşamaz (W50 ≤ 400); sınanmadı.
- Yarımda yuvarlamanın tam yarı durumu (W50'nin `decimals`+1. basamağı 5 ve sonrası sıfır) bulunamadı; sınanmadı.
- Geçersiz vektörlerde yalnız tek bir koşul bozuldu; hangi denetimin önce yapıldığı çıktıyı değiştirmez.

## all-constant
Sözleşme örnek 1. I = 1, ΔT = 10, t = 35, dış: lI = 0; u = 1.0131374409173801009679162400611202513444846549967;
w = 2.0234168271568660220218844012367403945093287156258; x = 2.7909197615956772717543233120506764062197637456908;
A = 16.296001347209484001495642034603847958720144086305; W50 = A·25.4/35 = 11.826240977689168389656837362255363947185475994061
→ 11.83; M50 = 0.30038652083330487709728366900128624425851109024915 → 0.30.

## all-column
Sözleşme örnek 2, `decimals` 3.
N1 (1, 10, 35, iç): x = 3.7469848382300845950884365830274716725307984137739; A = 42.393067148927360004657753081392564936953280319183;
W50 = 30.765254445221569831951626521924889982817523431634 → 30.765; M50 = 0.78143746290862787373157131365689220556356509516350 → 0.781.
N2 (2, 30, 35, iç): x = 4.0363059051900529332999182619409409939523215709026; W50 = 41.087626497710507334670947133549805278592543811851
→ 41.088; M50 = 1.0436257130418468863006420571921650540762506128210 → 1.044.
N3 (0.5, 10, 17.5, dış): W50 = 9.0920733915202431437179710535116155378905941939937 → 9.092;
M50 = 0.23093866414461417585043646475919503466242109252744 → 0.231.
N4 (3, 45, 105, dış): W50 = 7.2009754394529999362536997753784332751114885079852 → 7.201;
M50 = 0.18290477616210619838084397429461220518783180810282 → 0.183.

## mixed-column-constant
t = 70 sabit, iç katman sabit, `decimals` 2; `not` sütunu (boş, `a b`, `x`, `-`) denetlenmez.
N1 (0.5, 10): ln 0.5 − ln 0.024 = ln 1 − ln 0.048 olduğundan x örnek 1 ile aynı,
A = 16.296001347209484001495642034603847958720144086305; W50 = A·25.4/70 = 5.9131204888445841948284186811276819735927379970307 → 5.91;
M50 = 0.15019326041665243854864183450064312212925554512458 → 0.15.
N2 (1, 20): x = 3.3263162045109453728214267437976817553539431598174; A = 27.835611900064463522548946386541026356843135797870;
W50 = 10.100350603737676763896331974544886706625937846656 → 10.10; M50 = 0.25654890533493698980296683215344012234829882130506 → 0.26.
N3 (2.5, 40): x = 4.1694968561354683094282475414892864194875723471137; A = 64.682899114840790049773726023518602034213881713013;
W50 = 23.470651964527943818060752014248178452414751364436 → 23.47; M50 = 0.59615455989900977297874310116190373269133468465667 → 0.60.
4. satır N2 (1, 20) yineleniyor: bağımsız hesap, yine 10.10 ve 0.26.

## current-range
Üst sınır (sözleşme örnek 3): I = 35, ΔT = 100, t = 105, dış: x = 6.2974171692812408286345934315103276032103864061788;
A = 543.16718792861379386521714886779383035614095734195; W50 = 131.3947292703503844207287198213520313432950506332 → 131.39;
M50 = 3.3374261234668997642865094834623415961196942860833 → 3.34.
Alt yan: I = 0.00000001, ΔT = 10, t = 35, dış: x = -22.616915747304137172582134118949204505240666473662;
W50 = 1.0923554141166746629378665813725324062005852372335E-10 → 0.00; M50 = 2.7745827518563536438621811166862323117494865025731E-12 → 0.00.
Geçersiz: I = 0 (hücre), -0 (sabit), 35.00000001 (sabit; aynı ΔT, t ile W50 = 131.39472932… < 400, yani
yalnız akım aralığı bozuk).

## temp-rise-range
I = 1, t = 35, dış, ΔT sütundan, `decimals` 2. ΔT = 10: örnek 1 → 11.83, 0.30.
ΔT = 100: ln 100 = 2·ln 10; x = 1.3934888086061874773158181533456829560894400836265;
A = 4.0288815587983736382538084949449359994103381956104; W50 = 2.9238169026708197260470495934743249824292168619571 → 2.92;
M50 = 0.074264949327838821041595059674247854553702108293710 → 0.07.
Geçersiz: 9.99999999 (hücre), 100.00000001 (sabit), satırsız sabit 5.

## thickness-range
I = 1, ΔT = 10, dış (A örnek 1 ile aynı), t sütundan, `decimals` 2.
t = 17.5: W50 = 23.652481955378336779313674724510727894370951988123 → 23.65; M50 = 0.60077304166660975419456733800257248851702218049832 → 0.60.
t = 105: W50 = 3.9420803258963894632189457874184546490618253313538 → 3.94; M50 = 0.10012884027776829236576122300042874808617036341639 → 0.10.
Geçersiz: 17.49999999 (sabit), 105.00000001 (hücre).

## width-limit
ΔT = 10, t = 35, dış, I sütundan, `decimals` 2.
I = 12 (sözleşme örnek 3): A = 501.88811159446502305288157438425803176931006373022; W50 = 364.2273724142689024440911996960044001982993033928
→ 364.23; M50 = 9.2513752593224301220799164722785117650368023061771 → 9.25.
I = 12.84338846: x = 6.3120634335964469614957886308258527073442651387070; A = 551.18110182399963440145831511202069723419244077358;
W50 = 399.99999960941687753705832010986644884995679987569 ≤ 400 → geçerli, 400.00;
M50 = 10.159999990079188689441281330790607800788902716843 → 10.16.
I = 12.84338847: W50 = 400.00000003899520820274223711949009615656947904697 > 400 → INVALID_INPUT (yuvarlanmış
değer 400.00 olurdu; denetim yuvarlanmamış W50 ile). I artışı 0.00000001 iken W50 artışı ≈ 4.3·10⁻⁷, yani 400
bu iki ardışık 8 kesirli akımın arasındadır.
I = 15 (sözleşme örnek 5): W50 = 495.49761023573016295608308922057397473034022855823 > 400 → satırda da, dört
sabitle satırsız tabloda da INVALID_INPUT.

## decimals-range
t = 35 sabit; I, ΔT, katman sütundan.
A (2, 20, dış): x = 3.3263162045109453728214267437976817553539431598174; A = 27.835611900064463522548946386541026356843135797870;
W50 = 20.200701207475353527792663949089773413251875693311; M50 = 0.51309781066987397960593366430688024469659764261010.
B (2, 20, iç): x = 4.2823812811453526961555400147744770216649778279006; A = 72.412669787425061446594202955762074020631481797087;
W50 = 52.550908931445616021242650145038762289258275361314; M50 = 1.3347930868587186469395633136839845621471601941774.
C (0.00000001, 10, dış): W50 = 1.0923554141166746629378665813725324062005852372335E-10; M50 = 2.7745827518563536438621811166862323117494865025731E-12.
`decimals` 0: A → 20, 1 (0.513 yukarı); B → 53 (52.55 yukarı), 1; C → 0, 0. Nokta yazılmaz.
`decimals` 8: A → 20.20070121 (20.20070120|747… → yukarı), 0.51309781 (0.51309781|066…); B → 52.55090893 (52.55090893|144…),
1.33479309 (1.33479308|685… → yukarı); C → 0.00000000 (1.09·10⁻¹⁰), 0.00000000.
`decimals` 9 ve -1 → INVALID_INPUT.

## fraction-digits-max
I = 1.23456789, ΔT = 12.34567891, t = 35.12345678 (her biri 8 kesir basamağı), iç, `decimals` 4:
x = 3.9097486617947265690044406256606278002444058690236; A = 49.886412036322493361594888966793457914126044497278;
W50 = 36.076029579301315324137927285087508149839958042732 → 36.0760; M50 = 0.91633115131425340923310335304122270700593493428539 → 0.9163.
I = 1.000000001 (9 kesir) → INVALID_INPUT.

## no-rows
Örnek 1 girdisi `rows` [] → sütunlar net, width_mil, width_mm; satır yok (sözleşme örnek 4).
Satırsızken INVALID_INPUT: sabit ΔT 5; sabit katman `inner`; tabloda `width_mm` adı; dört sabitle I = 15
(W50 > 400, width-limit bölümü).

## width-mm-from-unrounded
ΔT = 20, t = 35, dış, I sütundan, `decimals` 2.
I = 0.8: x = 2.0624669191672832139475961068762871740434587185646; A = 7.8653490773440685785530569582866455603182867806358;
W50 = 5.7079961875582669112927899068708799209166995493757 → 5.71; M50 = 0.14498310316397997954683686363452034999128416855414
→ 0.14. (Yuvarlanmış 5.71 × 0.0254 = 0.145034 → 0.15 olurdu; yanlış yol.)
I = 1.5: x = 2.9295133459567647832500901838061956429353090758204; A = 18.718518836864365799421312056020855095313762065116;
W50 = 13.584296527324425465865752177797991983456273041541 → 13.58; M50 = 0.34504113179404040683299010531606899637978933525514
→ 0.35. (Yuvarlanmış 13.58 × 0.0254 = 0.344932 → 0.34 olurdu.)

## rounds-to-zero
I = 0.05, ΔT = 10, t = 35, dış, `decimals` 2: x = -1.3411247536512068571218471378011039740238246998113;
A = 0.26155132227311019403531119217005680990123529106552; W50 = 0.18981153102105711224276869374626979918546789694469 → 0.19;
M50 = 0.0048212128879348506509663248211552528993108845823951 → 0.00 (`-0` değil).

## equal-decimal-forms
`01.0`, `010`, `035.00000000`, dış ve `00000000000000000000000000000001` (32 basamak), `10.00000000`, `35`, dış:
değerler 1, 10, 35 → örnek 1: 11.83, 0.30 (her iki satır). Hücreler olduğu gibi kalır.

## name-rules
Sütunlar `I` (1), `i` (abc), `" "` (10), `Width_mil` (boş), `width_MM` (x). current = `I`, temp_rise = `" "`,
t = 35 sabit, dış → örnek 1: 11.83, 0.30. `i`, `Width_mil`, `width_MM` denetlenmez; harf farkı çakışma değil.

## layer-text-exact
Katman hücresi `External` ya da `""` → INVALID_INPUT (diğer satırlar geçerli olsa da).
"""

T = lambda sutunlar, satirlar: {"columns": sutunlar, "rows": satirlar}  # noqa: E731
SUT = lambda ad: {"column": ad}  # noqa: E731
SAB = lambda deger: {"constant": deger}  # noqa: E731
B = lambda tablo, akim, sicaklik, kalinlik, katman, ondalik: {  # noqa: E731
    "table": tablo, "current": akim, "temp_rise": sicaklik, "copper_thickness_um": kalinlik, "layer": katman,
    "decimals": ondalik}
SONUC = lambda sutunlar, satirlar: {"table": T(sutunlar, satirlar)}  # noqa: E731
EK = lambda satirlar, sonuclar: [s + list(r) for s, r in zip(satirlar, sonuclar)]  # noqa: E731
GEN = ["width_mil", "width_mm"]
DIS, IC = SAB("external"), SAB("internal")
# örnek 1: bütün parametreler sabit
TEK = T(["net"], [["VCC"]])
SABIT = lambda tablo=TEK, I="1", dT="10", t="35", kat=DIS, d=2: B(tablo, SAB(I), SAB(dT), SAB(t), kat, d)  # noqa: E731
ORN2 = [["N1", "1", "10", "35", "internal"], ["N2", "2", "30", "35", "internal"],
        ["N3", "0.5", "10", "17.5", "external"], ["N4", "3", "45", "105", "external"]]
SUT4 = ["net", "I", "dT", "t", "layer"]
DORT = lambda satirlar, d: B(T(SUT4, satirlar), SUT("I"), SUT("dT"), SUT("t"), SUT("layer"), d)  # noqa: E731
KARISIK = [["N1", "0.5", "10", ""], ["N2", "1", "20", "a b"], ["N3", "2.5", "40", "x"], ["N2", "1", "20", "-"]]
ONDALIK_SATIR = [["A", "2", "20", "external"], ["B", "2", "20", "internal"], ["C", "0.00000001", "10", "external"]]
ISUT = lambda satirlar, dT="10", d=2: B(T(["net", "I"], satirlar), SUT("I"), SAB(dT), SAB("35"), DIS, d)  # noqa: E731
LIMIT = [["a", "12"], ["b", "12.84338846"]]
MM = [["a", "0.8"], ["b", "1.5"]]
ESIT = [["01.0", "010", "035.00000000", "external"], ["0" * 31 + "1", "10.00000000", "35", "external"]]
ADLAR = ["I", "i", " ", "Width_mil", "width_MM"]
VEKTORLER = [
    {"id": "all-constant", "case": "typical", "covers": ["all-constant"], "oracle": "all-constant",
     "input": SABIT(), "expected": SONUC(["net"] + GEN, [["VCC", "11.83", "0.30"]])},
    {"id": "all-column", "case": "typical", "covers": ["all-column", "thickness-range"], "oracle": "all-column",
     "input": DORT(ORN2, 3),
     "expected": SONUC(SUT4 + GEN, EK(ORN2, [("30.765", "0.781"), ("41.088", "1.044"), ("9.092", "0.231"),
                                              ("7.201", "0.183")]))},
    {"id": "mixed-column-constant", "case": "typical",
     "covers": ["duplicate-rows", "mixed-column-constant", "unreferenced-cells"], "oracle": "mixed-column-constant",
     "input": B(T(["net", "I", "dT", "not"], KARISIK), SUT("I"), SUT("dT"), SAB("70"), IC, 2),
     "expected": SONUC(["net", "I", "dT", "not"] + GEN,
                       EK(KARISIK, [("5.91", "0.15"), ("10.10", "0.26"), ("23.47", "0.60"), ("10.10", "0.26")]))},
    # akım aralığı
    {"id": "current-max", "case": "boundary", "covers": ["current-range", "temp-rise-range", "thickness-range"],
     "oracle": "current-range", "input": SABIT(T(["net"], [["P"]]), "35", "100", "105"),
     "expected": SONUC(["net"] + GEN, [["P", "131.39", "3.34"]])},
    {"id": "current-min", "case": "boundary", "covers": ["current-range", "rounds-to-zero"],
     "oracle": "current-range", "input": SABIT(I="0.00000001"),
     "expected": SONUC(["net"] + GEN, [["VCC", "0.00", "0.00"]])},
    {"id": "current-zero-cell", "case": "invalid", "covers": ["current-range"], "oracle": "sozlesme",
     "input": ISUT([["a", "1"], ["b", "0"]])},
    {"id": "current-negative-zero", "case": "invalid", "covers": ["current-range"], "oracle": "sozlesme",
     "input": SABIT(I="-0")},
    {"id": "current-over", "case": "invalid", "covers": ["current-range"], "oracle": "sozlesme",
     "input": SABIT(T(["net"], [["P"]]), "35.00000001", "100", "105")},
    # sıcaklık artışı
    {"id": "temp-rise-min-max", "case": "boundary", "covers": ["temp-rise-range"], "oracle": "temp-rise-range",
     "input": B(T(["net", "dT"], [["a", "10"], ["b", "100"]]), SAB("1"), SUT("dT"), SAB("35"), DIS, 2),
     "expected": SONUC(["net", "dT"] + GEN, [["a", "10", "11.83", "0.30"], ["b", "100", "2.92", "0.07"]])},
    {"id": "temp-rise-below-cell", "case": "invalid", "covers": ["temp-rise-range"], "oracle": "sozlesme",
     "input": B(T(["net", "dT"], [["a", "10"], ["b", "9.99999999"]]), SAB("1"), SUT("dT"), SAB("35"), DIS, 2)},
    {"id": "temp-rise-above", "case": "invalid", "covers": ["temp-rise-range"], "oracle": "sozlesme",
     "input": SABIT(dT="100.00000001")},
    # bakır kalınlığı
    {"id": "thickness-min-max", "case": "boundary", "covers": ["thickness-range"], "oracle": "thickness-range",
     "input": B(T(["net", "t"], [["a", "17.5"], ["b", "105"]]), SAB("1"), SAB("10"), SUT("t"), DIS, 2),
     "expected": SONUC(["net", "t"] + GEN, [["a", "17.5", "23.65", "0.60"], ["b", "105", "3.94", "0.10"]])},
    {"id": "thickness-below", "case": "invalid", "covers": ["thickness-range"], "oracle": "sozlesme",
     "input": SABIT(t="17.49999999")},
    {"id": "thickness-above-cell", "case": "invalid", "covers": ["thickness-range"], "oracle": "sozlesme",
     "input": B(T(["net", "t"], [["a", "35"], ["b", "105.00000001"]]), SAB("1"), SAB("10"), SUT("t"), DIS, 2)},
    # 400 mil sınırı
    {"id": "width-limit-max", "case": "boundary", "covers": ["width-limit"], "oracle": "width-limit",
     "input": ISUT(LIMIT), "expected": SONUC(["net", "I"] + GEN, EK(LIMIT, [("364.23", "9.25"),
                                                                           ("400.00", "10.16")]))},
    {"id": "width-limit-over", "case": "invalid", "covers": ["width-limit"], "oracle": "sozlesme",
     "input": SABIT(I="12.84338847")},
    {"id": "width-limit-over-row", "case": "invalid", "covers": ["width-limit"], "oracle": "sozlesme",
     "input": ISUT([["a", "1"], ["b", "15"]])},
    {"id": "width-limit-no-rows", "case": "invalid", "covers": ["no-rows", "width-limit"], "oracle": "sozlesme",
     "input": SABIT(T(["net"], []), I="15")},
    # decimals
    {"id": "decimals-zero", "case": "boundary", "covers": ["decimals-range", "rounds-to-zero"],
     "oracle": "decimals-range",
     "input": B(T(["net", "I", "dT", "layer"], ONDALIK_SATIR), SUT("I"), SUT("dT"), SAB("35"), SUT("layer"), 0),
     "expected": SONUC(["net", "I", "dT", "layer"] + GEN, EK(ONDALIK_SATIR, [("20", "1"), ("53", "1"), ("0", "0")]))},
    {"id": "decimals-eight", "case": "boundary", "covers": ["decimals-range", "rounds-to-zero"],
     "oracle": "decimals-range",
     "input": B(T(["net", "I", "dT", "layer"], ONDALIK_SATIR), SUT("I"), SUT("dT"), SAB("35"), SUT("layer"), 8),
     "expected": SONUC(["net", "I", "dT", "layer"] + GEN,
                       EK(ONDALIK_SATIR, [("20.20070121", "0.51309781"), ("52.55090893", "1.33479309"),
                                          ("0.00000000", "0.00000000")]))},
    {"id": "decimals-nine", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": SABIT(d=9)},
    {"id": "decimals-negative", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": SABIT(d=-1)},
    # kesir basamağı
    {"id": "fraction-digits-max", "case": "boundary", "covers": ["fraction-digits-max"],
     "oracle": "fraction-digits-max",
     "input": SABIT(I="1.23456789", dT="12.34567891", t="35.12345678", kat=IC, d=4),
     "expected": SONUC(["net"] + GEN, [["VCC", "36.0760", "0.9163"]])},
    {"id": "fraction-digits-over", "case": "invalid", "covers": ["fraction-digits-max"], "oracle": "sozlesme",
     "input": SABIT(I="1.000000001")},
    # satırsız
    {"id": "no-rows-constant", "case": "boundary", "covers": ["all-constant", "no-rows"], "oracle": "no-rows",
     "input": SABIT(T(["net"], [])), "expected": SONUC(["net"] + GEN, [])},
    {"id": "no-rows-bad-temp-rise", "case": "invalid", "covers": ["no-rows", "temp-rise-range"],
     "oracle": "sozlesme", "input": SABIT(T(["net"], []), dT="5")},
    {"id": "no-rows-bad-layer", "case": "invalid", "covers": ["layer-text-exact", "no-rows"], "oracle": "sozlesme",
     "input": SABIT(T(["net"], []), kat=SAB("inner"))},
    {"id": "no-rows-name-collision", "case": "invalid", "covers": ["no-rows"], "oracle": "sozlesme",
     "input": SABIT(T(["net", "width_mm"], []))},
    # uçlar
    {"id": "layer-cell-case", "case": "invalid", "covers": ["layer-text-exact"], "oracle": "sozlesme",
     "input": DORT([["a", "1", "10", "35", "external"], ["b", "1", "10", "35", "External"]], 2)},
    {"id": "layer-cell-empty", "case": "invalid", "covers": ["layer-text-exact"], "oracle": "sozlesme",
     "input": DORT([["a", "1", "10", "35", "internal"], ["b", "1", "10", "35", ""]], 2)},
    {"id": "width-mm-from-unrounded", "case": "edge", "covers": ["width-mm-from-unrounded"],
     "oracle": "width-mm-from-unrounded", "input": ISUT(MM, dT="20"),
     "expected": SONUC(["net", "I"] + GEN, EK(MM, [("5.71", "0.14"), ("13.58", "0.35")]))},
    {"id": "mm-rounds-to-zero", "case": "edge", "covers": ["rounds-to-zero"], "oracle": "rounds-to-zero",
     "input": SABIT(I="0.05"), "expected": SONUC(["net"] + GEN, [["VCC", "0.19", "0.00"]])},
    {"id": "equal-decimal-forms", "case": "edge", "covers": ["equal-decimal-forms"], "oracle": "equal-decimal-forms",
     "input": B(T(["I", "dT", "t", "layer"], ESIT), SUT("I"), SUT("dT"), SUT("t"), SUT("layer"), 2),
     "expected": SONUC(["I", "dT", "t", "layer"] + GEN, EK(ESIT, [("11.83", "0.30"), ("11.83", "0.30")]))},
    {"id": "name-rules", "case": "edge", "covers": ["name-rules", "unreferenced-cells"], "oracle": "name-rules",
     "input": B(T(ADLAR, [["1", "abc", "10", "", "x"]]), SUT("I"), SUT(" "), SAB("35"), DIS, 2),
     "expected": SONUC(ADLAR + GEN, [["1", "abc", "10", "", "x", "11.83", "0.30"]])},
    # önkoşullar ve şema
    {"id": "thickness-cell-space", "case": "invalid", "oracle": "sozlesme",
     "input": B(T(["net", "t"], [["a", "35"], ["b", " 35"]]), SAB("1"), SAB("10"), SUT("t"), DIS, 2)},
    {"id": "parameter-both-fields", "case": "invalid", "oracle": "sozlesme",
     "input": B(T(["net", "I"], [["a", "1"]]), {"column": "I", "constant": "1"}, SAB("10"), SAB("35"), DIS, 2)},
    {"id": "same-column-twice", "case": "invalid", "oracle": "sozlesme",
     "input": B(T(["net", "x"], [["a", "20"]]), SUT("x"), SUT("x"), SAB("35"), DIS, 2)},
    {"id": "unknown-column", "case": "invalid", "oracle": "sozlesme",
     "input": B(T(["net", "I"], [["a", "1"]]), SUT("current"), SAB("10"), SAB("35"), DIS, 2)},
    {"id": "width-mil-exists", "case": "invalid", "oracle": "sozlesme",
     "input": SABIT(T(["net", "width_mil"], [["a", "1"]]))},
    {"id": "extra-field", "case": "invalid", "oracle": "sozlesme", "input": {**SABIT(), "copper_oz": "1"}},
]
