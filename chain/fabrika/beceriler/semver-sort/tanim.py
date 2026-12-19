from fabrika.sema import SUTUN_ADI, TABLO, TABLO_SONUC

AD = "semver-sort"
SURUM = "0.1.0"
GOMULU = ["tablo.py"]
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Parse the version strings in one column of the shared table by Semantic Versioning 2.0.0 and sort the "
            "rows by SemVer precedence, stably, optionally appending the parsed parts and a rank as new columns.")
GOVDE = (
    "Tablonun bir sütunundaki sürüm dizgilerini Semantic Versioning 2.0.0 öncelik kurallarına göre ayrıştırır ve "
    "satırları bu önceliğe göre sıralar.\n\n"
    "Girdi: `table`, `column`, `direction` (`asc` ya da `desc`) zorunlu; `major_column`, `minor_column`, "
    "`patch_column`, `prerelease_column`, `build_column`, `rank_column` isteğe bağlı; başka alan yoktur.\n\n"
    "Sürüm sözdizimi (her hücre bütünüyle uymalıdır):\n"
    "- Çekirdek `ANA.ALT.YAMA`: tam üç sayısal kısım, nokta ile ayrılır. Sayısal kısım `0` ya da `[1-9][0-9]*` "
    "(baştaki sıfır yasak) ve en çok 32 basamaktır.\n"
    "- İsteğe bağlı ön sürüm: çekirdekten hemen sonra `-` ve noktayla ayrılmış bir ya da daha çok tanımlayıcı. "
    "Tanımlayıcı boş olamaz ve yalnız ASCII `[0-9A-Za-z-]` karakterlerinden oluşur. Yalnız rakamdan oluşan "
    "tanımlayıcı sayısaldır (baştaki sıfır yasak, `0` geçerli, en çok 32 basamak); en az bir harf ya da `-` "
    "içeren tanımlayıcı harf-sayılıdır.\n"
    "- İsteğe bağlı derleme üst verisi: sonda `+` ve noktayla ayrılmış bir ya da daha çok tanımlayıcı; boş "
    "tanımlayıcı yasak, karakterler `[0-9A-Za-z-]`, baştaki sıfır serbest. İlk `+` derlemeyi başlatır; ön sürüm "
    "`+` içeremez.\n"
    "- Baştaki `v`/`V`, eksik ya da fazla çekirdek kısmı, boş tanımlayıcı, izin dışı karakter, baştaki ya da "
    "sondaki boşluk (kırpma yapılmaz), boş hücre ve metin olmayan hücre geçersizdir. Tek bir geçersiz sürüm "
    "bütün girdiyi geçersiz yapar.\n\n"
    "Öncelik: ANA, ALT, YAMA sırayla sayısal değerle; çekirdek eşitse ön sürümü olan küçüktür; iki ön sürüm "
    "tanımlayıcı tanımlayıcı soldan karşılaştırılır: ikisi sayısalsa sayısal değerle, ikisi harf-sayılıysa ASCII "
    "bayt sırasıyla (harf duyarlı; önek olan kısa tanımlayıcı küçük), sayısal tanımlayıcı harf-sayılıdan küçük; "
    "ortak öneki eşit olanlardan daha çok tanımlayıcısı olan büyüktür. Derleme üst verisi önceliğe katılmaz.\n\n"
    "Sıralama ve çıkış: `asc` küçükten büyüğe, `desc` büyükten küçüğe. Önceliği eşit satırlar her iki yönde de "
    "girdi sırasını korur. Yinelenen sürüm hata değildir. Çıkış tablosu girdinin bütün sütunlarını aynı sırayla "
    "ve hücreleri değiştirmeden taşır. Verilen isteğe bağlı sütunlar şu sabit sırayla en sona eklenir: "
    "`major_column`, `minor_column`, `patch_column` (girdideki yazımıyla), `prerelease_column` (`-`'den sonraki "
    "ön sürüm metni, `+` öncesine kadar; yoksa `\"\"`), `build_column` (`+`'dan sonraki metin; yoksa `\"\"`), "
    "`rank_column` (çıkıştaki sıra, 1'den başlayan ondalıksız tam sayı; eşit öncelikliler de ardışık farklı "
    "numara alır).\n\n"
    "Önkoşullar: `direction` ve sütun adları satır olmasa da doğrulanır; satırsız tabloda verilen yeni sütun "
    "adları eklenir. Adı geçmeyen sütunların hücreleri denetlenmez. Sütun adları birebir ve harf duyarlı "
    "eşleşir, kırpma yapılmaz; istekteki her sütun adı en az bir boşluk dışı karakter içerir (yalnız U+0020, "
    "sekme, U+000A ya da U+000D karakterlerinden oluşan ad geçersizdir). `column` tabloda vardır; yeni sütunlar "
    "tabloda yoktur ve birbirinden farklıdır. Her satır başlık genişliğindedir. Kurala uymayan tek bir hücre "
    "bütün girdiyi INVALID_INPUT yapar. Kayan nokta yok; sayısal kısımlar tamsayı olarak, metinler ASCII bayt "
    "sırasıyla karşılaştırılır.\n\n"
    "Çıktı hukuki lisans görüşü, sürüm uyumluluğu ya da sözleşme taahhüdü değildir; yalnız SemVer önceliğine "
    "göre sıradır.")
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False,
    "required": ["table", "column", "direction"],
    "description": "Tablo, sürüm sütunu, sıralama yönü ve isteğe bağlı altı yeni sütun adı.",
    "properties": {
        "table": TABLO, "column": SUTUN_ADI, "direction": {"enum": ["asc", "desc"]},
        "major_column": SUTUN_ADI, "minor_column": SUTUN_ADI, "patch_column": SUTUN_ADI,
        "prerelease_column": SUTUN_ADI, "build_column": SUTUN_ADI, "rank_column": SUTUN_ADI,
    },
}
SONUC_SEMASI = TABLO_SONUC
BOLUMLER = ["asc-precedence", "desc-precedence", "parsed-columns"]
SINIRLAR = ["allowed-characters", "column-names", "core-parts", "identifier-empty", "leading-zero", "no-rows",
            "numeric-digits-max", "rank-numbering"]
UCLAR = ["ascii-order", "build-ignored", "duplicates", "hyphen-plus-split", "identifier-count", "numeric-value-order",
         "numeric-vs-alnum", "stable-desc", "unnamed-cells"]
KAPSAM = {
    "asc-precedence": "Sözleşme Örnek 1: aynı çekirdekte alpha < alpha.1 < alpha.beta < beta < beta.2 < beta.11 "
                      "< rc.1 < ön sürümsüz.",
    "desc-precedence": "`desc` sözleşme Örnek 3: büyükten küçüğe; eşit öncelikliler girdi sırasında.",
    "parsed-columns": "Altı yeni sütun sabit sırayla (ana, alt, yama, ön sürüm, derleme, sıra) en sona; yalnız "
                      "derleme ve sıra verilince yalnız ikisi.",
    "numeric-digits-max": "32 basamaklı çekirdek kısmı ve sayısal ön sürüm tanımlayıcısı geçerli ve tamsayı "
                          "olarak karşılaştırılır; 33 basamak INVALID_INPUT.",
    "leading-zero": "`0`, `0.0.0`, `1.2.3-0`, `0a`, `+001`, `+0.00` geçerli; `01.2.3` ve `alpha.01` "
                    "INVALID_INPUT.",
    "identifier-empty": "Tek karakterli tanımlayıcılar geçerli; `1.2.3-`, `1.2.3-a..b`, `1.2.3+` INVALID_INPUT.",
    "core-parts": "Tam üç çekirdek kısmı; `1.2` ve `1.2.3.4` INVALID_INPUT.",
    "allowed-characters": "Kümenin uçları `-`, `0`, `9`, `A`, `Z`, `a`, `z` geçerli; hemen dışındaki `/`, `_` "
                          "ve ASCII dışı harf INVALID_INPUT.",
    "no-rows": "Satırsız tablo: verilen yeni sütun adları eklenir; geçersiz yön satırsız da INVALID_INPUT.",
    "rank-numbering": "11 satırda sıra `1`…`11`, ondalıksız; ANA 9 < 10 < 11 sayısal.",
    "column-names": "Boşluklu ad birebir eşleşir, harf farkı ayrı addır; kırpılmış ad, yalnız boşluk ve sekme "
                    "içeren yeni ad, tabloda olan yeni ad ve iki kez verilen yeni ad INVALID_INPUT.",
    "build-ignored": "Yalnız derlemesi farklı sürümler (`1.4.2`, `+b7`, `+a1`) eşit öncelikli.",
    "stable-desc": "`desc`'te eşit öncelikli satırlar ters çevrilmez, girdi sırasıyla kalır.",
    "duplicates": "Aynı sürüm dizgisi iki satırda: hata değil, ikisi de girdi sırasıyla yer alır.",
    "numeric-vs-alnum": "Sayısal tanımlayıcı harf-sayılıdan küçük: `1` < `10` < `-` < `0a` < `a`; `x.1` < `x.-`.",
    "numeric-value-order": "Sayısal değer, metin sırası değil: `2.9.4` < `2.9.10` < `2.10.0-9` < `2.10.0-18` < "
                           "`2.10.0`; 64 bit üstü 20 ve 21 basamaklı ANA.",
    "identifier-count": "Ortak öneki eşitken çok tanımlayıcılı büyük: alpha < alpha.1 < alpha.1.0 < alpha.1.0.0 "
                        "< alpha.beta.",
    "ascii-order": "ASCII bayt sırası, harf duyarlı: `RC` < `alpha` < `alpha-1` < `rc`; `BETA` < `Beta` < `be` < "
                   "`be-ta` < `be1` < `beta`.",
    "hyphen-plus-split": "İlk `-` ön sürümü, ilk `+` derlemeyi başlatır; ön sürüm ve derleme `-` içerebilir.",
    "unnamed-cells": "Adı geçmeyen sütunlardaki boş, `v1.2`, boşluklu hücreler denetlenmez, aynen taşınır.",
}
ORNEK_GECERLI = "asc-precedence"
ORNEK_GECERSIZ = "leading-zero-core"
OGRETI = ("Her sürüm önce bütünüyle sözdizimine göre ayrıştırılır; tek bir geçersiz hücre bütün girdiyi reddeder. "
          "Öncelik çekirdek kısımlarının tamsayı değeriyle, sonra ön sürüm tanımlayıcılarıyla soldan belirlenir; "
          "derleme üst verisi sıraya katılmaz. Sıralama kararlıdır: eşit öncelikli satırlar her iki yönde girdi "
          "sırasını korur.")
KAYNAK = ("Semantic Versioning 2.0.0 belirtimi (semver.org, metni CC BY 3.0), madde 2, 9, 10 ve 11; kurallar "
          "kendi sözlerimizle yazıldı, metin ve kod kopyalanmadı. Beklenen sıralar beceri koşusundan önce elle, "
          "tanımlayıcılar tek tek ve karakterlerin ASCII kodları onaltılık yazılarak bulundu; ayrıca yalnız "
          "denetim için ayrı bir küçük betikle komşu satır çiftlerinin önceliği karşılaştırıldı (beceri kodu "
          "değil). Ortak `fabrika/tablo.py` gömülü.")

BEKLENEN_MD = """# Önceden belirlenmiş beklenen sonuçlar

Elle bulundu: her sürüm çekirdek, ön sürüm ve derleme parçalarına ayrıldı; çekirdek kısımları tamsayı olarak,
ön sürüm tanımlayıcıları soldan tek tek karşılaştırıldı (sayısal < harf-sayılı; iki sayısal değerle; iki
harf-sayılı ASCII bayt sırasıyla, önek olan küçük; ortak önek eşitse çok tanımlayıcılı büyük). Eşit
öncelikliler girdi sırasında bırakıldı. ASCII kodları onaltılık: `-` 2D, `0` 30, `1` 31, `9` 39, `A` 41,
`B` 42, `E` 45, `R` 52, `Z` 5A, `a` 61, `b` 62, `e` 65, `r` 72, `t` 74, `x` 78, `z` 7A.
Sütunlar aksi yazılmadıkça kod, surum; yeni sütun adları: ana, alt, yama, on, derleme, sira.

Varsayımlar ve notlar (sözleşme açıkça söylemiyor ya da yalnız dolaylı söylüyor):
- Sonuç ortak tablo sonucu biçimindedir: `{"table": {...}}`.
- Derlemede ikinci `+` izin dışı karakterdir (derleme karakterleri `[0-9A-Za-z-]`); bu nokta vektörle
  sınanmadı.
- Girdide tam sayı alanı yoktur; JCS'nin `2.0` → `2` dönüşümüyle ilgili geçersiz vektör gerekmez.
- Sınanmayan sessiz noktalar: U+00A0 gibi listede olmayan boşluk karakterlerinden oluşan ad; harf-sayılı ön
  sürüm ve derleme tanımlayıcılarının uzunluk sınırı; istekte adı geçmeyen tablo başlığının yalnız boşluk
  olması; isteğe bağlı sütun alanına `null` verilmesi.

## asc-precedence
Sözleşme Örnek 1, çekirdek hep 2.3.0. Ön sürümler: SRV-1 yok, SRV-2 beta.11, SRV-3 alpha, SRV-4 rc.1,
SRV-5 alpha.beta, SRV-6 beta.2, SRV-7 alpha.1, SRV-8 beta.
İlk tanımlayıcı: alpha (61) < beta (62) < rc (72). alpha grubu: alpha (tek tanımlayıcı, en küçük) < alpha.1
(sayısal 1) < alpha.beta (harf-sayılı). beta grubu: beta < beta.2 < beta.11 (2 < 11). Ön sürümsüz en büyük.
Sıra: SRV-3, SRV-7, SRV-5, SRV-8, SRV-6, SRV-2, SRV-4, SRV-1.

## desc-precedence
Sözleşme Örnek 3, `desc`, ana/alt/yama/on. 3.2.0 (K-3) en büyük; 3.1.0 (K-1) ile 3.1.0+x (K-4) eşit, girdi
sırası; 3.1.0-rc.2 (K-2) en küçük. Ek sütunlar: K-3 3,2,0,""; K-1 3,1,0,""; K-4 3,1,0,""; K-2 3,1,0,rc.2.

## parsed-columns
Altı sütun, `asc`. P-1 2.0.0+build.20261218, P-2 1.10.0-rc.1+b.2, P-3 1.9.12, P-4 1.10.0, P-5 0.0.0-0.
0.0.0-0 < 1.9.12 < 1.10.0-rc.1 (9 < 10; ön sürümlü küçük) < 1.10.0 < 2.0.0.
Satır ekleri (ana, alt, yama, on, derleme, sira): P-5 0,0,0,0,"",1; P-3 1,9,12,"","",2;
P-2 1,10,0,rc.1,b.2,3; P-4 1,10,0,"","",4; P-1 2,0,0,"",build.20261218,5.
Sütun sırası sabit sırayla; adların abece sırası (alt < ana < derleme …) değil.

Sözleşme Örnek 2, `asc`, derleme ve sira: DG-1 1.4.2+b7, DG-4 1.4.2, DG-5 1.4.2+a1 eşit, girdi sırası;
1.4.2 < 1.4.10 (DG-3) < 1.12.0 (DG-2). derleme: b7, "", a1, "", ""; sira 1–5.

## numeric-digits-max
D9 = 32 tane 9, D9k = 31 tane 9, E31 = 1 ve 31 sıfır (10^31, 32 basamak). ana ve yama sütunları.
N-1 1.0.0-E31, N-2 D9.0.0, N-3 1.0.0-D9k, N-4 1.0.0, N-5 1.0.D9.
1.0.0 ön sürümleri: D9k = 10^31 − 1 < E31 = 10^31 (metin sırasında `9…` > `1…` olurdu). Sonra 1.0.0, sonra
1.0.D9, en büyük D9.0.0. Sıra: N-3, N-1, N-4, N-5, N-2. ana/yama girdideki yazımıyla: N-5 yama D9, N-2 ana D9.
33 basamaklı ALT (33 tane 9) ve 33 basamaklı sayısal ön sürüm → INVALID_INPUT.

## leading-zero
L-1 1.2.3+001, L-2 1.2.3-0a, L-3 0.0.0, L-4 1.2.3-0, L-5 10.0.0, L-6 1.2.3+0.00.
0.0.0 en küçük; 1.2.3-0 (sayısal) < 1.2.3-0a (harf-sayılı); 1.2.3+001 ile 1.2.3+0.00 eşit (derlemede baştaki
sıfır serbest), girdi sırası L-1, L-6; 10.0.0 en büyük. Sıra: L-3, L-4, L-2, L-1, L-6, L-5.
`01.2.3` ve `1.2.3-alpha.01` → INVALID_INPUT.

## identifier-empty
I-1 1.2.3+c, I-2 1.2.3-a.b+c, I-3 1.2.3-a, I-4 1.2.3-a.b; on ve derleme sütunları.
a < a.b (çok tanımlayıcılı büyük); I-2 ile I-4 eşit (derleme farkı), girdi sırası; ön sürümsüz I-1 en büyük.
Sıra: I-3 (a, ""), I-2 (a.b, c), I-4 (a.b, ""), I-1 ("", c).
`1.2.3-`, `1.2.3-a..b`, `1.2.3+` → INVALID_INPUT.

## allowed-characters
C-1 1.0.0-z, C-2 1.0.0-A, C-3 1.0.0--, C-4 1.0.0-Z, C-5 1.0.0-a, C-6 1.0.0-9, C-7 1.0.0-0-,
C-8 1.0.0+-.0.9.A.Z.a.z.
`9` sayısal, en küçük. Harf-sayılılar: `-` 2D < `0-` 30 < `A` 41 < `Z` 5A < `a` 61 < `z` 7A. C-8 ön sürümsüz,
en büyük (derleme tanımlayıcıları `-`, `0`, `9`, `A`, `Z`, `a`, `z` geçerli).
Sıra: C-6, C-3, C-7, C-2, C-4, C-5, C-1, C-8.
Hemen dışı: `_` 5F (`1.2.3-alpha_1`), `/` 2F (`1.2.3+exp/1`), `ı` U+0131 → INVALID_INPUT.

## no-rows
Sözleşme Örnek 7: satırsız, `desc`, sira → columns kod, surum, sira; rows []. `ASC` (harf duyarlı) satırsız
da INVALID_INPUT.

## rank-numbering
`desc`, sira. R-a 9.0.0, R-b 10.0.0, R-c 1.0.0, R-d 11.0.0, R-e 2.0.0, R-f 3.0.0, R-g 4.0.0, R-h 5.0.0,
R-i 6.0.0, R-j 7.0.0, R-k 8.0.0. ANA sayısal: 11 > 10 > 9 > 8 > … > 1.
Sıra: R-d 1, R-b 2, R-a 3, R-k 4, R-j 5, R-i 6, R-h 7, R-g 8, R-f 9, R-e 10, R-c 11.

## column-names
Tablo sütunları kod, ` surum ` (başta ve sonda boşluk), sira; `column` ` surum `, `rank_column` `Sira`
(tablodaki `sira` ile harf farkı: ayrı ad). B-1 1.1.0 (sira hücresi x), B-2 1.0.0 (sira hücresi y), `asc`.
Sıra: B-2, B-1; eski `sira` hücreleri aynen, yeni `Sira` 1, 2.
`column` `surum ` (tabloda `surum`): kırpma yok → INVALID_INPUT. `rank_column` boşluk+sekme → INVALID_INPUT.
`major_column` `kod` (tabloda var) → INVALID_INPUT. `major_column` ve `minor_column` ikisi de `x` →
INVALID_INPUT.

## stable-desc
`desc`. S-1 2.0.0+z, S-2 1.0.0, S-3 2.0.0, S-4 1.0.0-rc.1+b2, S-5 2.0.0+a, S-6 1.0.0-rc.1, S-7 1.0.0.
2.0.0 grubu girdi sırasıyla S-1, S-3, S-5 (z/a derlemesi sırayı etkilemez, `desc` eşitleri ters çevirmez);
1.0.0 grubu S-2, S-7 (yinelenen dizgi); 1.0.0-rc.1 grubu S-4, S-6.
Sıra: S-1, S-3, S-5, S-2, S-7, S-4, S-6.

## numeric-vs-alnum
M-1 1.0.0-0a, M-2 1.0.0-1, M-3 1.0.0--, M-4 1.0.0-10, M-5 1.0.0-a, M-6 1.0.0-x.1, M-7 1.0.0-x.-.
Sayısallar önce: 1 < 10. Harf-sayılılar: `-` 2D < `0a` 30 < `a` 61 < `x` 78. x.1 ile x.-: ikinci tanımlayıcı
sayısal 1 < harf-sayılı `-`. Sıra: M-2, M-4, M-3, M-1, M-5, M-6, M-7.

## numeric-value-order
V-1 2.10.0, V-2 2.9.4, V-3 (20 tane 9).0.0, V-4 (1 ve 20 sıfır).0.0, V-5 2.9.10, V-6 2.10.0-18,
V-7 2.10.0-9.
2.9.4 < 2.9.10 (4 < 10) < 2.10.0-9 < 2.10.0-18 (9 < 18) < 2.10.0 < 10^20 − 1 < 10^20 (2^64 ≈ 1.8·10^19 üstü).
Sıra: V-2, V-5, V-7, V-6, V-1, V-3, V-4.

## identifier-count
IC-1 1.0.0-alpha.1.0, IC-2 1.0.0-alpha.beta, IC-3 1.0.0-alpha, IC-4 1.0.0-alpha.1, IC-5 1.0.0-alpha.1.0.0.
alpha < alpha.1 < alpha.1.0 < alpha.1.0.0 (ortak önek eşit, çok olan büyük) < alpha.beta (ikinci tanımlayıcı
sayısal 1 < beta). Sıra: IC-3, IC-4, IC-1, IC-5, IC-2.

## ascii-order
Sözleşme Örnek 4: ilk tanımlayıcılar rc, RC, alpha-1, alpha. `RC` (52) < `alpha` (61) < `alpha-1` (önek kısa)
< `rc` (72). Sıra: E-2, E-4, E-3, E-1.

## hyphen-plus-split
on ve derleme sütunları. H-1 1.2.3---a- (on `--a-`, derleme ""), H-2 1.2.3-a-b+c-d (`a-b`, `c-d`),
H-3 1.2.3+- ("", `-`), H-4 1.2.3-rc.1+build.7.- (`rc.1`, `build.7.-`), H-5 1.2.3-0.a-1+0 (`0.a-1`, `0`).
İlk tanımlayıcılar: H-5 `0` sayısal en küçük; `--a-` 2D < `a-b` 61 < `rc` 72; H-3 ön sürümsüz en büyük.
Sıra: H-5, H-1, H-2, H-4, H-3.

## unnamed-cells
Sütunlar kod, surum, not. U-1 ("", 1.0.1, v1.2), U-2 (" x ", 1.0.0, ""), U-3 (U-3, 0.9.0, ç ş).
kod ve not denetlenmez. Sıra: U-3, U-2, U-1; hücreler aynen.
"""

T = lambda sutunlar, satirlar: {"columns": sutunlar, "rows": [list(s) for s in satirlar]}  # noqa: E731
KS = ["kod", "surum"]


def SV(satirlar, yon, sutunlar=KS, sutun="surum", **ek):
    return {"table": T(sutunlar, satirlar), "column": sutun, "direction": yon, **ek}


def SONUC(sutunlar, satirlar):
    return {"table": T(sutunlar, satirlar)}


def EK(satir, *ekler):
    return list(satir) + list(ekler)


ALTI = {"major_column": "ana", "minor_column": "alt", "patch_column": "yama", "prerelease_column": "on",
        "build_column": "derleme", "rank_column": "sira"}
D9, D9K, E31 = "9" * 32, "9" * 31, "1" + "0" * 31
D9_33 = "9" * 33
V20, E20 = "9" * 20, "1" + "0" * 20
A = "asc"
Z = "desc"

ORN1 = [("SRV-1", "2.3.0"), ("SRV-2", "2.3.0-beta.11"), ("SRV-3", "2.3.0-alpha"), ("SRV-4", "2.3.0-rc.1"),
        ("SRV-5", "2.3.0-alpha.beta"), ("SRV-6", "2.3.0-beta.2"), ("SRV-7", "2.3.0-alpha.1"), ("SRV-8", "2.3.0-beta")]
ORN2 = [("DG-1", "1.4.2+b7"), ("DG-2", "1.12.0"), ("DG-3", "1.4.10"), ("DG-4", "1.4.2"), ("DG-5", "1.4.2+a1")]
ORN3 = [("K-1", "3.1.0"), ("K-2", "3.1.0-rc.2"), ("K-3", "3.2.0"), ("K-4", "3.1.0+x")]
ORN4 = [("E-1", "1.2.3-rc.1"), ("E-2", "1.2.3-RC.1"), ("E-3", "1.2.3-alpha-1"), ("E-4", "1.2.3-alpha.1")]
PAR = [("P-1", "2.0.0+build.20261218"), ("P-2", "1.10.0-rc.1+b.2"), ("P-3", "1.9.12"), ("P-4", "1.10.0"),
       ("P-5", "0.0.0-0")]
NUM = [("N-1", "1.0.0-" + E31), ("N-2", D9 + ".0.0"), ("N-3", "1.0.0-" + D9K), ("N-4", "1.0.0"),
       ("N-5", "1.0." + D9)]
LZ = [("L-1", "1.2.3+001"), ("L-2", "1.2.3-0a"), ("L-3", "0.0.0"), ("L-4", "1.2.3-0"), ("L-5", "10.0.0"),
      ("L-6", "1.2.3+0.00")]
ID1 = [("I-1", "1.2.3+c"), ("I-2", "1.2.3-a.b+c"), ("I-3", "1.2.3-a"), ("I-4", "1.2.3-a.b")]
KAR = [("C-1", "1.0.0-z"), ("C-2", "1.0.0-A"), ("C-3", "1.0.0--"), ("C-4", "1.0.0-Z"), ("C-5", "1.0.0-a"),
       ("C-6", "1.0.0-9"), ("C-7", "1.0.0-0-"), ("C-8", "1.0.0+-.0.9.A.Z.a.z")]
RANK = [("R-a", "9.0.0"), ("R-b", "10.0.0"), ("R-c", "1.0.0"), ("R-d", "11.0.0"), ("R-e", "2.0.0"),
        ("R-f", "3.0.0"), ("R-g", "4.0.0"), ("R-h", "5.0.0"), ("R-i", "6.0.0"), ("R-j", "7.0.0"), ("R-k", "8.0.0")]
STB = [("S-1", "2.0.0+z"), ("S-2", "1.0.0"), ("S-3", "2.0.0"), ("S-4", "1.0.0-rc.1+b2"), ("S-5", "2.0.0+a"),
       ("S-6", "1.0.0-rc.1"), ("S-7", "1.0.0")]
MIX = [("M-1", "1.0.0-0a"), ("M-2", "1.0.0-1"), ("M-3", "1.0.0--"), ("M-4", "1.0.0-10"), ("M-5", "1.0.0-a"),
       ("M-6", "1.0.0-x.1"), ("M-7", "1.0.0-x.-")]
VAL = [("V-1", "2.10.0"), ("V-2", "2.9.4"), ("V-3", V20 + ".0.0"), ("V-4", E20 + ".0.0"), ("V-5", "2.9.10"),
       ("V-6", "2.10.0-18"), ("V-7", "2.10.0-9")]
CNT = [("IC-1", "1.0.0-alpha.1.0"), ("IC-2", "1.0.0-alpha.beta"), ("IC-3", "1.0.0-alpha"), ("IC-4", "1.0.0-alpha.1"),
       ("IC-5", "1.0.0-alpha.1.0.0")]
HYP = [("H-1", "1.2.3---a-"), ("H-2", "1.2.3-a-b+c-d"), ("H-3", "1.2.3+-"), ("H-4", "1.2.3-rc.1+build.7.-"),
       ("H-5", "1.2.3-0.a-1+0")]
UNN = [("", "1.0.1", "v1.2"), (" x ", "1.0.0", ""), ("U-3", "0.9.0", "ç ş")]
GECERLI2 = [("G-1", "1.2.3"), ("G-2", "1.2.4")]


def BOZUK(surum):
    """İlk satır geçerli, ikinci satırda tek bozuk sürüm."""
    return SV([("G-1", "1.2.3"), ("G-2", surum)], A)


VEKTORLER = [
    # bölümler
    {"id": "asc-precedence", "case": "typical", "covers": ["asc-precedence", "identifier-count"],
     "oracle": "asc-precedence", "input": SV(ORN1, A),
     "expected": SONUC(KS, [ORN1[2], ORN1[6], ORN1[4], ORN1[7], ORN1[5], ORN1[1], ORN1[3], ORN1[0]])},
    {"id": "desc-precedence", "case": "typical", "covers": ["build-ignored", "desc-precedence", "parsed-columns",
                                                             "stable-desc"],
     "oracle": "desc-precedence",
     "input": SV(ORN3, Z, major_column="ana", minor_column="alt", patch_column="yama", prerelease_column="on"),
     "expected": SONUC(KS + ["ana", "alt", "yama", "on"],
                       [EK(ORN3[2], "3", "2", "0", ""), EK(ORN3[0], "3", "1", "0", ""),
                        EK(ORN3[3], "3", "1", "0", ""), EK(ORN3[1], "3", "1", "0", "rc.2")])},
    {"id": "parsed-columns", "case": "typical", "covers": ["asc-precedence", "parsed-columns"],
     "oracle": "parsed-columns", "input": SV(PAR, A, **ALTI),
     "expected": SONUC(KS + ["ana", "alt", "yama", "on", "derleme", "sira"],
                       [EK(PAR[4], "0", "0", "0", "0", "", "1"), EK(PAR[2], "1", "9", "12", "", "", "2"),
                        EK(PAR[1], "1", "10", "0", "rc.1", "b.2", "3"), EK(PAR[3], "1", "10", "0", "", "", "4"),
                        EK(PAR[0], "2", "0", "0", "", "build.20261218", "5")])},
    {"id": "build-and-rank-columns", "case": "typical", "covers": ["build-ignored", "parsed-columns"],
     "oracle": "parsed-columns", "input": SV(ORN2, A, build_column="derleme", rank_column="sira"),
     "expected": SONUC(KS + ["derleme", "sira"],
                       [EK(ORN2[0], "b7", "1"), EK(ORN2[3], "", "2"), EK(ORN2[4], "a1", "3"), EK(ORN2[2], "", "4"),
                        EK(ORN2[1], "", "5")])},
    # sınırlar
    {"id": "numeric-digits-max", "case": "boundary", "covers": ["numeric-digits-max", "numeric-value-order"],
     "oracle": "numeric-digits-max", "input": SV(NUM, A, major_column="ana", patch_column="yama"),
     "expected": SONUC(KS + ["ana", "yama"],
                       [EK(NUM[2], "1", "0"), EK(NUM[0], "1", "0"), EK(NUM[3], "1", "0"), EK(NUM[4], "1", D9),
                        EK(NUM[1], D9, "0")])},
    {"id": "core-digits-over", "case": "invalid", "covers": ["numeric-digits-max"], "oracle": "sozlesme",
     "input": BOZUK("1." + D9_33 + ".0")},
    {"id": "prerelease-digits-over", "case": "invalid", "covers": ["numeric-digits-max"], "oracle": "sozlesme",
     "input": BOZUK("1.0.0-" + D9_33)},
    {"id": "leading-zero-allowed", "case": "boundary", "covers": ["build-ignored", "leading-zero", "numeric-vs-alnum"],
     "oracle": "leading-zero", "input": SV(LZ, A),
     "expected": SONUC(KS, [LZ[2], LZ[3], LZ[1], LZ[0], LZ[5], LZ[4]])},
    {"id": "leading-zero-core", "case": "invalid", "covers": ["leading-zero"], "oracle": "sozlesme",
     "input": SV([("Z-1", "01.2.3")], A)},
    {"id": "leading-zero-prerelease", "case": "invalid", "covers": ["leading-zero"], "oracle": "sozlesme",
     "input": BOZUK("1.2.3-alpha.01")},
    {"id": "single-char-identifiers", "case": "boundary", "covers": ["identifier-count", "identifier-empty"],
     "oracle": "identifier-empty", "input": SV(ID1, A, prerelease_column="on", build_column="derleme"),
     "expected": SONUC(KS + ["on", "derleme"],
                       [EK(ID1[2], "a", ""), EK(ID1[1], "a.b", "c"), EK(ID1[3], "a.b", ""), EK(ID1[0], "", "c")])},
    {"id": "prerelease-empty", "case": "invalid", "covers": ["identifier-empty"], "oracle": "sozlesme",
     "input": BOZUK("1.2.3-")},
    {"id": "prerelease-empty-identifier", "case": "invalid", "covers": ["identifier-empty"], "oracle": "sozlesme",
     "input": BOZUK("1.2.3-a..b")},
    {"id": "build-empty", "case": "invalid", "covers": ["identifier-empty"], "oracle": "sozlesme",
     "input": BOZUK("1.2.3+")},
    {"id": "core-two-parts", "case": "invalid", "covers": ["core-parts"], "oracle": "sozlesme",
     "input": BOZUK("1.2")},
    {"id": "core-four-parts", "case": "invalid", "covers": ["core-parts"], "oracle": "sozlesme",
     "input": BOZUK("1.2.3.4")},
    {"id": "allowed-characters", "case": "boundary", "covers": ["allowed-characters", "ascii-order",
                                                                 "numeric-vs-alnum"],
     "oracle": "allowed-characters", "input": SV(KAR, A),
     "expected": SONUC(KS, [KAR[5], KAR[2], KAR[6], KAR[1], KAR[3], KAR[4], KAR[0], KAR[7]])},
    {"id": "char-underscore", "case": "invalid", "covers": ["allowed-characters"], "oracle": "sozlesme",
     "input": BOZUK("1.2.3-alpha_1")},
    {"id": "char-slash-build", "case": "invalid", "covers": ["allowed-characters"], "oracle": "sozlesme",
     "input": BOZUK("1.2.3+exp/1")},
    {"id": "char-non-ascii", "case": "invalid", "covers": ["allowed-characters"], "oracle": "sozlesme",
     "input": BOZUK("1.2.3-bet\u0131")},
    {"id": "v-prefix", "case": "invalid", "oracle": "sozlesme",
     "input": SV([("V-1", "1.2.3"), ("V-2", "v1.2.4")], A)},
    {"id": "trailing-space", "case": "invalid", "oracle": "sozlesme", "input": BOZUK("1.2.4 ")},
    {"id": "empty-cell", "case": "invalid", "oracle": "sozlesme", "input": BOZUK("")},
    {"id": "no-rows", "case": "boundary", "covers": ["no-rows"], "oracle": "no-rows",
     "input": SV([], Z, rank_column="sira"), "expected": SONUC(KS + ["sira"], [])},
    {"id": "direction-uppercase", "case": "invalid", "covers": ["no-rows"], "oracle": "sozlesme",
     "input": SV([], "ASC")},
    {"id": "rank-numbering", "case": "boundary", "covers": ["desc-precedence", "numeric-value-order",
                                                             "rank-numbering"],
     "oracle": "rank-numbering", "input": SV(RANK, Z, rank_column="sira"),
     "expected": SONUC(KS + ["sira"], [EK(RANK[i], str(n + 1)) for n, i in enumerate([3, 1, 0, 10, 9, 8, 7, 6, 5,
                                                                                      4, 2])])},
    {"id": "column-names-exact", "case": "boundary", "covers": ["column-names"], "oracle": "column-names",
     "input": SV([("B-1", "1.1.0", "x"), ("B-2", "1.0.0", "y")], A, sutunlar=["kod", " surum ", "sira"],
                 sutun=" surum ", rank_column="Sira"),
     "expected": SONUC(["kod", " surum ", "sira", "Sira"], [("B-2", "1.0.0", "y", "1"), ("B-1", "1.1.0", "x", "2")])},
    {"id": "column-not-trimmed", "case": "invalid", "covers": ["column-names"], "oracle": "sozlesme",
     "input": SV(GECERLI2, A, sutun="surum ")},
    {"id": "new-column-whitespace", "case": "invalid", "covers": ["column-names"], "oracle": "sozlesme",
     "input": SV(GECERLI2, A, rank_column=" \t")},
    {"id": "new-column-exists", "case": "invalid", "covers": ["column-names"], "oracle": "sozlesme",
     "input": SV(GECERLI2, A, major_column="kod")},
    {"id": "new-columns-duplicate", "case": "invalid", "covers": ["column-names"], "oracle": "sozlesme",
     "input": SV(GECERLI2, A, major_column="x", minor_column="x")},
    # uçlar
    {"id": "stable-desc", "case": "edge", "covers": ["build-ignored", "duplicates", "stable-desc"],
     "oracle": "stable-desc", "input": SV(STB, Z),
     "expected": SONUC(KS, [STB[0], STB[2], STB[4], STB[1], STB[6], STB[3], STB[5]])},
    {"id": "numeric-vs-alnum", "case": "edge", "covers": ["ascii-order", "numeric-vs-alnum"],
     "oracle": "numeric-vs-alnum", "input": SV(MIX, A),
     "expected": SONUC(KS, [MIX[1], MIX[3], MIX[2], MIX[0], MIX[4], MIX[5], MIX[6]])},
    {"id": "numeric-value-order", "case": "edge", "covers": ["numeric-value-order"], "oracle": "numeric-value-order",
     "input": SV(VAL, A), "expected": SONUC(KS, [VAL[1], VAL[4], VAL[6], VAL[5], VAL[0], VAL[2], VAL[3]])},
    {"id": "identifier-count", "case": "edge", "covers": ["identifier-count"], "oracle": "identifier-count",
     "input": SV(CNT, A), "expected": SONUC(KS, [CNT[2], CNT[3], CNT[0], CNT[4], CNT[1]])},
    {"id": "ascii-order", "case": "edge", "covers": ["ascii-order"], "oracle": "ascii-order",
     "input": SV(ORN4, A), "expected": SONUC(KS, [ORN4[1], ORN4[3], ORN4[2], ORN4[0]])},
    {"id": "hyphen-plus-split", "case": "edge", "covers": ["hyphen-plus-split", "parsed-columns"],
     "oracle": "hyphen-plus-split", "input": SV(HYP, A, prerelease_column="on", build_column="derleme"),
     "expected": SONUC(KS + ["on", "derleme"],
                       [EK(HYP[4], "0.a-1", "0"), EK(HYP[0], "--a-", ""), EK(HYP[1], "a-b", "c-d"),
                        EK(HYP[3], "rc.1", "build.7.-"), EK(HYP[2], "", "-")])},
    {"id": "unnamed-cells", "case": "edge", "covers": ["unnamed-cells"], "oracle": "unnamed-cells",
     "input": SV(UNN, A, sutunlar=["kod", "surum", "not"]),
     "expected": SONUC(["kod", "surum", "not"], [UNN[2], UNN[1], UNN[0]])},
    # şema ve satır genişliği
    {"id": "row-width", "case": "invalid", "oracle": "sozlesme",
     "input": SV([("G-1", "1.2.3"), ("G-2",)], A)},
    {"id": "extra-field", "case": "invalid", "oracle": "sozlesme",
     "input": {**SV(GECERLI2, A), "mode": "strict"}},
]
