from fabrika.sema import SUTUN_ADI, TABLO, TABLO_SONUC

AD = "utm-parse"
SURUM = "0.1.0"
GOMULU = ["tablo.py"]
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Split utm_source, utm_medium and utm_campaign out of the query part of a URL column and append them as "
            "three new columns of the shared table, with a label for missing values. Use it for campaign reports.")
GOVDE = (
    "Her satırda `url_column` hücresinin sorgu kısmından `utm_source`, `utm_medium` ve `utm_campaign` değerlerini "
    "ayırır ve `source_column`, `medium_column`, `campaign_column` adlı üç yeni sütun olarak tablonun sonuna ekler. "
    "Diğer sütunlar ve satır sırası değişmez. Ağ erişimi yoktur; hücre yalnız metin olarak işlenir.\n\n"
    "Girdi: `table`, `url_column`, `source_column`, `medium_column`, `campaign_column`, `missing_label` (boş "
    "olmayan metin); altı alan zorunlu, başka alan yoktur. Adlar birebir dizgi eşitliğiyle karşılaştırılır (harf "
    "duyarlı, kırpma yok; `\" \"` geçerli ad, `\"\"` geçersiz). `url_column` tabloda vardır; üç yeni ad tabloda "
    "yoktur ve birbirinden farklıdır (satır olmasa da denetlenir). Her hücre JSON metnidir.\n\n"
    "- Parça: hücredeki ilk `#` ve sonrası atılır. Sorgu: kalan metinde ilk `?`'ten sonrası; `?` yoksa sorgu yok. "
    "Boş hücre sorgusuzdur.\n"
    "- Sorgu yalnız `&` ile bölünür (`;` ayırıcı değil); boş parçalar atlanır. Her parça ilk `=` ile ad ve "
    "değere ayrılır; `=` yoksa değer boştur.\n"
    "- Çözme: önce `+` boşluğa, sonra `%` ve iki onaltılık basamak bayta; bayt dizisi katı UTF-8 olarak çözülür. "
    "`%2B` → `+`. Bozuk yüzde dizisi ya da geçersiz UTF-8, çözülen bir metinde (her parçanın adı ve seçilen üç "
    "değer) bütün girdiyi geçersiz kılar. Diğer değerler, parça ve yol çözülmez, denetlenmez.\n"
    "- Çözülmüş ad birebir `utm_source`, `utm_medium` ya da `utm_campaign` ise o parametredir. Yinelenen "
    "parametrede soldan ilk geçiş kullanılır; ilki boşsa parametre eksiktir.\n"
    "- Parametre yoksa ya da değeri boş dizgiyse hücreye `missing_label` yazılır; yalnız boşluk olan değer boş "
    "sayılmaz. Değerler olduğu gibi yazılır (harf büyüklüğü korunur, kırpma yok).\n\n"
    "Çıkış: girdi sütunları, sonra kaynak, ortam, kampanya sütunları. Satırsız tablo: yalnız üç ad eklenir. "
    "Kurala uymayan tek bir hücre bütün girdiyi INVALID_INPUT yapar. Ayrılan değerler kampanya kodlarıdır; "
    "kanal sınıflandırması, reklam bütçesi kararı ya da denetlenmiş rapor değildir.")
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False,
    "required": ["table", "url_column", "source_column", "medium_column", "campaign_column", "missing_label"],
    "description": "Tablo, URL sütunu, üç yeni sütun adı ve eksik değer etiketi.",
    "properties": {
        "table": TABLO, "url_column": SUTUN_ADI, "source_column": SUTUN_ADI, "medium_column": SUTUN_ADI,
        "campaign_column": SUTUN_ADI, "missing_label": {"type": "string", "minLength": 1},
    },
}
SONUC_SEMASI = TABLO_SONUC
BOLUMLER = ["campaign-log", "extra-columns"]
SINIRLAR = ["empty-query", "empty-value", "fragment-position", "missing-label", "no-rows", "percent-triplet",
            "utf8-ranges"]
UCLAR = ["case-sensitive-names", "column-names", "duplicate-keys", "encoded-delimiters", "encoded-names",
         "equals-in-value", "label-equals-value", "no-trim", "plus-percent", "raw-non-ascii", "separators",
         "unchecked-parts"]
KAPSAM = {
    "campaign-log": "Kampanya bağlantı günlüğü: üç parametre tam, bir kısmı eksik, sorgusuz, parçada kalan "
                    "parametre, UTF-8 yüzde kodlu değer.",
    "extra-columns": "URL sütunu ortada; diğer sütunlardaki `%ZZ`, `#?`, `utm_source=z` gibi hücreler "
                     "denetlenmez, olduğu gibi kopyalanır.",
    "empty-query": "Boş hücre, `?`, `?&&&`, `#`, `?#...`, `?=`: sorgu yok ya da boş; üçü eksik etiketi. Hemen "
                   "dışı: `?utm_source=a` tek değer.",
    "empty-value": "`utm_source=` ve `=`siz `utm_medium` eksik; hemen dışı `+`, `%20`, `++` boşluk değerleri "
                   "olduğu gibi yazılır.",
    "fragment-position": "`#` ilk `?`'ten önce: sorgu yok; `?` sonrası `#` değeri keser; `#` sonrası `&` "
                         "parametreleri okunmaz.",
    "missing-label": "Tek karakterlik etiket `-` geçerli; boş etiket `\"\"` INVALID_INPUT.",
    "no-rows": "Satırsız tablo: yalnız üç ad eklenir; hemen dışı tek satır. Satırsızken ad çakışması "
               "INVALID_INPUT.",
    "percent-triplet": "`%41`, küçük harfli `%7a`, `%e2%82%ac` geçerli; `%2541` bir kez çözülür (`%41`). Hemen "
                       "dışı: sonda `%4`, `%G1`, `%ZZ` INVALID_INPUT.",
    "utf8-ranges": "U+0080, U+07FF, U+0800, U+D7FF, U+E000, U+FFFF, U+10000, U+10FFFF sınır kod noktaları "
                   "geçerli; hemen dışı aşırı uzun `%C1%BF`, vekil `%ED%A0%80`, U+10FFFF üstü `%F4%90%80%80`, "
                   "yarım `%C4`, tek devam baytı `%80` INVALID_INPUT.",
    "case-sensitive-names": "`UTM_SOURCE`, `Utm_medium`, `utm_Campaign` tanınmaz; sonraki `utm_source` "
                            "tanınır; değerin harf büyüklüğü korunur.",
    "column-names": "Yeni adlar harf duyarlı (`kaynak` ≠ `Kaynak`), yalnız boşluk `\" \"` ve sonda boşluklu ad "
                    "geçerli.",
    "duplicate-keys": "İlk geçiş kullanılır; ilki boşsa eksik; sonraki geçişlerdeki `%ZZ`, `%C4` çözülmez.",
    "encoded-delimiters": "`%26`, `%3D`, `%3F`, `%23` bölmeden sonra çözülür ve değere aittir.",
    "encoded-names": "`utm%5Fsource`, `%75tm_medium`, `utm%5fcampaign` tanınır; `utm_source+` ve "
                     "`utm_campaign%2B` tanınmaz.",
    "equals-in-value": "İlk `=` ayırır: `a=b`, `=x`, `%3D` → `=`; adı boş parça `=z` tanınmaz.",
    "label-equals-value": "Gerçek değer `yok` eksik etiketi `yok` ile aynı yazılır; `YOK` korunur.",
    "no-trim": "URL başındaki ve sonundaki boşluk, ad önündeki boşluk ve değerdeki boşluk kırpılmaz.",
    "plus-percent": "`+` boşluk, `%2B` artı, `%20` boşluk: `a+b%2Bc` → `a b+c`.",
    "raw-non-ascii": "Hücredeki kodlanmamış `ı`, `Ç`, `€` UTF-8 baytı olarak korunur ve yüzde kodluyla "
                     "karışabilir.",
    "separators": "`;` ayırıcı değil; `&&`, baştaki ve sondaki `&` atlanır; sorgudaki sonraki `?` sıradan "
                  "karakter.",
    "unchecked-parts": "Yol, parça ve seçilmeyen parametrelerin değerlerindeki bozuk kodlama denetlenmez; "
                       "sorgusuz URL'deki `%ZZ` de.",
}
ORNEK_GECERLI = "campaign-log"
ORNEK_GECERSIZ = "bad-percent-later-row"
OGRETI = ("URL hücresi önce `#` ile kesilir, sonra ilk `?`'ten sonrası `&` ile parçalanır; her parça ilk `=` ile "
          "ad ve değere ayrılır. Çözme `+` → boşluk, ardından yüzde baytları ve katı UTF-8'dir. Adlar her parçada "
          "çözülür, değerlerden yalnız seçilen üç parametrenin ilk geçişi çözülür. Eksik ya da boş değer yerine "
          "eksik etiketi yazılır; tek bir bozuk kodlama bütün girdiyi reddeder.")
KAYNAK = ("RFC 3986 (sorgu `?`, parça `#`, yüzde kodlama), WHATWG URL Standard "
          "`application/x-www-form-urlencoded` ayrıştırması (`&` bölme, ilk `=`, `+` boşluk) ve RFC 3629 UTF-8 "
          "(U+10FFFF üst sınırı, aşırı uzun kodlama ve vekil kod noktası yasağı). Beklenen hücreler beceri "
          "koşusundan önce elle, parça parça yazıldı; UTF-8 bayt değerleri yalnız aritmetik denetimi için "
          "`bytes.decode` ile ayrıca karşılaştırıldı (beceri kodu değil). Ortak `fabrika/tablo.py` gömülü.")

BEKLENEN_MD = """# Önceden belirlenmiş beklenen sonuçlar

Elle hesaplandı. Her URL hücresi için adımlar: (1) ilk `#` ve sonrası atılır; (2) ilk `?`'ten sonrası sorgu;
(3) `&` ile bölünür, boş parçalar atlanır; (4) her parça ilk `=` ile ad/değer; (5) ad ve seçilen değer: `+` →
boşluk, sonra `%HH` → bayt, katı UTF-8; (6) ilk geçiş; boş değer → eksik etiketi. Çıkış sütunları: girdi
sütunları + kaynak, ortam, kampanya. Aşağıda üçlü (kaynak, ortam, kampanya) sırasıyla yazılır.

Varsayımlar ve notlar:
- Katı UTF-8, RFC 3629'a göre U+10FFFF üstünü (`%F4%90%80%80`) ve tek devam baytını (`%80`) da geçersiz sayar
  (sözleşme "geçerli katı UTF-8 olmaması" der ve RFC 3629'u kaynak gösterir).
- U+FFFF ve U+10FFFF karakter dışı kod noktalarıdır ama geçerli UTF-8'dir; olduğu gibi yazılır.
- Bu becerinin tam sayı alanı yoktur; JSON `2.0` biçimiyle geçersiz vektör yazılmadı (JCS `2.0`'ı `2` yazar).
- Yalnız boşluktan oluşan `missing_label` (`" "`) ve hücrede kodlanmamış vekil kod noktası için sözleşme
  sessizdir; vektör yok.

## campaign-log
Etiket `(yok)`; sütunlar url, tarih.
1. `...?utm_source=bulten&utm_medium=eposta&utm_campaign=YILSONU` → (bulten, eposta, YILSONU).
2. `...?utm_medium=cpc&utm_source=arama` → sıra önemsiz → (arama, cpc, (yok)).
3. `https://example.net/sepet` → `?` yok → üçü (yok).
4. `...?ref=x&utm_campaign=bahar+indirimi` → `+` boşluk → ((yok), (yok), bahar indirimi).
5. `...?utm_source=sosyal&utm_medium=&utm_campaign=g%C3%BCz` → C3 BC = U+00FC ü → (sosyal, (yok), güz).
6. `...?utm_source=ortak#utm_campaign=gizli` → `#` sonrası atılır → (ortak, (yok), (yok)).

## extra-columns
Sütunlar id, link, not; url_column link; yeni adlar src, med, cmp; etiket `-`. `not` sütunundaki `%ZZ`, `#?`,
`utm_source=z` denetlenmez ve kopyalanır.
1. `...?utm_source=a&utm_medium=b&utm_campaign=c` → (a, b, c). 2. `""` → (-, -, -).
3. `http://example.org/x?utm_campaign=Q1` → (-, -, Q1).

## no-rows
columns [url], rows [] → columns [url, kaynak, ortam, kampanya], rows [].
Hemen dışı (tek satır, etiket `-`): `?utm_source=a` → (a, -, -).
Satırsız tabloda `source_column` = `kaynak` tabloda var → INVALID_INPUT.

## empty-query
Etiket `-`. `""`, `?` (sorgu boş), `?&&&` (yalnız boş parçalar), `#` (parça tüm hücre), `https://example.com/?#utm_source=a`
(sorgu `?` ile `#` arası boş), `?=` (ad boş, değer boş; tanınmaz) → hepsi (-, -, -).

## empty-value
Etiket `-`. `?utm_source=&utm_medium&utm_campaign=` → üçü boş → (-, -, -).
Hemen dışı: `?utm_source=+&utm_medium=%20&utm_campaign=++` → (" ", " ", "  ") (iki boşluk); boş sayılmaz.

## percent-triplet
Etiket `-`. `?utm_source=%41&utm_medium=a%7a&utm_campaign=%2541` → (A, az, %41): `%25` → `%`, ardından gelen
`41` düz metin; çözme bir kez yapılır.
`?utm_source=%e2%82%ac&utm_medium=%C3%bc` → küçük/büyük onaltılık karışık → (€, ü, -).
Hemen dışı (her biri ayrı vektör, INVALID_INPUT): `utm_campaign=abc%4` (sonda tek basamak), `utm_medium=%G1`,
3. satırda `utm_source=ara%ZZma` (önceki iki satır geçerli; kısmi sonuç yazılmaz).

## utf8-ranges
Etiket `-`. Bayt → kod noktası:
1. `%C2%80` → U+0080 (en küçük 2 bayt), `%DF%BF` → U+07FF (en büyük 2 bayt), `%E0%A0%80` → U+0800 (en küçük 3 bayt).
2. `%ED%9F%BF` → U+D7FF (vekil aralığının hemen altı), `%EE%80%80` → U+E000 (hemen üstü), `%EF%BF%BF` → U+FFFF.
3. `%F0%90%80%80` → U+10000 (en küçük 4 bayt), `%F4%8F%BF%BF` → U+10FFFF (en büyük), `%E2%82%AC` → U+20AC €.
Hemen dışı (her biri ayrı vektör, INVALID_INPUT): `%C1%BF` (U+007F'nin aşırı uzun yazımı), `%ED%A0%80` (U+D800
vekil), `%F4%90%80%80` (U+110000), `utm_campaign=k%C4` 2. satırda (yarım dizi), `%80` (tek devam baytı).

## fragment-position
Etiket `-`.
1. `https://example.com/#x?utm_source=a` → `#` ilk `?`'ten önce → (-, -, -).
2. `https://example.com/?utm_source=a#` → (a, -, -).
3. `https://example.com/?utm_source=a#b#c&utm_medium=m` → ilk `#` keser → (a, -, -).
4. `https://example.com/?utm_medium=m&utm_source=a#&utm_campaign=c` → (a, m, -).

## missing-label
Tek karakter `-` geçerli (no-rows hemen dışı vektöründe). `missing_label` `""` → INVALID_INPUT.

## plus-percent
`?utm_source=a+b%2Bc&utm_medium=%2B%2B&utm_campaign=x%20y+z` → (a b+c, ++, x y z).

## case-sensitive-names
`?UTM_SOURCE=a&Utm_medium=b&utm_Campaign=c&utm_source=CPC_Arama` → yalnız son parça tanınır → (CPC_Arama, -, -).

## encoded-names
1. `?utm%5Fsource=a&%75tm_medium=b&utm_campaign%2B=c&utm_source+=d` → `%5F` = `_`, `%75` = `u` tanınır;
   `utm_campaign%2B` → `utm_campaign+`, `utm_source+` → `utm_source ` tanınmaz → (a, b, -).
2. `?utm%5fcampaign=k&utm_campaign=z` → küçük harfli `%5f` tanınır, ilk geçiş → (-, -, k).

## duplicate-keys
1. `?utm_source=a&utm_source=b&utm_medium=&utm_medium=x&utm_campaign&utm_campaign=y` → (a, -, -): ilk boşsa eksik.
2. `?utm_source=ilk&utm_source=%ZZ&utm_campaign=c&utm_campaign=%C4` → sonraki değerler çözülmez → (ilk, -, c).

## equals-in-value
`?utm_campaign=a=b&utm_source==x&utm_medium=%3D&=z` → (=x, =, a=b); `=z` adı boş, tanınmaz.

## separators
1. `?utm_source=a;utm_medium=b` → (a;utm_medium=b, -, -). 2. `?&&utm_source=a&&utm_medium=b&` → (a, b, -).
3. `?utm_source=a?b&utm_medium=?` → (a?b, ?, -). 4. `??utm_source=a` → ad `?utm_source` tanınmaz → (-, -, -).

## unchecked-parts
1. `https://example.com/%ZZ/%C4?utm_source=a&x=%ZZ&y=%C0%AF#%ZZ%C4` → (a, -, -).
2. `https://example.com/%ZZ` → sorgu yok, yol denetlenmez → (-, -, -).
3. `?ref=%&utm_medium=b` → `ref` değeri çözülmez → (-, b, -).
Ama adlar her parçada çözülür: `?bo%zuk=1&utm_source=a` ve seçilen üç değer tamamken sondaki `x%G1=1` →
INVALID_INPUT.

## label-equals-value
Etiket `yok`. 1. `?utm_source=yok&utm_medium=YOK` → (yok, YOK, yok). 2. `?utm_campaign=yok` → (yok, yok, yok).

## column-names
Tablo [url, Kaynak]; yeni adlar `kaynak`, `" "`, `kampanya ` → çıkış [url, Kaynak, kaynak, " ", kampanya ];
`?utm_source=a` → (a, -, -); Kaynak hücresi `b` kopyalanır.
`url_column` `URL` (tabloda `url`) → INVALID_INPUT. `source_column` tabloda var, `medium_column` =
`campaign_column` → INVALID_INPUT.

## encoded-delimiters
`?utm_source=a%26utm_medium%3Db&utm_campaign=x%3Fy%23z` → (a&utm_medium=b, -, x?y#z).

## no-trim
1. ` ?utm_source=a ` → sorgu `utm_source=a ` → (a␠, -, -).
2. `? utm_medium=b&utm_campaign= c&utm_source=%20` → ` utm_medium` tanınmaz → (␠, -, ␠c).

## raw-non-ascii
`?utm_source=ılık&utm_medium=%C4%B1%C5%9Fık&utm_campaign=Ç€` → (ılık, ışık, Ç€): C4 B1 = ı, C5 9F = ş.

## Şema ve sözleşme retleri
URL hücresi JSON sayısı; satır genişliği farklı; fazladan alan → INVALID_INPUT.
"""

T = lambda sutunlar, satirlar: {"columns": sutunlar, "rows": satirlar}  # noqa: E731
P = lambda tablo, etiket="-", url="url", s="kaynak", m="ortam", c="kampanya": {  # noqa: E731
    "table": tablo, "url_column": url, "source_column": s, "medium_column": m, "campaign_column": c,
    "missing_label": etiket}
SONUC = lambda sutunlar, satirlar: {"table": T(sutunlar, satirlar)}  # noqa: E731
U = ["url"]
UK = ["url", "kaynak", "ortam", "kampanya"]
EK = lambda satirlar, uclu: [s + list(u) for s, u in zip(satirlar, uclu)]  # noqa: E731
TEK = lambda url: T(U, [[url]])  # noqa: E731
Y = "(yok)"

LOG = [["https://example.net/urun/12?utm_source=bulten&utm_medium=eposta&utm_campaign=YILSONU", "2026-11-02"],
       ["https://example.net/?utm_medium=cpc&utm_source=arama", "2026-11-02"],
       ["https://example.net/sepet", "2026-11-03"],
       ["https://example.net/?ref=x&utm_campaign=bahar+indirimi", "2026-11-03"],
       ["https://example.net/a?utm_source=sosyal&utm_medium=&utm_campaign=g%C3%BCz", "2026-11-04"],
       ["https://example.net/b?utm_source=ortak#utm_campaign=gizli", "2026-11-04"]]
EKSTRA = [["1", "https://example.org/?utm_source=a&utm_medium=b&utm_campaign=c", "%ZZ"],
          ["2", "", "#?"],
          ["3", "http://example.org/x?utm_campaign=Q1", "utm_source=z"]]
BOS_SORGU = [[""], ["?"], ["?&&&"], ["#"], ["https://example.com/?#utm_source=a"], ["?="]]
BOS_DEGER = [["?utm_source=&utm_medium&utm_campaign="], ["?utm_source=+&utm_medium=%20&utm_campaign=++"]]
YUZDE = [["?utm_source=%41&utm_medium=a%7a&utm_campaign=%2541"], ["?utm_source=%e2%82%ac&utm_medium=%C3%bc"]]
UTF8 = [["?utm_source=%C2%80&utm_medium=%DF%BF&utm_campaign=%E0%A0%80"],
        ["?utm_source=%ED%9F%BF&utm_medium=%EE%80%80&utm_campaign=%EF%BF%BF"],
        ["?utm_source=%F0%90%80%80&utm_medium=%F4%8F%BF%BF&utm_campaign=%E2%82%AC"]]
PARCA = [["https://example.com/#x?utm_source=a"], ["https://example.com/?utm_source=a#"],
         ["https://example.com/?utm_source=a#b#c&utm_medium=m"],
         ["https://example.com/?utm_medium=m&utm_source=a#&utm_campaign=c"]]
KODLU_AD = [["?utm%5Fsource=a&%75tm_medium=b&utm_campaign%2B=c&utm_source+=d"], ["?utm%5fcampaign=k&utm_campaign=z"]]
YINELENEN = [["?utm_source=a&utm_source=b&utm_medium=&utm_medium=x&utm_campaign&utm_campaign=y"],
             ["?utm_source=ilk&utm_source=%ZZ&utm_campaign=c&utm_campaign=%C4"]]
AYIRICI = [["?utm_source=a;utm_medium=b"], ["?&&utm_source=a&&utm_medium=b&"], ["?utm_source=a?b&utm_medium=?"],
           ["??utm_source=a"]]
DENETSIZ = [["https://example.com/%ZZ/%C4?utm_source=a&x=%ZZ&y=%C0%AF#%ZZ%C4"], ["https://example.com/%ZZ"],
            ["?ref=%&utm_medium=b"]]
ETIKET = [["?utm_source=yok&utm_medium=YOK"], ["?utm_campaign=yok"]]
KIRPMA = [[" ?utm_source=a "], ["? utm_medium=b&utm_campaign= c&utm_source=%20"]]

VEKTORLER = [
    # bölümler
    {"id": "campaign-log", "case": "typical", "covers": ["campaign-log"], "oracle": "campaign-log",
     "input": P(T(["url", "tarih"], LOG), Y),
     "expected": SONUC(["url", "tarih", "kaynak", "ortam", "kampanya"],
                       EK(LOG, [("bulten", "eposta", "YILSONU"), ("arama", "cpc", Y), (Y, Y, Y),
                                (Y, Y, "bahar indirimi"), ("sosyal", Y, "g\u00fcz"), ("ortak", Y, Y)]))},
    {"id": "extra-columns", "case": "typical", "covers": ["extra-columns"], "oracle": "extra-columns",
     "input": P(T(["id", "link", "not"], EKSTRA), "-", "link", "src", "med", "cmp"),
     "expected": SONUC(["id", "link", "not", "src", "med", "cmp"],
                       EK(EKSTRA, [("a", "b", "c"), ("-", "-", "-"), ("-", "-", "Q1")]))},
    # sınırlar
    {"id": "no-rows", "case": "boundary", "covers": ["no-rows"], "oracle": "no-rows",
     "input": P(T(U, [])), "expected": SONUC(UK, [])},
    {"id": "one-row", "case": "boundary", "covers": ["empty-query", "missing-label", "no-rows"], "oracle": "no-rows",
     "input": P(TEK("?utm_source=a")), "expected": SONUC(UK, [["?utm_source=a", "a", "-", "-"]])},
    {"id": "no-rows-name-clash", "case": "invalid", "covers": ["no-rows"], "oracle": "sozlesme",
     "input": P(T(["url", "kaynak"], []))},
    {"id": "empty-query", "case": "boundary", "covers": ["empty-query"], "oracle": "empty-query",
     "input": P(T(U, BOS_SORGU)), "expected": SONUC(UK, EK(BOS_SORGU, [("-", "-", "-")] * 6))},
    {"id": "empty-value", "case": "boundary", "covers": ["empty-value"], "oracle": "empty-value",
     "input": P(T(U, BOS_DEGER)), "expected": SONUC(UK, EK(BOS_DEGER, [("-", "-", "-"), (" ", " ", "  ")]))},
    {"id": "percent-valid", "case": "boundary", "covers": ["percent-triplet"], "oracle": "percent-triplet",
     "input": P(T(U, YUZDE)), "expected": SONUC(UK, EK(YUZDE, [("A", "az", "%41"), ("\u20ac", "\u00fc", "-")]))},
    {"id": "percent-one-digit-end", "case": "invalid", "covers": ["percent-triplet"], "oracle": "sozlesme",
     "input": P(TEK("?utm_campaign=abc%4"))},
    {"id": "percent-non-hex", "case": "invalid", "covers": ["percent-triplet"], "oracle": "sozlesme",
     "input": P(TEK("?utm_medium=%G1"))},
    {"id": "bad-percent-later-row", "case": "invalid", "covers": ["percent-triplet"], "oracle": "sozlesme",
     "input": P(T(U, [["?utm_source=a"], ["?utm_medium=b"], ["?utm_source=ara%ZZma"]]))},
    {"id": "utf8-ranges", "case": "boundary", "covers": ["utf8-ranges"], "oracle": "utf8-ranges",
     "input": P(T(U, UTF8)),
     "expected": SONUC(UK, EK(UTF8, [("\u0080", "\u07ff", "\u0800"), ("\ud7ff", "\ue000", "\uffff"),
                                     ("\U00010000", "\U0010ffff", "\u20ac")]))},
    {"id": "utf8-overlong", "case": "invalid", "covers": ["utf8-ranges"], "oracle": "sozlesme",
     "input": P(TEK("?utm_source=%C1%BF"))},
    {"id": "utf8-surrogate", "case": "invalid", "covers": ["utf8-ranges"], "oracle": "sozlesme",
     "input": P(TEK("?utm_medium=%ED%A0%80"))},
    {"id": "utf8-above-max", "case": "invalid", "covers": ["utf8-ranges"], "oracle": "sozlesme",
     "input": P(TEK("?utm_campaign=%F4%90%80%80"))},
    {"id": "utf8-half-sequence", "case": "invalid", "covers": ["utf8-ranges"], "oracle": "sozlesme",
     "input": P(T(U, [["?utm_campaign=kis"], ["?utm_campaign=k%C4"]]))},
    {"id": "utf8-lone-continuation", "case": "invalid", "covers": ["utf8-ranges"], "oracle": "sozlesme",
     "input": P(TEK("?utm_source=a%80"))},
    {"id": "fragment-position", "case": "boundary", "covers": ["fragment-position"], "oracle": "fragment-position",
     "input": P(T(U, PARCA)),
     "expected": SONUC(UK, EK(PARCA, [("-", "-", "-"), ("a", "-", "-"), ("a", "-", "-"), ("a", "m", "-")]))},
    {"id": "missing-label-empty", "case": "invalid", "covers": ["missing-label"], "oracle": "sozlesme",
     "input": P(TEK("?utm_source=a"), "")},
    # uçlar
    {"id": "plus-percent", "case": "edge", "covers": ["plus-percent"], "oracle": "plus-percent",
     "input": P(TEK("?utm_source=a+b%2Bc&utm_medium=%2B%2B&utm_campaign=x%20y+z")),
     "expected": SONUC(UK, [["?utm_source=a+b%2Bc&utm_medium=%2B%2B&utm_campaign=x%20y+z", "a b+c", "++",
                             "x y z"]])},
    {"id": "case-sensitive-names", "case": "edge", "covers": ["case-sensitive-names"],
     "oracle": "case-sensitive-names",
     "input": P(TEK("?UTM_SOURCE=a&Utm_medium=b&utm_Campaign=c&utm_source=CPC_Arama")),
     "expected": SONUC(UK, [["?UTM_SOURCE=a&Utm_medium=b&utm_Campaign=c&utm_source=CPC_Arama", "CPC_Arama", "-",
                             "-"]])},
    {"id": "encoded-names", "case": "edge", "covers": ["encoded-names"], "oracle": "encoded-names",
     "input": P(T(U, KODLU_AD)), "expected": SONUC(UK, EK(KODLU_AD, [("a", "b", "-"), ("-", "-", "k")]))},
    {"id": "duplicate-keys", "case": "edge", "covers": ["duplicate-keys"], "oracle": "duplicate-keys",
     "input": P(T(U, YINELENEN)), "expected": SONUC(UK, EK(YINELENEN, [("a", "-", "-"), ("ilk", "-", "c")]))},
    {"id": "equals-in-value", "case": "edge", "covers": ["equals-in-value"], "oracle": "equals-in-value",
     "input": P(TEK("?utm_campaign=a=b&utm_source==x&utm_medium=%3D&=z")),
     "expected": SONUC(UK, [["?utm_campaign=a=b&utm_source==x&utm_medium=%3D&=z", "=x", "=", "a=b"]])},
    {"id": "separators", "case": "edge", "covers": ["separators"], "oracle": "separators",
     "input": P(T(U, AYIRICI)),
     "expected": SONUC(UK, EK(AYIRICI, [("a;utm_medium=b", "-", "-"), ("a", "b", "-"), ("a?b", "?", "-"),
                                        ("-", "-", "-")]))},
    {"id": "unchecked-parts", "case": "edge", "covers": ["unchecked-parts"], "oracle": "unchecked-parts",
     "input": P(T(U, DENETSIZ)),
     "expected": SONUC(UK, EK(DENETSIZ, [("a", "-", "-"), ("-", "-", "-"), ("-", "b", "-")]))},
    {"id": "bad-name-encoding", "case": "invalid", "covers": ["unchecked-parts"], "oracle": "sozlesme",
     "input": P(TEK("?bo%zuk=1&utm_source=a"))},
    {"id": "bad-name-after-params", "case": "invalid", "covers": ["unchecked-parts"], "oracle": "sozlesme",
     "input": P(TEK("?utm_source=a&utm_medium=b&utm_campaign=c&x%G1=1"))},
    {"id": "label-equals-value", "case": "edge", "covers": ["label-equals-value"], "oracle": "label-equals-value",
     "input": P(T(U, ETIKET), "yok"),
     "expected": SONUC(UK, EK(ETIKET, [("yok", "YOK", "yok"), ("yok", "yok", "yok")]))},
    {"id": "column-names", "case": "edge", "covers": ["column-names"], "oracle": "column-names",
     "input": P(T(["url", "Kaynak"], [["?utm_source=a", "b"]]), "-", "url", "kaynak", " ", "kampanya "),
     "expected": SONUC(["url", "Kaynak", "kaynak", " ", "kampanya "], [["?utm_source=a", "b", "a", "-", "-"]])},
    {"id": "url-column-case", "case": "invalid", "covers": ["column-names"], "oracle": "sozlesme",
     "input": P(TEK("?utm_source=a"), "-", "URL")},
    {"id": "source-column-exists", "case": "invalid", "covers": ["column-names"], "oracle": "sozlesme",
     "input": P(T(["url", "tarih"], [["?utm_source=a", "2026-11-02"]]), "-", "url", "tarih")},
    {"id": "medium-equals-campaign", "case": "invalid", "covers": ["column-names"], "oracle": "sozlesme",
     "input": P(TEK("?utm_source=a"), "-", "url", "kaynak", "ortam", "ortam")},
    {"id": "encoded-delimiters", "case": "edge", "covers": ["encoded-delimiters"], "oracle": "encoded-delimiters",
     "input": P(TEK("?utm_source=a%26utm_medium%3Db&utm_campaign=x%3Fy%23z")),
     "expected": SONUC(UK, [["?utm_source=a%26utm_medium%3Db&utm_campaign=x%3Fy%23z", "a&utm_medium=b", "-",
                             "x?y#z"]])},
    {"id": "no-trim", "case": "edge", "covers": ["no-trim"], "oracle": "no-trim",
     "input": P(T(U, KIRPMA)), "expected": SONUC(UK, EK(KIRPMA, [("a ", "-", "-"), (" ", "-", " c")]))},
    {"id": "raw-non-ascii", "case": "edge", "covers": ["raw-non-ascii"], "oracle": "raw-non-ascii",
     "input": P(TEK("?utm_source=\u0131l\u0131k&utm_medium=%C4%B1%C5%9F\u0131k&utm_campaign=\u00c7\u20ac")),
     "expected": SONUC(UK, [["?utm_source=\u0131l\u0131k&utm_medium=%C4%B1%C5%9F\u0131k&utm_campaign=\u00c7\u20ac",
                             "\u0131l\u0131k", "\u0131\u015f\u0131k", "\u00c7\u20ac"]])},
    # şema ve sözleşme retleri
    {"id": "url-cell-number", "case": "invalid", "oracle": "sozlesme", "input": P(T(U, [["?utm_source=a"], [12]]))},
    {"id": "row-width", "case": "invalid", "oracle": "sozlesme",
     "input": P(T(["url", "tarih"], [["?utm_source=a", "x"], ["?utm_source=b"]]))},
    {"id": "extra-field", "case": "invalid", "oracle": "sozlesme",
     "input": {**P(TEK("?utm_source=a")), "term_column": "terim"}},
]
