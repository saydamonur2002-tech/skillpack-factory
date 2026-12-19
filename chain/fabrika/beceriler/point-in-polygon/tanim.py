from fabrika.sema import ONDALIK, SUTUN_ADI, TABLO, TABLO_SONUC

AD = "point-in-polygon"
SURUM = "0.1.0"
GOMULU = ["tablo.py"]
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Find which named polygon zone contains each row's planar point (x, y) with the even-odd rule, edges "
            "counted inside, first zone wins, and append the zone name as a new column. Use it for zone assignment.")
GOVDE = (
    "Her satırdaki (x, y) noktasının verilen çokgen bölgelerden hangisinin içinde olduğunu bulur ve bölge adını "
    "(hiçbirinde değilse `outside_label`) `zone_column` adlı tek yeni sütun olarak tablonun sonuna ekler. Diğer "
    "sütunlar, hücreler ve satır sırası değişmez. Yalnız düzlemde nokta-çokgen sınamasıdır; adres doğrulaması, "
    "geokodlama, küre geometrisi ya da gerçek idari sınır doğrulaması yapmaz.\n\n"
    "Girdi: `table`, `x_column`, `y_column`, `zones`, `outside_label`, `zone_column`; altısı da zorunludur, başka "
    "alan yoktur. Bölge `{\"name\": metin, \"vertices\": [[\"x\", \"y\"], ...]}`; tam bu iki alan.\n\n"
    "- Koordinatlar düzlem (Kartezyen) koordinatıdır; enlem/boylam doğrudan x/y kabul edilir, aralık denetimi yoktur. "
    "Köşenin birinci öğesi x, ikinci öğesi y'dir.\n"
    "- `x_column` ve `y_column` hücreleri ile köşe öğeleri ondalık metindir (`^-?[0-9]{1,32}(\\.[0-9]{1,8})?$`, nokta "
    "ayraç, yalnız ASCII rakam; `-0` sıfırdır; baştaki sıfırlar geçerlidir). Hücreler çıkışa birebir aktarılır.\n"
    "- Sütun adları birebir dizgi eşitliğiyle bulunur (harf duyarlı, kırpma yok). `x_column` ≠ `y_column`; "
    "`zone_column` boş değildir ve tabloda yoktur.\n"
    "- `zones` 1–20 öğe; her `vertices` 3–50 köşe, her köşe tam iki öğeli dizi. `name` boş ya da yalnız boşluk "
    "olamaz; adlar birebir farklıdır. `outside_label` boş olabilir ama hiçbir bölge adıyla birebir aynı olamaz.\n"
    "- Çokgen kendiliğinden kapanır. Art arda iki köşe (son ve ilk dahil) sayısal değerce aynı olamaz; art arda "
    "olmayan aynı köşeler serbesttir. İlk iki köşe V0, V1 için her Vi'de (V1 − V0) × (Vi − V0) = 0 ise (bütün "
    "köşeler doğrudaş) girdi geçersizdir.\n"
    "- Hesap kesin kesirle yapılır, kayan nokta yoktur. Önce kenar sınaması: nokta bir kenarın üzerindeyse (köşe ve "
    "kendini kesen kenarların kesişimi dahil) içeridedir. Değilse +x yönündeki yatay ışınla çift-tek kuralı: "
    "(Ay > py) ile (By > py) farklı olan her kenarda xk = Ax + (py − Ay)·(Bx − Ax)/(By − Ay) > px ise sayılır; "
    "yatay kenar sayılmaz; tek sayı içeride demektir. Köşe yönü sonucu değiştirmez.\n"
    "- Bölgeler `zones` sırasıyla sınanır; noktayı içeren ilk bölgenin adı yazılır.\n\n"
    "Önkoşullar: her satır başlık genişliğindedir; sütun adları boş değil ve benzersizdir. `zones` ve "
    "`outside_label` satır olmasa da doğrulanır; satırsız tabloya yalnız sütun adı eklenir. Kurala uymayan tek bir "
    "hücre, köşe ya da alan bütün girdiyi INVALID_INPUT yapar; kısmi sonuç yazılmaz.")
KOSE = {"type": "array", "minItems": 2, "maxItems": 2, "items": {"type": "string", "pattern": ONDALIK}}
BOLGE = {
    "type": "object", "additionalProperties": False, "required": ["name", "vertices"],
    "properties": {"name": {"type": "string"},
                   "vertices": {"type": "array", "minItems": 3, "maxItems": 50, "items": KOSE}},
}
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False,
    "required": ["table", "x_column", "y_column", "zones", "outside_label", "zone_column"],
    "description": "Nokta tablosu, x ve y sütunlarının adları, sıralı çokgen bölgeler, dışarı etiketi ve yeni "
                   "sütunun adı.",
    "properties": {
        "table": TABLO, "x_column": SUTUN_ADI, "y_column": SUTUN_ADI,
        "zones": {"type": "array", "minItems": 1, "maxItems": 20, "items": BOLGE},
        "outside_label": {"type": "string"}, "zone_column": SUTUN_ADI,
    },
}
SONUC_SEMASI = TABLO_SONUC
BOLUMLER = ["lon-lat-columns", "multi-zone"]
SINIRLAR = ["collinear", "coordinate-pattern", "no-rows", "on-edge", "vertex-count", "zone-count"]
UCLAR = ["blank-outside-label", "cell-passthrough", "column-name-exact", "duplicate-rows", "exact-arithmetic",
         "first-zone-wins", "horizontal-edge", "name-exact", "nonconsecutive-duplicate-vertex", "orientation",
         "self-intersecting", "vertex-ray"]
KAPSAM = {
    "multi-zone": "Sözleşme örneği 1: iki örtüşen kare, kenar ve köşedeki noktalar, hemen dışarıdaki nokta, `-0`.",
    "lon-lat-columns": "Sözleşme örneği 3: boylam/enlem sütunları x/y olarak, tek eşkenar dörtgen bölge.",
    "no-rows": "Satırsız tablo: yalnız `zone_column` eklenir; bölge adıyla aynı `outside_label` satırsızken de "
               "INVALID_INPUT.",
    "on-edge": "Eğik kenar üzerindeki nokta içeride; kenardan 0.00000001 dışarıdaki nokta dışarıda, içerideki "
               "içeride; tepe köşesi ve hemen üstü.",
    "zone-count": "1 ve 20 bölge geçerli (20. bölge sınanır); 0 ve 21 bölge INVALID_INPUT.",
    "vertex-count": "3 ve 50 köşe geçerli; 2 ve 51 köşe INVALID_INPUT.",
    "coordinate-pattern": "32 tam ve 8 kesir basamaklı koordinatlar geçerli ve kesin karşılaştırılır; 33 tam "
                          "basamaklı hücre ve 9 kesir basamaklı köşe INVALID_INPUT.",
    "collinear": "Doğrudaşa 0.00000001 uzak ince üçgen ve ilk üç köşesi doğrudaş dörtgen geçerli; bütün köşeleri "
                 "doğrudaş iki çokgen (çapraz ve geri dönen) INVALID_INPUT.",
    "first-zone-wins": "Sözleşme örneği 1'in bölgeleri ters sırada: ortak noktalar ilk bölgeye (Doğu) yazılır.",
    "self-intersecting": "Sözleşme örneği 2: kelebek ve pentagram; pentagramın ortası çift-tek kuralıyla dışarıda.",
    "vertex-ray": "Işın eşkenar dörtgenin köşesinden geçer (bir kez sayılır) ya da köşeye değip döner (iki kez ya "
                  "da hiç sayılır).",
    "horizontal-edge": "L biçimli çokgende ışın yatay kenar boyunca ve iki köşeden geçer; yatay kenar sayılmaz.",
    "orientation": "Aynı L çokgeni saat tersi ve başka köşeden başlayan saat yönü sırasıyla; sonuçlar aynı.",
    "exact-arithmetic": "0.1, 0.2, 0.3, 0.4 köşeli üçgende kenar üzerindeki nokta (kayan noktada sıfır olmayan "
                        "çapraz çarpım) içeride; 0.00000001 yukarısı içeride, aşağısı dışarıda.",
    "cell-passthrough": "`007`, `5.50`, `-0`, `-0.0`, `010.00000000`, `-000.5` değerce okunur, hücreler birebir "
                        "kalır; adı geçmeyen sütun denetlenmez.",
    "duplicate-rows": "Aynı satır iki kez: ikisine de sonuç yazılır.",
    "column-name-exact": "Tabloda `X` ve `x` ayrı; yalnız boşluk olan `\" \"` y sütunu; `Bolge` varken "
                         "`zone_column` `bolge`.",
    "name-exact": "`Merkez`, `merkez`, `Merkez ` üç ayrı geçerli bölge; dışarı etiketi `MERKEZ`.",
    "blank-outside-label": "`outside_label` boş (`\"\"`) ve yalnız boşluk (`\" \"`) geçerli ve birebir yazılır.",
    "nonconsecutive-duplicate-vertex": "Art arda olmayan iki aynı köşe (kum saati) geçerli; iki üçgen içeride, "
                                       "aradaki boşluk dışarıda.",
}
ORNEK_GECERLI = "multi-zone"
ORNEK_GECERSIZ = "collinear-diagonal"
OGRETI = ("Nokta önce her kenara karşı sınanır: kenar üzerindeyse içeridedir. Değilse noktadan sağa giden yatay ışının "
          "çokgen kenarlarını kaç kez kestiği yarı açık kuralla sayılır; tek sayı içeride, çift sayı dışarıda "
          "demektir. Bütün çarpım ve bölmeler kesin kesirledir. Bölgeler verildikleri sırayla denenir ve noktayı "
          "içeren ilk bölge kazanır; hiçbiri içermiyorsa dışarı etiketi yazılır.")
KAYNAK = ("Çift-tek (even-odd) kuralı ve ışın atma sınaması: Jordan eğri teoremi; M. Shimrat, \"Algorithm 112: "
          "Position of point relative to polygon\", Communications of the ACM 5(8), 1962, s. 434; W3C SVG 1.1 "
          "`fill-rule: evenodd` tanımı. Beklenen sonuçlar beceri koşusundan önce elle, her kenar için çapraz çarpım ve "
          "kesişim apsisi hesaplanarak bulundu; yalnız aritmetik denetimi için ayrı bir `fractions.Fraction` hesabıyla "
          "tek tek çarpımlar karşılaştırıldı (beceri kodu değil). Sözleşme örnekleri 1–4 sözleşmedeki elle "
          "hesaplardan alınıp yeniden denetlendi. Ortak `fabrika/tablo.py` gömülü.")

BEKLENEN_MD = """# Önceden belirlenmiş beklenen sonuçlar

Elle hesaplandı. Her nokta P = (px, py) için önce her kenar A–B'de (B − A) × (P − A) = 0 ve kutu (min ≤ p ≤ max)
sınandı; kenar üzerindeyse içeride. Değilse (Ay > py) ile (By > py) farklı kenarlarda xk = Ax + (py − Ay)(Bx − Ax)/(By − Ay)
hesaplandı, xk > px olanlar sayıldı; tek → içeride. (a, b) × (c, d) = a·d − b·c. Bölgeler sırayla, ilk içeren kazanır.

Varsayımlar ve notlar (sözleşme açıkça söylemiyor ya da yalnız dolaylı söylüyor):
- Sonuç ortak tablo sonucu biçimindedir: `{"table": {...}}`; yeni sütun en sona eklenir.
- Satırsız tabloda `zone_column` yine tabloda olmamalıdır (önkoşul satır sayısına bağlı yazılmamış); bu vektörlerde
  sınanmadı.
- Sözleşme `x_column` = `zone_column` durumunu ayrıca anmaz; `x_column` tabloda bulunduğu, `zone_column` tabloda
  bulunamayacağı için bu zaten geçersizdir; ayrı vektör yazılmadı.
- Bu becerinin tam sayı alanı yoktur; JSON `2.0` ile tam sayı alanı geçersiz vektörü söz konusu değildir (JCS `2.0`'ı
  `2` yazar). Köşe öğesi olarak JSON sayısı (ör. `0`) JCS'den sonra da sayı kalır ve geçersizdir.
- "Sondaki boşluk" yalnız boşluk karakteri için örneklenmiş; satır sonu (`"2\\n"`) ve sekme hücreleri ayrıca
  sınanmadı.

## multi-zone
Sözleşme örneği 1. Merkez (0,0)-(10,0)-(10,10)-(0,10); Doğu (5,0)-(5,10)-(15,10)-(15,0).
S1 (2,3): Merkez E1 xk 10 > 2 sayılır, E3 xk 0 → 1 → Merkez. S2 (7.5,5): Merkez 1 → Merkez (Doğu'da da).
S3 (12,5): Merkez 0; Doğu xk 15 > 12, 5 değil → 1 → Doğu. S4 (10,5): Merkez E1 üzerinde → Merkez.
S5 (15,5.5): Merkez 0; Doğu sağ kenar üzerinde → Doğu. S6 (15,10): Merkez y = 10'da ayrışan kenar yok → 0; Doğu
köşesi → Doğu. S7 (−0.00000001,5): E3'e çapraz −0.0000001 ≠ 0; Merkez xk 10 ve 0 sayılır → 2; Doğu 5 ve 15 → 2 →
`bölge dışı`. S8 (−0,0) Merkez köşesi → Merkez, hücre `-0` kalır. S9 (20,5) → `bölge dışı`. `not` aynen.

## lon-lat-columns
Sözleşme örneği 3. Elmas (29.03,40.97)-(29.05,40.99)-(29.03,41.01)-(29.01,40.99).
A1 (29.02,40.99): ışın köşe (29.05,40.99)'dan geçer; E1 xk 29.05 sayılır, E2 xk 29.01 sayılmaz → Elmas.
A2 (29.04,41.00): E1 üzerinde, (−0.02,0.02) × (−0.01,0.01) = −0.0002 + 0.0002 = 0 → Elmas.
A3 (29.04,41.0000001): E1'e çapraz −0.000000002; E1 xk 29.0399999 < 29.04, E2 xk 29.0200001 → 0 → `dışarıda`.
A4 (29.03,40.99) → 1 → Elmas. A5 (29.06,40.99): xk 29.05 ve 29.01 küçük → `dışarıda`.
Tek bölge: `zones` alt sınırı (1). Hücre `41.00` aynen kalır.

## no-rows
Sözleşme örneği 4: Örnek 3 alanları, rows [] → columns adres, boylam, enlem, bolge; rows []. Aynı istekte
`outside_label` = `Elmas` → INVALID_INPUT (satırsız da).

## on-edge
Baklava (0,2)-(2,0)-(4,2)-(2,4). Kenarlar K0 (0,2)-(2,0), K1 (2,0)-(4,2), K2 (4,2)-(2,4), K3 (2,4)-(0,2).
- (3,3): K2'de (−2,2) × (−1,1) = 2 − 2 = 0, kutu içinde → Baklava.
- (3.00000001,3): K2 çapraz (−2)(1) − 2(−0.99999999) = −0.00000002 ≠ 0. y = 3: K2 xk 3 < px, K3 xk 1 → 0 → `dış`.
- (2.99999999,3): çapraz 0.00000002; K2 xk 3 > px sayılır, K3 xk 1 → 1 → Baklava.
- (2,4): köşe → Baklava. (2,4.00000001): bütün y'ler küçük → ayrışan kenar yok, kutu dışı → `dış`.
- (2,3.99999999): K2 xk = 4 − 1.99999999 = 2.00000001 > 2 sayılır; K3 xk = 1.99999999 → 1 → Baklava.
- (1,1): K0'da (2,−2) × (1,−1) = −2 + 2 = 0 → Baklava. (0.99999999,1): K0 xk 1 > px sayılır, K1 xk 3 sayılır → 2 → `dış`.

## zone-count
20 kare: Bi (i = 01…20) = (10i,0)-(10i+5,0)-(10i+5,5)-(10i,5). Dışarı `yok`.
(12,2): B01 sağ kenar xk 15 > 12, sol 10 → 1 → B01. (202,2): B01…B19'da bütün xk ≤ 195 < 202 → 0; B20 xk 205 → B20.
(7,2): B01'de 15 ve 10 sayılır → 2, diğerleri de 2 → `yok`. (16,2): B01 0; B02…B20 2'şer → `yok`.
(205,5): B20 köşesi → B20 (önceki bölgelerde 0).
21 bölge ve boş `zones` → INVALID_INPUT.

## vertex-count
Kare (0,0)–(12,12), 50 köşe: alt kenar x = 0, 0.5, 1, 1.5, 2, 3, …, 11 (14), sağ (12,0)…(12,11) (12), üst (12,12)…(1,12)
(12), sol (0,12)…(0,1) (12). Dışarı `" "`.
(6,6): y = 6'da sağda (12,6)-(12,7) ayrışır xk 12 sayılır, (12,5)-(12,6) ayrışmaz (köşeden geçiş bir kez); solda
(0,7)-(0,6) xk 0 sayılmaz → 1 → Kare. (0.25,0): (0,0)-(0.5,0) kenarında → Kare. (12,12) köşe → Kare.
(13,6): xk 12 < 13 → `" "`. (6,12.5): ayrışan kenar yok → `" "`.
3 köşe alt sınırı: collinear ve exact-arithmetic üçgenleri. 2 ve 51 köşe (alta (2.5,0) eklenir) → INVALID_INPUT.

## coordinate-pattern
G = 3·10^31 (32 basamak), H = 10^31. Dev (0,0)-(G,0)-(G,G)-(0,G). Dışarı `dış`.
(G,1): sağ kenarda, (0,G) × (0,1) = 0 → Dev. (H,H): xk G > H, 0 → 1 → Dev.
(G.00000001, 5): sağ kenar kutusu dışı, çapraz −G·0.00000001 ≠ 0; xk G < px, 0 → 0 → `dış`.
(0.00000001,0.00000001): alt kenara çapraz G·0.00000001 ≠ 0; xk G sayılır, 0 sayılmaz → Dev.
(−0.00000001,5): G ve 0 sayılır → 2 → `dış`.
Hücre `10^32` (33 basamak) ve köşe öğesi `0.000000001` (9 kesir) → INVALID_INPUT.

## collinear
İnce (0,0)-(2,0)-(1,0.00000001): (2,0) × (1,0.00000001) = 0.00000002 ≠ 0 → geçerli (3 köşe).
Yarım (10,0)-(11,0)-(12,0)-(12,1): (1,0) × (1,0) = 0 ama (1,0) × (2,1) = 1 ≠ 0 → geçerli. Dışarı `dış`.
- (1,0): İnce (0,0)-(2,0) üzerinde → İnce. (1,0.00000001): köşe → İnce.
- (1.5,0.00000001): İnce'de (−1,0.00000001) × (−0.5,0.00000001) = −0.000000005 ≠ 0, y = 0.00000001'de ayrışan kenar
  yok → 0. Yarım'da (12,0)-(12,1) xk 12 ve (12,1)-(10,0) xk 10.00000002 sayılır → 2 → `dış`.
- (11.5,0.25): İnce 0. Yarım xk 12 sayılır, (12,1)-(10,0) xk 10.5 sayılmaz → Yarım.
- (11,0): İnce y = 0'da xk 2 ve 0 < 11 → 0. Yarım köşesi → Yarım.
- (10.5,0.5): İnce 0. Yarım xk 12 ve 11 > 10.5 → 2 → `dış`.
Doğrudaş (0,0)-(1,1)-(2,2) ve (0,0)-(2,0)-(1,0) → INVALID_INPUT.

## first-zone-wins
Örnek 1, `zones` sırası Doğu, Merkez. S2 (7.5,5) Doğu'da xk 15 sayılır, 5 sayılmaz → Doğu. S4 (10,5): Doğu xk 15 → Doğu.
S1: Doğu'da 5 ve 15 → 2 → Merkez. S8 (0,0): Doğu y = 0'da 5 ve 15 sayılır → 2 → Merkez. Diğerleri değişmez.

## self-intersecting
Sözleşme örneği 2. Kelebek (0,0)-(4,4)-(4,0)-(0,4): k1 (1,2) xk 2, 4, 2 → 3 → Kelebek; k2 (2,1) xk 4, 3 → 2 →
`""`; k3 (2,2) çaprazların kesişimi → Kelebek; k4 (3,2) xk 4 → 1 → Kelebek; k5 (2,0) ışın (4,0) köşesine değip döner,
xk 4 iki kez → 2 → `""`; k6 (4,0) köşe → Kelebek.
Yıldız (20,10)-(26,−8)-(10,4)-(30,4)-(14,−8): y1 (20,0) xk 70/3 = 23⅓ (sayılır), 46/3 = 15⅓, yatay, 74/3 = 24⅔
(sayılır), 50/3 = 16⅔ → 2 → `""` (sarım sayısı 2 olsa da). y2 (20,7) xk 21 sayılır, 19 → 1 → Yıldız.

## vertex-ray
Baklava (on-edge ile aynı). y = 2 ışını (0,2) ve (4,2) köşelerinden geçer.
(−1,2): K3 (4 > 2, 2 > 2 değil) xk 0 > −1 sayılır, K2 xk 4 sayılır, K0 ve K1 ayrışmaz → 2 → `dış`.
(1,2): K3 xk 0 < 1, K2 xk 4 → 1 → Baklava. (5,2): 0 → `dış`.
(−1,4): ışın üst köşeye değer, K2 ve K3'te iki uç da > 4 değil → 0 → `dış`.
(−1,0): ışın alt köşeye değer; K0 (2 > 0, 0 > 0 değil) xk 2 sayılır, K1 xk 2 sayılır → 2 → `dış`.
(4,2): köşe → Baklava.

## orientation
L (saat tersi): (0,0)-(4,0)-(4,2)-(2,2)-(2,4)-(0,4). Saat yönü, (2,2)'den başlayarak: (2,2)-(4,2)-(4,0)-(0,0)-(0,4)-(2,4)
(aynı kenar kümesi, ters yön). Dışarı `yok`.
(1,1): (4,0)-(4,2) xk 4 sayılır, sol xk 0 → 1 → L. (3,3): yalnız (2,2)-(2,4) xk 2 < 3 ve sol 0 → 0 → `yok`.
(3,1): xk 4 → L. (1,3): (2,2)-(2,4) xk 2 > 1 → L. (5,1): xk 4 < 5 → `yok`.
(2,3): (2,2)-(2,4) üzerinde → L. (3,2): yatay (4,2)-(2,2) üzerinde → L. (2,2): iç köşe → L.
Yatay kenar ışını y = 2: (1,2): (4,0)-(4,2) ayrışmaz (2 > 2 değil), yatay (4,2)-(2,2) sayılmaz, (2,2)-(2,4) xk 2 > 1
sayılır, sol 0 → 1 → L. (5,2): 2 ve 0 küçük → `yok`. (−1,2): 2 ve 0 sayılır → 2 → `yok`.
İki vektörün beklenen satırları aynıdır.

## exact-arithmetic
Üçgen A (0,0.1), B (0.3,0.4), C (0,0.4). Dışarı `dış`.
(0.1,0.2): AB'de (0.3,0.3) × (0.1,0.1) = 0.03 − 0.03 = 0 → Üçgen (kayan noktada 0.4 − 0.1 ≠ 0.3 olduğundan çarpım
sıfır çıkmaz; ışın sayımında AB xk = px sayılmaz ve sonuç `dış` olurdu).
(0.1,0.20000001): AB xk 0.10000001 > 0.1 sayılır, CA xk 0 → 1 → Üçgen.
(0.1,0.19999999): AB çapraz −0.000000003 ≠ 0; xk 0.09999999 < 0.1 → 0 → `dış`.
(0.2,0.3): (0.3,0.3) × (0.2,0.2) = 0 → Üçgen. (0.3,0.4): köşe B → Üçgen.

## cell-passthrough
Kare (0,0)-(10,0)-(10,10)-(0,10). Dışarı `dış`. Hücreler değerce: `007`/`5.50` = (7,5.5) → xk 10 → Kare;
`-0`/`-0.0` = (0,0) köşe → Kare; `010.00000000`/`05` = (10,5) sağ kenar → Kare; `-000.5`/`5` = (−0.5,5) → 10 ve 0
sayılır → `dış`; 5. satır 1. satırın aynısı → Kare. `not` (`""`, `abc`, `" "`, `-`) aynen.

## column-name-exact
Sütunlar `X`, `x`, `" "`, `Bolge`; x_column `x`, y_column `" "`, zone_column `bolge`. Z = kare (0,0)–(2,2), dışarı `-`.
1. satır x = 1, y = 1 → sağ xk 2 → Z (`X` = 99 kullanılmaz). 2. satır x = 99 → `-`.

## name-exact
`Merkez` (0,0)–(1,1), `merkez` (2,0)–(3,1), `Merkez ` (4,0)–(5,1) kareleri; dışarı `MERKEZ`.
(0.5,0.5) → Merkez. (2.5,0.5): Merkez'de xk 1 < 2.5 → 0; merkez xk 3 → merkez. (4.5,0.5) → `Merkez ` (sondaki
boşlukla). (6,0.5) → `MERKEZ`.

## nonconsecutive-duplicate-vertex
Kum saati (0,0)-(2,0)-(1,1)-(2,2)-(0,2)-(1,1): V2 = V5, art arda değil. (2,0) × (1,1) = 2 ≠ 0. Dışarı `dış`.
(1,0.5): (2,0)-(1,1) xk 1.5 sayılır, (1,1)-(0,0) xk 0.5 → 1 → Kum saati.
(1,1.5): (1,1)-(2,2) xk 1.5 sayılır, (0,2)-(1,1) xk 0.5 → 1 → Kum saati.
(0.5,1): kenarlara çapraz −0.5; y = 1'de (1,1)-(2,2) ve (0,2)-(1,1) xk 1 > 0.5 → 2 → `dış`.
(1,1): köşe → Kum saati. (1.5,1): çapraz −0.5; xk 1 < 1.5 → 0 → `dış`.
Art arda aynı köşeler (`1`/`1.0`) ve `-0` ile yazılmış kapanış köşesi → INVALID_INPUT.
"""

T = lambda sutunlar, satirlar: {"columns": sutunlar, "rows": satirlar}  # noqa: E731
Z = lambda ad, koseler: {"name": ad, "vertices": [list(k) for k in koseler]}  # noqa: E731


def PIP(satirlar, bolgeler, disari="dış", sutunlar=("id", "x", "y"), x="x", y="y", bolge="bolge"):
    return {"table": T(list(sutunlar), satirlar), "x_column": x, "y_column": y, "zones": bolgeler,
            "outside_label": disari, "zone_column": bolge}


def SONUC(sutunlar, satirlar, sonuclar):
    return {"table": T(list(sutunlar) + ["bolge"], [s + [r] for s, r in zip(satirlar, sonuclar)])}


def KARE(ad, x0, y0, x1, y1):
    return Z(ad, [(x0, y0), (x1, y0), (x1, y1), (x0, y1)])


def NOKTALAR(noktalar):
    return [[f"p{i + 1}", x, y] for i, (x, y) in enumerate(noktalar)]


S3 = ["id", "x", "y"]

# Sözleşme örneği 1
O1_SUT = ["siparis", "x", "y", "not"]
O1_SAT = [["S1", "2", "3", "kapı kodu yok"], ["S2", "7.5", "5", ""], ["S3", "12", "5", "x"], ["S4", "10", "5", ""],
          ["S5", "15", "5.5", ""], ["S6", "15", "10", ""], ["S7", "-0.00000001", "5", ""], ["S8", "-0", "0", ""],
          ["S9", "20", "5", ""]]
MERKEZ = KARE("Merkez", "0", "0", "10", "10")
DOGU = Z("Doğu", [("5", "0"), ("5", "10"), ("15", "10"), ("15", "0")])
# Sözleşme örneği 3
ELMAS = Z("Elmas", [("29.03", "40.97"), ("29.05", "40.99"), ("29.03", "41.01"), ("29.01", "40.99")])
O3_SUT = ["adres", "boylam", "enlem"]
O3_SAT = [["A1", "29.02", "40.99"], ["A2", "29.04", "41.00"], ["A3", "29.04", "41.0000001"], ["A4", "29.03", "40.99"],
          ["A5", "29.06", "40.99"]]


def O3(satirlar, disari="dışarıda", bolgeler=None):
    return PIP(satirlar, bolgeler or [ELMAS], disari, O3_SUT, "boylam", "enlem")


BAKLAVA = Z("Baklava", [("0", "2"), ("2", "0"), ("4", "2"), ("2", "4")])
L_TERS = Z("L", [("0", "0"), ("4", "0"), ("4", "2"), ("2", "2"), ("2", "4"), ("0", "4")])
L_SAAT = Z("L", [("2", "2"), ("4", "2"), ("4", "0"), ("0", "0"), ("0", "4"), ("2", "4")])
L_NOKTA = NOKTALAR([("1", "1"), ("3", "3"), ("3", "1"), ("1", "3"), ("5", "1"), ("2", "3"), ("3", "2"), ("2", "2"),
                    ("1", "2"), ("5", "2"), ("-1", "2")])
L_SONUC = ["L", "yok", "L", "L", "yok", "L", "L", "L", "L", "yok", "yok"]


def BOLGELER(n):
    return [KARE(f"B{i:02d}", str(10 * i), "0", str(10 * i + 5), "5") for i in range(1, n + 1)]


def KOSE50(ek=False):
    alt = ["0", "0.5", "1", "1.5", "2"] + (["2.5"] if ek else []) + [str(i) for i in range(3, 12)]
    return ([(x, "0") for x in alt] + [("12", str(i)) for i in range(0, 12)]
            + [(str(i), "12") for i in range(12, 0, -1)] + [("0", str(i)) for i in range(12, 0, -1)])


G = "3" + "0" * 31
H = "1" + "0" * 31
INCE = Z("İnce", [("0", "0"), ("2", "0"), ("1", "0.00000001")])
YARIM = Z("Yarım", [("10", "0"), ("11", "0"), ("12", "0"), ("12", "1")])
UCGEN = Z("Üçgen", [("0", "0.1"), ("0.3", "0.4"), ("0", "0.4")])
KUM = Z("Kum saati", [("0", "0"), ("2", "0"), ("1", "1"), ("2", "2"), ("0", "2"), ("1", "1")])
KARE10 = KARE("Kare", "0", "0", "10", "10")
KP_SUT = ["no", "x", "y", "not"]
KP_SAT = [["1", "007", "5.50", ""], ["2", "-0", "-0.0", "abc"], ["3", "010.00000000", "05", " "],
          ["4", "-000.5", "5", "-"], ["1", "007", "5.50", ""]]
ADLAR = [KARE("Merkez", "0", "0", "1", "1"), KARE("merkez", "2", "0", "3", "1"), KARE("Merkez ", "4", "0", "5", "1")]
BASIT = [["p1", "1", "1"]]
UC = [("0", "0"), ("2", "0"), ("0", "2")]

O2_SAT = [["k1", "1", "2"], ["k2", "2", "1"], ["k3", "2", "2"], ["k4", "3", "2"], ["k5", "2", "0"], ["k6", "4", "0"],
          ["y1", "20", "0"], ["y2", "20", "7"]]
KELEBEK = Z("Kelebek", [("0", "0"), ("4", "4"), ("4", "0"), ("0", "4")])
YILDIZ = Z("Yıldız", [("20", "10"), ("26", "-8"), ("10", "4"), ("30", "4"), ("14", "-8")])

VEKTORLER = [
    {"id": "multi-zone", "case": "typical", "covers": ["cell-passthrough", "first-zone-wins", "multi-zone", "on-edge"],
     "oracle": "multi-zone",
     "input": PIP(O1_SAT, [MERKEZ, DOGU], "bölge dışı", O1_SUT),
     "expected": SONUC(O1_SUT, O1_SAT, ["Merkez", "Merkez", "Doğu", "Merkez", "Doğu", "Doğu", "bölge dışı", "Merkez",
                                        "bölge dışı"])},
    {"id": "lon-lat-columns", "case": "typical",
     "covers": ["exact-arithmetic", "lon-lat-columns", "vertex-ray", "zone-count"], "oracle": "lon-lat-columns",
     "input": O3(O3_SAT),
     "expected": SONUC(O3_SUT, O3_SAT, ["Elmas", "Elmas", "dışarıda", "Elmas", "dışarıda"])},
    # sınırlar
    {"id": "no-rows", "case": "boundary", "covers": ["no-rows"], "oracle": "no-rows",
     "input": O3([]), "expected": SONUC(O3_SUT, [], [])},
    {"id": "no-rows-outside-equals-name", "case": "invalid", "covers": ["no-rows"], "oracle": "sozlesme",
     "input": O3([], "Elmas")},
    {"id": "on-edge", "case": "boundary", "covers": ["on-edge"], "oracle": "on-edge",
     "input": PIP(NOKTALAR([("3", "3"), ("3.00000001", "3"), ("2.99999999", "3"), ("2", "4"), ("2", "4.00000001"),
                            ("2", "3.99999999"), ("1", "1"), ("0.99999999", "1")]), [BAKLAVA]),
     "expected": SONUC(S3, NOKTALAR([("3", "3"), ("3.00000001", "3"), ("2.99999999", "3"), ("2", "4"),
                                     ("2", "4.00000001"), ("2", "3.99999999"), ("1", "1"), ("0.99999999", "1")]),
                       ["Baklava", "dış", "Baklava", "Baklava", "dış", "Baklava", "Baklava", "dış"])},
    {"id": "zone-count-max", "case": "boundary", "covers": ["zone-count"], "oracle": "zone-count",
     "input": PIP(NOKTALAR([("12", "2"), ("202", "2"), ("7", "2"), ("16", "2"), ("205", "5")]), BOLGELER(20), "yok"),
     "expected": SONUC(S3, NOKTALAR([("12", "2"), ("202", "2"), ("7", "2"), ("16", "2"), ("205", "5")]),
                       ["B01", "B20", "yok", "yok", "B20"])},
    {"id": "zone-count-over", "case": "invalid", "covers": ["zone-count"], "oracle": "sozlesme",
     "input": PIP(NOKTALAR([("12", "2")]), BOLGELER(21), "yok")},
    {"id": "zone-count-empty", "case": "invalid", "covers": ["zone-count"], "oracle": "sozlesme",
     "input": PIP(NOKTALAR([("12", "2")]), [], "yok")},
    {"id": "vertex-count-max", "case": "boundary", "covers": ["blank-outside-label", "vertex-count"],
     "oracle": "vertex-count",
     "input": PIP(NOKTALAR([("6", "6"), ("0.25", "0"), ("12", "12"), ("13", "6"), ("6", "12.5")]),
                  [Z("Kare", KOSE50())], " "),
     "expected": SONUC(S3, NOKTALAR([("6", "6"), ("0.25", "0"), ("12", "12"), ("13", "6"), ("6", "12.5")]),
                       ["Kare", "Kare", "Kare", " ", " "])},
    {"id": "vertex-count-over", "case": "invalid", "covers": ["vertex-count"], "oracle": "sozlesme",
     "input": PIP(NOKTALAR([("6", "6")]), [Z("Kare", KOSE50(ek=True))], " ")},
    {"id": "vertex-count-two", "case": "invalid", "covers": ["vertex-count"], "oracle": "sozlesme",
     "input": PIP(BASIT, [Z("İki", [("0", "0"), ("1", "0")])])},
    {"id": "coordinate-pattern", "case": "boundary", "covers": ["coordinate-pattern"], "oracle": "coordinate-pattern",
     "input": PIP(NOKTALAR([(G, "1"), (H, H), (G + ".00000001", "5"), ("0.00000001", "0.00000001"),
                            ("-0.00000001", "5")]), [KARE("Dev", "0", "0", G, G)]),
     "expected": SONUC(S3, NOKTALAR([(G, "1"), (H, H), (G + ".00000001", "5"), ("0.00000001", "0.00000001"),
                                     ("-0.00000001", "5")]), ["Dev", "Dev", "dış", "Dev", "dış"])},
    {"id": "cell-integer-digits-over", "case": "invalid", "covers": ["coordinate-pattern"], "oracle": "sozlesme",
     "input": PIP([["p1", "1", "1"], ["p2", "1" + "0" * 32, "1"]], [KARE("Dev", "0", "0", G, G)])},
    {"id": "vertex-fraction-digits-over", "case": "invalid", "covers": ["coordinate-pattern"], "oracle": "sozlesme",
     "input": PIP(BASIT, [Z("Kare", [("0", "0"), ("2", "0"), ("2", "2"), ("0.000000001", "2")])])},
    {"id": "collinear-near", "case": "boundary", "covers": ["collinear", "vertex-count"], "oracle": "collinear",
     "input": PIP(NOKTALAR([("1", "0"), ("1", "0.00000001"), ("1.5", "0.00000001"), ("11.5", "0.25"), ("11", "0"),
                            ("10.5", "0.5")]), [INCE, YARIM]),
     "expected": SONUC(S3, NOKTALAR([("1", "0"), ("1", "0.00000001"), ("1.5", "0.00000001"), ("11.5", "0.25"),
                                     ("11", "0"), ("10.5", "0.5")]), ["İnce", "İnce", "dış", "Yarım", "Yarım", "dış"])},
    {"id": "collinear-diagonal", "case": "invalid", "covers": ["collinear"], "oracle": "sozlesme",
     "input": PIP(BASIT, [Z("Çizgi", [("0", "0"), ("1", "1"), ("2", "2")])])},
    {"id": "collinear-backtrack", "case": "invalid", "covers": ["collinear"], "oracle": "sozlesme",
     "input": PIP(BASIT, [KARE("Kare", "0", "0", "2", "2"), Z("Çizgi", [("0", "0"), ("2", "0"), ("1", "0")])])},
    # uçlar
    {"id": "zones-reversed", "case": "edge", "covers": ["first-zone-wins"], "oracle": "first-zone-wins",
     "input": PIP(O1_SAT, [DOGU, MERKEZ], "bölge dışı", O1_SUT),
     "expected": SONUC(O1_SUT, O1_SAT, ["Merkez", "Doğu", "Doğu", "Doğu", "Doğu", "Doğu", "bölge dışı", "Merkez",
                                        "bölge dışı"])},
    {"id": "self-intersecting", "case": "edge", "covers": ["blank-outside-label", "self-intersecting", "vertex-ray"],
     "oracle": "self-intersecting",
     "input": PIP(O2_SAT, [KELEBEK, YILDIZ], ""),
     "expected": SONUC(S3, O2_SAT, ["Kelebek", "", "Kelebek", "Kelebek", "", "Kelebek", "", "Yıldız"])},
    {"id": "vertex-ray", "case": "edge", "covers": ["vertex-ray"], "oracle": "vertex-ray",
     "input": PIP(NOKTALAR([("-1", "2"), ("1", "2"), ("5", "2"), ("-1", "4"), ("-1", "0"), ("4", "2")]), [BAKLAVA]),
     "expected": SONUC(S3, NOKTALAR([("-1", "2"), ("1", "2"), ("5", "2"), ("-1", "4"), ("-1", "0"), ("4", "2")]),
                       ["dış", "Baklava", "dış", "dış", "dış", "Baklava"])},
    {"id": "orientation-ccw", "case": "edge", "covers": ["horizontal-edge", "orientation"], "oracle": "orientation",
     "input": PIP(L_NOKTA, [L_TERS], "yok"), "expected": SONUC(S3, L_NOKTA, L_SONUC)},
    {"id": "orientation-cw", "case": "edge", "covers": ["horizontal-edge", "orientation"], "oracle": "orientation",
     "input": PIP(L_NOKTA, [L_SAAT], "yok"), "expected": SONUC(S3, L_NOKTA, L_SONUC)},
    {"id": "exact-arithmetic", "case": "edge", "covers": ["exact-arithmetic"], "oracle": "exact-arithmetic",
     "input": PIP(NOKTALAR([("0.1", "0.2"), ("0.1", "0.20000001"), ("0.1", "0.19999999"), ("0.2", "0.3"),
                            ("0.3", "0.4")]), [UCGEN]),
     "expected": SONUC(S3, NOKTALAR([("0.1", "0.2"), ("0.1", "0.20000001"), ("0.1", "0.19999999"), ("0.2", "0.3"),
                                     ("0.3", "0.4")]), ["Üçgen", "Üçgen", "dış", "Üçgen", "Üçgen"])},
    {"id": "cell-passthrough", "case": "edge", "covers": ["cell-passthrough", "duplicate-rows"],
     "oracle": "cell-passthrough",
     "input": PIP(KP_SAT, [KARE10], "dış", KP_SUT),
     "expected": SONUC(KP_SUT, KP_SAT, ["Kare", "Kare", "Kare", "dış", "Kare"])},
    {"id": "column-name-exact", "case": "edge", "covers": ["column-name-exact"], "oracle": "column-name-exact",
     "input": PIP([["99", "1", "1", "a"], ["1", "99", "1", "b"]], [KARE("Z", "0", "0", "2", "2")], "-",
                  ["X", "x", " ", "Bolge"], "x", " ", "bolge"),
     "expected": SONUC(["X", "x", " ", "Bolge"], [["99", "1", "1", "a"], ["1", "99", "1", "b"]], ["Z", "-"])},
    {"id": "name-exact", "case": "edge", "covers": ["name-exact"], "oracle": "name-exact",
     "input": PIP(NOKTALAR([("0.5", "0.5"), ("2.5", "0.5"), ("4.5", "0.5"), ("6", "0.5")]), ADLAR, "MERKEZ"),
     "expected": SONUC(S3, NOKTALAR([("0.5", "0.5"), ("2.5", "0.5"), ("4.5", "0.5"), ("6", "0.5")]),
                       ["Merkez", "merkez", "Merkez ", "MERKEZ"])},
    {"id": "nonconsecutive-duplicate-vertex", "case": "edge", "covers": ["nonconsecutive-duplicate-vertex"],
     "oracle": "nonconsecutive-duplicate-vertex",
     "input": PIP(NOKTALAR([("1", "0.5"), ("1", "1.5"), ("0.5", "1"), ("1", "1"), ("1.5", "1")]), [KUM]),
     "expected": SONUC(S3, NOKTALAR([("1", "0.5"), ("1", "1.5"), ("0.5", "1"), ("1", "1"), ("1.5", "1")]),
                       ["Kum saati", "Kum saati", "dış", "Kum saati", "dış"])},
    # geçersiz
    {"id": "consecutive-duplicate-vertex", "case": "invalid", "covers": ["nonconsecutive-duplicate-vertex"],
     "oracle": "sozlesme",
     "input": PIP(BASIT, [Z("Kare", [("0", "0"), ("1", "0"), ("1.0", "0"), ("0", "1")])])},
    {"id": "closing-vertex-repeated", "case": "invalid", "covers": ["nonconsecutive-duplicate-vertex"],
     "oracle": "sozlesme",
     "input": PIP(BASIT, [Z("Üçgen", [("0", "0"), ("1", "0"), ("0", "1"), ("-0", "0")])])},
    {"id": "cell-plus-sign", "case": "invalid", "oracle": "sozlesme",
     "input": PIP([["p1", "1", "1"], ["p2", "+2", "1"]], [Z("Üçgen", UC)])},
    {"id": "cell-empty", "case": "invalid", "oracle": "sozlesme",
     "input": PIP([["p1", "1", "1"], ["p2", "1", ""]], [Z("Üçgen", UC)])},
    {"id": "vertex-json-number", "case": "invalid", "oracle": "sozlesme",
     "input": PIP(BASIT, [{"name": "Üçgen", "vertices": [["0", "0"], ["2", "0"], [0, "2"]]}])},
    {"id": "vertex-three-elements", "case": "invalid", "oracle": "sozlesme",
     "input": PIP(BASIT, [{"name": "Üçgen", "vertices": [["0", "0"], ["2", "0", "0"], ["0", "2"]]}])},
    {"id": "name-blank", "case": "invalid", "covers": ["name-exact"], "oracle": "sozlesme",
     "input": PIP(BASIT, [Z(" \t", UC)])},
    {"id": "duplicate-names", "case": "invalid", "covers": ["name-exact"], "oracle": "sozlesme",
     "input": PIP(BASIT, [KARE("Merkez", "0", "0", "2", "2"), KARE("Merkez", "4", "0", "6", "2")])},
    {"id": "x-column-case", "case": "invalid", "covers": ["column-name-exact"], "oracle": "sozlesme",
     "input": PIP(BASIT, [Z("Üçgen", UC)], x="X")},
    {"id": "zone-column-exists", "case": "invalid", "covers": ["column-name-exact"], "oracle": "sozlesme",
     "input": PIP([["p1", "1", "1", "A"]], [Z("Üçgen", UC)], sutunlar=("id", "x", "y", "bolge"))},
    {"id": "zone-extra-field", "case": "invalid", "oracle": "sozlesme",
     "input": PIP(BASIT, [{**Z("Üçgen", UC), "color": "red"}])},
    {"id": "missing-outside-label", "case": "invalid", "oracle": "sozlesme",
     "input": {k: v for k, v in PIP(BASIT, [Z("Üçgen", UC)]).items() if k != "outside_label"}},
]
