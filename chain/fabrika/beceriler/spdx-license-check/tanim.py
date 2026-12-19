from fabrika.sema import SUTUN_ADI, TABLO, TABLO_SONUC

AD = "spdx-license-check"
SURUM = "0.1.0"
GOMULU = ["tablo.py"]
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Parse the SPDX license expression in each row and label it allowed, denied or invalid against given "
            "license and exception id lists, appended as a new column of the shared table. Use it for SBOM checks.")
GOVDE = (
    "Her satırda `expression_column` hücresindeki SPDX lisans ifadesini ayrıştırır, `allowed_licenses` ve "
    "`allowed_exceptions` listelerine göre izinli, izinsiz ya da geçersiz olarak etiketler ve etiketi "
    "`output_column` adıyla tablonun sonuna ekler; `normalized_column` verilmişse ardından normalize ifadeyi yazar. "
    "Diğer sütunlar ve satır sırası değişmez. Kaynak: SPDX Specification 2.3, Annex D (lisans ifadesi sözdizimi ve "
    "öncelik); kurallar kendi sözlerimizle yazılmıştır. Çıktı hukuki lisans görüşü, sözleşme taahhüdü ya da "
    "performans değerlendirmesi değildir; yalnız verilen listeye göre sözdizimsel bir denetimdir. Kimliklerin "
    "gerçek SPDX listesinde bulunup bulunmadığı denetlenmez.\n\n"
    "Girdi: `table`, `expression_column`, `allowed_licenses`, `labels` (tam olarak `allowed`, `denied`, `invalid`), "
    "`output_column` zorunlu; `allowed_exceptions` (yoksa boş liste) ve `normalized_column` isteğe bağlı; başka "
    "alan yok.\n\n"
    "- Sözcükleme: izinli karakterler ASCII harf ve rakam, `.`, `-`, `+`, `:`, `(`, `)` ve ayraç olarak yalnız "
    "boşluk (U+0020); başka her karakter ifadeyi geçersiz yapar. Baştaki, sondaki ve ardışık boşluklar yok sayılır; "
    "`(` ve `)` kendi başına sözcüktür; geri kalan en uzun `[A-Za-z0-9.+:-]` dizileri birer sözcüktür. Tam olarak "
    "`AND`, `OR`, `WITH` işleçtir (büyük harf zorunlu); `and`, `or`, `with` kimlik sözcüğüdür.\n"
    "- Lisans terimi: kimlik `^[A-Za-z0-9.-]+$` ve isteğe bağlı hemen bitişik tek `+`; `LicenseRef-` ile başlayan "
    "kimlik (önekten sonra en az bir `[A-Za-z0-9.-]`, `+` yok); `DocumentRef-<id>:LicenseRef-<id>` (iki id boş "
    "olmayan `[A-Za-z0-9.-]+`, `+` yok). Önekler ASCII harf duyarsız tanınır; `:` yalnız belge başvurusunda geçer. "
    "İstisna kimliği `^[A-Za-z0-9.-]+$`.\n"
    "- Dilbilgisi (WITH > AND > OR): `ifade := ve-ifadesi (\"OR\" ve-ifadesi)*`, `ve-ifadesi := öğe (\"AND\" "
    "öğe)*`, `öğe := terim [\"WITH\" istisna] | \"(\" ifade \")\"`. `WITH` parantezli ifadeye uygulanamaz. Boş "
    "parantez, eşleşmeyen parantez, art arda iki terim, işleçle başlayan ya da biten ifade, eksik istisna, boş ya "
    "da yalnız boşluklu hücre geçersizdir. İç içe parantez derinliği en çok 64.\n"
    "- Değerlendirme: kimlik eşleşmesi bütün terim dizgisiyle (`+` dahil) ASCII harf duyarsız; `X+` yalnız listede "
    "`X+` varsa izinli, sürüm genişletmesi yok. `T WITH E`: T izinli ve E istisna listesinde ise izinli. AND hepsi, "
    "OR en az biri. Sonuç `labels.allowed`, `labels.denied` ya da sözdizimi bozuksa `labels.invalid`; bozuk ifade "
    "yalnız satır etiketidir.\n"
    "- Normalize ifade: sözcükler tek boşlukla birleşir; `(`'dan sonra ve `)`'dan önce boşluk yok; harfler ve "
    "gereksiz parantezler korunur. Geçersiz satırda `\"\"`.\n\n"
    "Önkoşullar (satır olmasa da): `allowed_licenses` her öğesi tek bir lisans terimi (çevresinde boşluk yok), "
    "`allowed_exceptions` her öğesi istisna kimliği; iki listenin her birinde harf duyarsız yinelenen öğe yok. "
    "Etiketler boş olmayan, yalnız boşluktan oluşmayan ve birbirinden farklı metinler. Sütun adları birebir, harf "
    "duyarlı, kırpmasız eşleşir; istekteki her sütun adı en az bir boşluk dışı karakter içerir; `expression_column` "
    "tabloda vardır; yeni sütunlar tabloda yoktur ve birbirinden farklıdır. Her satır başlık genişliğindedir. "
    "Kurala uymayan istek bütün girdiyi INVALID_INPUT yapar. Satırsız tablo: yalnız yeni sütun adları eklenir.\n\n"
    "Belirlenimli: harf katlama yalnız ASCII A–Z/a–z üzerindedir; yerel ayar kullanılmaz.")
ETIKET = {"type": "string", "minLength": 1}
LISTE = {"type": "array", "items": {"type": "string"}}
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False,
    "required": ["table", "expression_column", "allowed_licenses", "labels", "output_column"],
    "description": "Tablo, ifade sütunu, izinli lisans ve istisna kimlikleri, üç etiket, yeni etiket sütunu ve "
                   "isteğe bağlı normalize sütunu.",
    "properties": {
        "table": TABLO, "expression_column": SUTUN_ADI, "allowed_licenses": LISTE, "allowed_exceptions": LISTE,
        "labels": {"type": "object", "additionalProperties": False, "required": ["allowed", "denied", "invalid"],
                   "properties": {"allowed": ETIKET, "denied": ETIKET, "invalid": ETIKET}},
        "output_column": SUTUN_ADI, "normalized_column": SUTUN_ADI,
    },
}
SONUC_SEMASI = TABLO_SONUC
BOLUMLER = ["and-or-expressions", "license-refs", "single-ids", "with-exceptions"]
SINIRLAR = ["allowed-list-items", "duplicate-list-items", "empty-allowed-list", "exception-list-items", "labels",
            "nesting-depth", "new-columns", "no-rows", "optional-fields", "plus-suffix"]
UCLAR = ["case-insensitive-match", "character-set", "column-name-exact", "lowercase-operators", "normalization",
         "operator-precedence", "other-columns", "prefix-case", "syntax-errors", "with-on-group"]
KAPSAM = {
    "single-ids": "Tek kimlikli ifadeler: listedekiler izinli, listede olmayan ve uydurma `Foo-1` izinsiz; baş ve "
                  "son boşluk normalize ifadede atılır.",
    "and-or-expressions": "AND hepsi, OR en az biri; parantezli alt ifadeler ve dört terimli zincirler.",
    "with-exceptions": "`T WITH E`: lisans ve istisna izinliyse izinli; biri değilse izinsiz; WITH öğesi AND ve OR "
                       "içinde.",
    "license-refs": "`LicenseRef-` ve `DocumentRef-…:LicenseRef-…` terimleri bütün dizgiyle eşleşir; aynı "
                    "LicenseRef başka belge önekiyle izinsiz.",
    "plus-suffix": "Bitişik tek `+` geçerli ve yalnız listede `+`'lı yazım varsa izinli; `MIT++`, `MIT +`, `+`, "
                   "`M+IT`, `+MIT` ve başvurulara eklenen `+` geçersiz.",
    "nesting-depth": "64 iç içe parantez geçerli, 65 geçersiz (satır etiketi).",
    "allowed-list-items": "Liste öğesi üç terim biçiminden biri; çevresinde boşluklu, bileşik ve `+`'lı LicenseRef "
                          "öğe INVALID_INPUT.",
    "exception-list-items": "İstisna listesi `^[A-Za-z0-9.-]+$` öğeleri; `+`'lı öğe INVALID_INPUT.",
    "duplicate-list-items": "Harf duyarsız yinelenen öğe (her listede ayrı) INVALID_INPUT; `GPL-2.0` ile `GPL-2.0+` "
                            "ve iki listede aynı öğe yineleme değildir.",
    "empty-allowed-list": "Boş `allowed_licenses`: her geçerli ifade izinsiz, bozuk ifade geçersiz.",
    "optional-fields": "`allowed_exceptions` ve `normalized_column` yazılmazsa istisna listesi boş, tek yeni sütun.",
    "labels": "Etiketler birebir yazılır (boşluklu da); iki etiket aynı ya da biri yalnız boşluk INVALID_INPUT, "
              "satırsız tabloda da.",
    "no-rows": "Satırsız tablo: iki yeni sütun adı, `rows` boş; liste ve etiket kuralları satırsız da uygulanır.",
    "new-columns": "Yeni sütun adı harf büyüklüğüyle ayrılıyorsa geçerli; tablodaki ada eşit, iki yeni ad eşit ya da "
                   "yalnız boşluk ad INVALID_INPUT.",
    "case-insensitive-match": "`mit`, `APACHE-2.0`, `Bsd-3-clause` ve büyük harfli istisna izinli; normalize ifade "
                              "harfleri değiştirmez.",
    "prefix-case": "`licenseref-`, `LICENSEREF-`, `documentref-` önekleri tanınır; önekli sözcük biçime uymazsa "
                   "geçersiz; tiresiz `LicenseRef` sıradan kimlik.",
    "lowercase-operators": "`and`, `Or`, `with` işleç değil: iki terim arasında ifadeyi bozar, tek başına kimliktir.",
    "operator-precedence": "WITH > AND > OR: soldan sağa okunsaydı farklı çıkacak ifadeler.",
    "syntax-errors": "Çift işleç, işleçle başlama/bitme, boş, eksik ve fazla parantez, art arda terim, eksik ya da "
                     "biçimsiz istisna, boş ve yalnız boşluk hücre: `gecersiz`, normalize `\"\"`.",
    "with-on-group": "Parantezli öğeye WITH geçersiz; WITH öğesinin kendisi parantez içinde geçerli.",
    "character-set": "Sekme, U+00A0, U+3000, satır sonu, virgül, alt çizgi, noktalı virgül, `İ` ve tam genişlikli "
                     "harfler geçersiz; `.` ve `-` kimlikte geçerli.",
    "normalization": "Boşluklar teke iner, `(` sonrası ve `)` öncesi boşluk yok, `)AND(` ayrılır, gereksiz "
                     "parantez ve harfler korunur.",
    "other-columns": "Adı geçmeyen sütunlardaki boşluk, sekme ve boş hücreler aynen taşınır; yinelenen satırlar ayrı.",
    "column-name-exact": "Sütun adları birebir: `Ifade` ile `ifade` ayrı; baş/son boşluklu yeni ad kırpılmaz; "
                         "`IFADE` adlı ifade sütunu yoksa INVALID_INPUT.",
}
ORNEK_GECERLI = "and-or-expressions"
ORNEK_GECERSIZ = "labels-equal"
OGRETI = ("İfade önce sözcüklere ayrılır, sonra WITH > AND > OR önceliğiyle ayrıştırılır. Her terim bütün dizgisiyle, "
          "ASCII harf duyarsız olarak izinli listeyle karşılaştırılır; `+` sürüm genişletmesi değildir, yazımın "
          "parçasıdır. AND bütün terimlerin, OR en az birinin izinli olmasını ister; WITH hem lisansın hem istisnanın "
          "izinli olmasını ister. Sözdizimi bozuk ifade bütün girdiyi değil, yalnız o satırı `invalid` etiketiyle "
          "işaretler; liste, etiket ya da sütun adı kuralına uymayan istek ise bütün girdiyi reddeder.")
KAYNAK = ("Sözdizimi ve öncelik: SPDX Specification 2.3, Annex D (SPDX License Expressions) tanımı, sözleşmedeki "
          "kendi sözlerimizle; belirtim ve lisans metinleri kopyalanmadı. Vektörlerdeki `LicenseRef-` ve "
          "`DocumentRef-` adları ile `Foo-1` uydurmadır. Beklenen etiketler beceri koşusundan önce elle, her ifade "
          "sözcüklere ayrılıp öncelik ağacı yazılarak hesaplandı; parantez derinliği ve karakter kodları ayrıca "
          "dizgi uzunluğu sayımıyla denetlendi (beceri kodu değil). Ortak `fabrika/tablo.py` gömülü.")

BEKLENEN_MD = """# Önceden belirlenmiş beklenen sonuçlar

Elle hesaplandı. Her ifade önce sözcüklere ayrıldı (boşluk ayraç, `(` ve `)` tek başına sözcük, geri kalan en uzun
`[A-Za-z0-9.+:-]` dizisi), sonra WITH > AND > OR önceliğiyle ağaç yazıldı ve terimler listeyle harf duyarsız,
bütün dizgiyle karşılaştırıldı. Aksi yazılmadıkça:
L = [MIT, Apache-2.0, BSD-3-Clause, GPL-2.0-only], E = [Classpath-exception-2.0], etiketler izinli / izinsiz /
gecersiz, tablo sütunları bilesen, ifade; çıkış `durum`, normalize sütunu varsa `normal`. Geçersiz satırın
normalize hücresi `""`. Hiçbir sonuç hukuki lisans görüşü değildir.

Varsayımlar ve sözleşmenin sessiz kaldığı noktalar (vektörle sınanmadı):
- Etiketlerin "birbirinden farklı" kuralı birebir mi yoksa harf duyarsız mı karşılaştırılır, yazılmamış; yalnız
  harf büyüklüğüyle ayrılan etiketler sınanmadı.
- "Yalnız boşluktan oluşan" etiket için hangi karakterlerin boşluk sayıldığı yazılmamış; yalnız U+0020 sınandı.
- Tablonun kendi sütun adlarından (istekte geçmeyen) yalnız boşluk olanların geçersiz olup olmadığı açık değil;
  sınanmadı. İstek alanı yalnız boşluk olunca geçersizdir (sınandı).
- `AND`, `OR`, `WITH` yazımlı liste öğeleri kimlik desenine uyar ama ifade içinde işleçtir; liste öğesi olarak
  geçerli olup olmadıkları yazılmamış; sınanmadı. Aynı nedenle `WITH AND` gibi istisna yerine işleç gelen biçim
  sınanmadı (yalnız `WITH WITH` sınandı: işleç istisna kimliği değildir, eksik istisna).
- Yalnız `.` ya da `-` karakterlerinden oluşan kimlik (`.`, `--`) desene uyar; sınanmadı.
- İstisna listesinde `LicenseRef-` önekli öğe istisna desenine uyar; SPDX 2.3 bunu öngörmez; sınanmadı.
- Parantez derinliği aynı anda açık parantez sayısının en büyüğü olarak alındı (`(((MIT)))` derinlik 3).
- Tam sayı alanı olmadığından JSON `2.0`/`2` tuzağı bu becerinin girdisinde yoktur.
- Sonuç ortak tablo sonucu biçimindedir: `{"table": {...}}`.

## single-ids
Normalize sütunu `normal`. MIT → izinli, `MIT`. Apache-2.0 → izinli. Zlib → listede yok → izinsiz. ` GPL-2.0-only  `
→ baş/son boşluk yok sayılır → tek terim GPL-2.0-only → izinli, normalize `GPL-2.0-only`. GPL-3.0-only → izinsiz
(GPL-2.0-only ile aynı değil). Foo-1 → uydurma ama kimlik desenine uyar → geçerli, listede yok → izinsiz.
BSD-3-Clause → izinli.

## and-or-expressions
`MIT AND Apache-2.0` → ikisi izinli → izinli. `MIT AND Zlib` → Zlib izinsiz → izinsiz. `Zlib OR BSD-3-Clause` → BSD
izinli → izinli. `Zlib OR GPL-3.0-only` → ikisi de değil → izinsiz. `MIT AND (Zlib OR Apache-2.0)` → parantez:
Apache izinli → doğru; MIT doğru → izinli. `(MIT OR Zlib) AND (GPL-3.0-only OR ISC)` → sağ grup yanlış → izinsiz.
`Zlib OR ISC OR MIT` → MIT → izinli. `MIT AND Apache-2.0 AND BSD-3-Clause AND GPL-2.0-only` → dördü izinli → izinli.

## with-exceptions
`GPL-2.0-only WITH Classpath-exception-2.0` → T izinli, E listede → izinli. `GPL-2.0-only WITH LLVM-exception` → E
listede yok → izinsiz. `Zlib WITH Classpath-exception-2.0` → T izinsiz → izinsiz. `GPL-2.0-only WITH
Classpath-exception-2.0 AND MIT` → (G WITH C) AND MIT → izinli. `MIT OR GPL-3.0-only WITH LLVM-exception` → MIT OR
(G3 WITH LLVM) → MIT → izinli. `GPL-2.0-only WITH Classpath-exception-2.0 OR Zlib` → sol kol → izinli. Normalize
ifadeler girdiyle aynı (tek boşluklu).

## license-refs
Tablo paket, ifade. Liste [MIT, LicenseRef-ic-1, DocumentRef-tedarik:LicenseRef-ozel], E. `LicenseRef-ic-1` →
izinli. `LicenseRef-ic-2` → geçerli, listede yok → izinsiz. `DocumentRef-tedarik:LicenseRef-ozel` → tek terim,
listede → izinli. `DocumentRef-baska:LicenseRef-ozel` → bütün dizgi farklı → izinsiz. `LicenseRef-ozel` → listede
yalnız belge önekli yazım var → izinsiz. `MIT AND LicenseRef-ic-1` → izinli. `LicenseRef-ic-1 WITH
Classpath-exception-2.0` → T izinli, E izinli → izinli. `Apache-2.0 OR DocumentRef-tedarik:LicenseRef-ozel` → sağ
kol → izinli. Normalize ifadeler girdiyle aynı.

## plus-suffix
Liste [Apache-2.0, GPL-2.0+, MIT], E, tablo paket, ifade. `GPL-2.0+` → listede aynı yazım → izinli. `GPL-2.0` →
listede yalnız `+`'lı → izinsiz. `MIT+` → listede yalnız `MIT` → izinsiz (genişletme yok). `gpl-2.0+` → harf
duyarsız → izinli, normalize `gpl-2.0+`. `GPL-2.0+ WITH Classpath-exception-2.0` → izinli. `MIT++` (çift +),
`MIT +` (ayrı sözcük `+`), `+` (önünde kimlik yok), `M+IT` (`+` sonda değil), `+MIT` (`+` başta),
`LicenseRef-a+` ve `DocumentRef-a:LicenseRef-b+` (başvuruya `+` eklenemez) → gecersiz, `""`.

## nesting-depth
D1 = 64 × `(` + `MIT` + 64 × `)` (131 karakter) → derinlik 64 → geçerli, izinli, normalize aynı. D2 = 65 × `(` +
`MIT` + 65 × `)` → 65 > 64 → gecersiz. D3 = 64 × `(` + `Zlib` + 64 × `)` → geçerli, izinsiz, normalize aynı.
D4 = 63 × `(` + `MIT AND (Zlib)` + 63 × `)` → en derin nokta Zlib: 63 + 1 = 64 → geçerli; MIT AND Zlib → izinsiz;
normalize aynı (boşluklar zaten tek, `(` sonrası ve `)` öncesi yok). D5 = 64 × `(` + `MIT AND (Zlib)` + 64 × `)` →
64 + 1 = 65 → gecersiz.

## allowed-list-items
Liste [GPL-2.0+, GPL-2.0, LicenseRef-x, DocumentRef-d:LicenseRef-y, MIT] (üç biçim de geçerli öğe; `GPL-2.0` ile
`GPL-2.0+` harf duyarsız da farklı dizgi → yineleme değil), istisna listesi yazılmadı, normalize yok.
`GPL-2.0+` → izinli. `GPL-2.0` → izinli. `licenseref-X` → harf duyarsız LicenseRef-x → izinli.
`DocumentRef-d:LicenseRef-y` → izinli. `LicenseRef-y` → izinsiz. `GPL-2.0+ AND GPL-2.0 AND MIT` → izinli.
Geçersiz istekler (vektörleri sözleşme maddesine dayanır): [` MIT`] çevresinde boşluk; [MIT, `Apache-2.0 AND MIT`]
bileşik; [MIT, `LicenseRef-ic+`] satırsız tabloda da → INVALID_INPUT.

## exception-list-items
Lisanslar [MIT, GPL-2.0-only], istisnalar [LLVM-exception, Classpath-exception-2.0, MIT] (iki listede aynı `MIT`
yineleme değil: kural her liste için ayrı). `GPL-2.0-only WITH llvm-exception` → harf duyarsız → izinli.
`GPL-2.0-only WITH Classpath-exception-2.0` → izinli. `MIT WITH MIT` → T izinli, istisna `MIT` istisna listesinde →
izinli. `MIT WITH GPL-2.0-only` → istisna listesinde yok → izinsiz. İstisna listesi [LLVM-exception+] → `+`
istisnada olamaz → INVALID_INPUT.

## duplicate-list-items
[Apache-2.0, MIT, APACHE-2.0] → harf duyarsız yineleme → INVALID_INPUT. İstisnalar [llvm-exception,
LLVM-Exception] → INVALID_INPUT (satırsız). Geçerli sınır: allowed-list-items ve exception-list-items vektörleri.

## empty-allowed-list
Lisans listesi [], istisna listesi [] (açıkça), normalize `normal`. `MIT` → izinsiz, `MIT`. `LicenseRef-a OR MIT`
→ izinsiz. `MIT OR` → gecersiz, `""`. `GPL-2.0-only WITH Classpath-exception-2.0` → T izinsiz → izinsiz.

## optional-fields
Lisanslar [GPL-2.0-only, MIT], `allowed_exceptions` ve `normalized_column` yazılmadı → istisna listesi boş, tek
yeni sütun `durum`. `GPL-2.0-only WITH Classpath-exception-2.0` → istisna listede değil → izinsiz.
`GPL-2.0-only` → izinli. `MIT OR GPL-2.0-only WITH Classpath-exception-2.0` → MIT → izinli.

## labels
Etiketler allowed ` evet ` (baş ve son boşluklu), denied `Hayir`, invalid `?`: `MIT` → ` evet ` (kırpılmaz),
`Zlib` → `Hayir`, `MIT AND` → `?`. Geçersiz: allowed = invalid = `tamam` (satırsız tabloda da); denied `   `
(yalnız boşluk) → INVALID_INPUT.

## no-rows
Tablo bilesen, ifade, rows []; normalize `normal` → columns [bilesen, ifade, durum, normal], rows [].

## new-columns
output_column `Ifade`, normalized_column `IFADE`; tabloda `ifade` var: birebir eşleşme harf duyarlı → iki ad yeni ve
birbirinden farklı → geçerli. `mit` → izinli, normalize `mit`. Columns [bilesen, ifade, Ifade, IFADE].
Geçersiz: output = normalized = `durum`; output `bilesen` (tabloda var); normalized `ifade` (tabloda var); output
`  ` (yalnız boşluk) → INVALID_INPUT.

## case-insensitive-match
L, E, normalize. `mit`, `APACHE-2.0`, `Bsd-3-clause` → izinli, normalize harfleri aynen. `Mit AND apache-2.0` →
izinli, `Mit AND apache-2.0`. `GPL-2.0-ONLY WITH CLASSPATH-EXCEPTION-2.0` → ikisi harf duyarsız eşleşir → izinli.
`zlib` → izinsiz.

## prefix-case
Liste [LicenseRef-ic-1, DocumentRef-tedarik:LicenseRef-ozel, MIT], E, normalize. `LICENSEREF-IC-1` → önek
tanınır, harf duyarsız eşleşir → izinli. `licenseref-ic-1+` → LicenseRef biçimi, `+` eklenemez → gecersiz (önek
tanınmasaydı kimlik + `+` sayılırdı). `documentref-TEDARIK:licenseref-OZEL` → izinli. `DocumentRef-tedarik` →
DocumentRef- ile başlıyor ama `:LicenseRef-` yok → gecersiz. `LicenseRef-` → önekten sonra karakter yok → gecersiz.
`DocumentRef-:LicenseRef-ozel` → ilk id boş → gecersiz. `DocumentRef-tedarik:LicenseRef-` → ikinci id boş →
gecersiz. `DocumentRef-tedarik:MIT` → ikinci kısım LicenseRef değil → gecersiz. `MIT:ozel` → `:` yalnız belge
başvurusunda → gecersiz. `LicenseRef` (tiresiz) → önek değil, sıradan kimlik → izinsiz, `LicenseRef`.

## lowercase-operators
L, E, normalize. `MIT and Apache-2.0` → üç kimlik art arda → gecersiz. `MIT Or Zlib` → gecersiz. `GPL-2.0-only with
Classpath-exception-2.0` → gecersiz. `and` → tek kimlik terimi → geçerli, listede yok → izinsiz, `and`. `With` →
izinsiz, `With`. `MIT AND Apache-2.0` → izinli (karşılaştırma).

## operator-precedence
L, E, normalize yok. Doğru ağaç ve soldan sağa okuma:
`MIT OR Zlib AND ISC` = M ∨ (Z ∧ I) → izinli (soldan sağa (M ∨ Z) ∧ I izinsiz olurdu).
`Zlib AND ISC OR MIT` = (Z ∧ I) ∨ M → izinli. `Zlib AND (ISC OR MIT)` → Z yanlış → izinsiz.
`(MIT OR Zlib) AND ISC` → I yanlış → izinsiz. `MIT AND Zlib OR Apache-2.0 AND BSD-3-Clause` = (M ∧ Z) ∨ (A ∧ B) →
izinli (soldan sağa ((M ∧ Z) ∨ A) ∧ B de doğru; sağdan gruplama M ∧ (Z ∨ (A ∧ B)) de doğru). `GPL-2.0-only WITH
LLVM-exception OR MIT` → MIT → izinli. `MIT AND GPL-2.0-only WITH LLVM-exception` = M ∧ (G WITH LLVM) → LLVM
listede yok → izinsiz. `MIT OR Zlib AND ISC AND Apache-2.0` = M ∨ (Z ∧ I ∧ A) → izinli (soldan sağa izinsiz).

## syntax-errors
L, E, normalize. Karşılaştırma `MIT OR Apache-2.0` → izinli. Hepsi gecersiz, `""`: `MIT AND AND Apache-2.0` (çift
işleç), `OR MIT` (işleçle başlar), `MIT OR` (işleçle biter), `AND` (yalnız işleç), `()` (boş parantez), `(MIT`
(kapanmayan), `MIT)` (fazla), `MIT (Apache-2.0)` ve `MIT Apache-2.0` (art arda iki öğe), `)MIT(`, `(MIT OR) Zlib`,
`""` (boş hücre), `    ` (yalnız boşluk).
WITH hataları (ayrı vektör): karşılaştırma `GPL-2.0-only WITH Classpath-exception-2.0` → izinli. `MIT WITH` (eksik
istisna), `WITH Classpath-exception-2.0` (işleçle başlar), `GPL-2.0-only WITH Classpath-exception-2.0 WITH
LLVM-exception` (WITH tek terime bir kez), `GPL-2.0-only WITH (Classpath-exception-2.0)` (istisna parantez olamaz),
`GPL-2.0-only WITH LLVM-exception+` (istisnada `+` yok), `GPL-2.0-only WITH DocumentRef-a:LicenseRef-b` (istisnada
`:` yok), `GPL-2.0-only WITH WITH Classpath-exception-2.0` (işleç istisna değildir) → gecersiz.

## with-on-group
L, E, normalize. `(GPL-2.0-only) WITH Classpath-exception-2.0` → WITH parantezli öğeye → gecersiz. `(GPL-2.0-only
WITH Classpath-exception-2.0)` → izinli, aynı. `(MIT OR Zlib) WITH Classpath-exception-2.0` → gecersiz. `Zlib OR
(GPL-2.0-only WITH Classpath-exception-2.0)` → izinli, aynı. `((GPL-2.0-only WITH Classpath-exception-2.0)) AND MIT`
→ izinli, aynı.

## character-set
L, E, normalize. Hepsi gecersiz, `""`: `MIT<U+0009>OR Zlib` (sekme), `MIT<U+00A0>OR Zlib`, `MIT,Apache-2.0`,
`M<U+0130>T` (İ), `MIT<U+000A>` (satır sonu), `MIT_2` (alt çizgi), `Apache-2.0;`, `MIT<U+3000>`,
`MIT OR <U+FF2D><U+FF29><U+FF34>` (tam genişlikli MIT). `MIT.1-a` → `.` ve `-` kimlikte izinli → geçerli, listede yok
→ izinsiz, `MIT.1-a`.

## normalization
L, E, normalize. `  MIT   OR   Zlib  ` → izinli, `MIT OR Zlib`. `(MIT)AND(Zlib)` → sözcükler ( MIT ) AND ( Zlib ) →
izinsiz, `(MIT) AND (Zlib)`. `( ( MIT ) )` → izinli, `((MIT))`. `((MIT OR Zlib))AND ISC` → izinsiz,
`((MIT OR Zlib)) AND ISC`. `GPL-2.0-only   WITH   Classpath-exception-2.0` → izinli, tek boşluklu.
`mit OR ZLIB` → izinli, harfler aynen. `(MIT)OR(Zlib)AND(ISC)` = M ∨ (Z ∧ I) → izinli, `(MIT) OR (Zlib) AND (ISC)`.
`MIT AND(Apache-2.0 OR Zlib )` → izinli, `MIT AND (Apache-2.0 OR Zlib)`.

## other-columns
Tablo not, ifade, bos; not ve bos hücreleri (` `, sekme, `x  y`, boş) denetlenmez, aynen taşınır. Satırlar
MIT → izinli, MIT → izinli, Zlib → izinsiz, MIT → izinli (1. ve 4. satır aynı: yinelenen satır hata değil, ayrı
işlenir). Columns [not, ifade, bos, durum].

## column-name-exact
Tablo Ifade, ifade, bilesen; expression_column `ifade` birebir ikinci sütunu seçer. output_column ` durum` (baş
boşluk), normalized_column `normal ` (son boşluk): boşluk dışı karakter var, kırpılmaz. B1: ifade `Zlib` → izinsiz,
`Zlib` (Ifade sütunundaki `MIT` kullanılmaz). B2: ifade `MIT` → izinli, `MIT`. Columns [Ifade, ifade, bilesen,
` durum`, `normal `]. Geçersiz: tablo bilesen, ifade iken expression_column `IFADE` → INVALID_INPUT.
"""

T = lambda sutunlar, satirlar: {"columns": sutunlar, "rows": satirlar}  # noqa: E731
L = ["MIT", "Apache-2.0", "BSD-3-Clause", "GPL-2.0-only"]
E = ["Classpath-exception-2.0"]
ET = {"allowed": "izinli", "denied": "izinsiz", "invalid": "gecersiz"}
BI = ["bilesen", "ifade"]
YOK = object()


def S(satirlar, lisans=L, istisna=E, etiket=ET, cikis="durum", normal=None, sutunlar=BI, ifade="ifade"):
    d = {"table": T(sutunlar, satirlar), "expression_column": ifade, "allowed_licenses": lisans, "labels": etiket,
         "output_column": cikis}
    if istisna is not YOK:
        d["allowed_exceptions"] = istisna
    if normal is not None:
        d["normalized_column"] = normal
    return d


def SATIR(onek, ifadeler):
    return [[f"{onek}{i}", x] for i, x in enumerate(ifadeler, 1)]


def EK(satirlar, *sutunlar):
    return [s + [c[i] for c in sutunlar] for i, s in enumerate(satirlar)]


def SON(sutunlar, satirlar):
    return {"table": T(sutunlar, satirlar)}


I, Z, G = "izinli", "izinsiz", "gecersiz"
BIDN = BI + ["durum", "normal"]
BID = BI + ["durum"]
PI = ["paket", "ifade"]
PIDN = PI + ["durum", "normal"]

TEK = ["MIT", "Apache-2.0", "Zlib", " GPL-2.0-only  ", "GPL-3.0-only", "Foo-1", "BSD-3-Clause"]
TEK_R = SATIR("K", TEK)
VEOR = ["MIT AND Apache-2.0", "MIT AND Zlib", "Zlib OR BSD-3-Clause", "Zlib OR GPL-3.0-only",
        "MIT AND (Zlib OR Apache-2.0)", "(MIT OR Zlib) AND (GPL-3.0-only OR ISC)", "Zlib OR ISC OR MIT",
        "MIT AND Apache-2.0 AND BSD-3-Clause AND GPL-2.0-only"]
VEOR_R = SATIR("A", VEOR)
WITH = ["GPL-2.0-only WITH Classpath-exception-2.0", "GPL-2.0-only WITH LLVM-exception",
        "Zlib WITH Classpath-exception-2.0", "GPL-2.0-only WITH Classpath-exception-2.0 AND MIT",
        "MIT OR GPL-3.0-only WITH LLVM-exception", "GPL-2.0-only WITH Classpath-exception-2.0 OR Zlib"]
WITH_R = SATIR("W", WITH)
REF_L = ["MIT", "LicenseRef-ic-1", "DocumentRef-tedarik:LicenseRef-ozel"]
REF = ["LicenseRef-ic-1", "LicenseRef-ic-2", "DocumentRef-tedarik:LicenseRef-ozel", "DocumentRef-baska:LicenseRef-ozel",
       "LicenseRef-ozel", "MIT AND LicenseRef-ic-1", "LicenseRef-ic-1 WITH Classpath-exception-2.0",
       "Apache-2.0 OR DocumentRef-tedarik:LicenseRef-ozel"]
REF_R = SATIR("R", REF)
ARTI_L = ["Apache-2.0", "GPL-2.0+", "MIT"]
ARTI = ["GPL-2.0+", "GPL-2.0", "MIT+", "gpl-2.0+", "GPL-2.0+ WITH Classpath-exception-2.0", "MIT++", "MIT +", "+",
        "M+IT", "+MIT", "LicenseRef-a+", "DocumentRef-a:LicenseRef-b+"]
ARTI_R = SATIR("P", ARTI)
D64 = "(" * 64 + "MIT" + ")" * 64
D65 = "(" * 65 + "MIT" + ")" * 65
D64Z = "(" * 64 + "Zlib" + ")" * 64
D64B = "(" * 63 + "MIT AND (Zlib)" + ")" * 63
D65B = "(" * 64 + "MIT AND (Zlib)" + ")" * 64
DERIN_R = SATIR("D", [D64, D65, D64Z, D64B, D65B])
LIST_L = ["GPL-2.0+", "GPL-2.0", "LicenseRef-x", "DocumentRef-d:LicenseRef-y", "MIT"]
LIST = ["GPL-2.0+", "GPL-2.0", "licenseref-X", "DocumentRef-d:LicenseRef-y", "LicenseRef-y",
        "GPL-2.0+ AND GPL-2.0 AND MIT"]
LIST_R = SATIR("F", LIST)
IST = ["GPL-2.0-only WITH llvm-exception", "GPL-2.0-only WITH Classpath-exception-2.0", "MIT WITH MIT",
       "MIT WITH GPL-2.0-only"]
IST_R = SATIR("X", IST)
BOS = ["MIT", "LicenseRef-a OR MIT", "MIT OR", "GPL-2.0-only WITH Classpath-exception-2.0"]
BOS_R = SATIR("Y", BOS)
OPS = ["GPL-2.0-only WITH Classpath-exception-2.0", "GPL-2.0-only", "MIT OR GPL-2.0-only WITH Classpath-exception-2.0"]
OPS_R = SATIR("O", OPS)
HARF = ["mit", "APACHE-2.0", "Bsd-3-clause", "Mit AND apache-2.0", "GPL-2.0-ONLY WITH CLASSPATH-EXCEPTION-2.0", "zlib"]
HARF_R = SATIR("C", HARF)
ONEK = ["LICENSEREF-IC-1", "licenseref-ic-1+", "documentref-TEDARIK:licenseref-OZEL", "DocumentRef-tedarik",
        "LicenseRef-", "DocumentRef-:LicenseRef-ozel", "DocumentRef-tedarik:LicenseRef-", "DocumentRef-tedarik:MIT",
        "MIT:ozel", "LicenseRef"]
ONEK_R = SATIR("Q", ONEK)
KUCUK = ["MIT and Apache-2.0", "MIT Or Zlib", "GPL-2.0-only with Classpath-exception-2.0", "and", "With",
         "MIT AND Apache-2.0"]
KUCUK_R = SATIR("U", KUCUK)
ONC = ["MIT OR Zlib AND ISC", "Zlib AND ISC OR MIT", "Zlib AND (ISC OR MIT)", "(MIT OR Zlib) AND ISC",
       "MIT AND Zlib OR Apache-2.0 AND BSD-3-Clause", "GPL-2.0-only WITH LLVM-exception OR MIT",
       "MIT AND GPL-2.0-only WITH LLVM-exception", "MIT OR Zlib AND ISC AND Apache-2.0"]
ONC_R = SATIR("V", ONC)
SOZ = ["MIT OR Apache-2.0", "MIT AND AND Apache-2.0", "OR MIT", "MIT OR", "AND", "()", "(MIT", "MIT)",
       "MIT (Apache-2.0)", "MIT Apache-2.0", ")MIT(", "(MIT OR) Zlib", "", "    "]
SOZ_R = SATIR("G", SOZ)
WHATA = ["GPL-2.0-only WITH Classpath-exception-2.0", "MIT WITH", "WITH Classpath-exception-2.0",
         "GPL-2.0-only WITH Classpath-exception-2.0 WITH LLVM-exception",
         "GPL-2.0-only WITH (Classpath-exception-2.0)", "GPL-2.0-only WITH LLVM-exception+",
         "GPL-2.0-only WITH DocumentRef-a:LicenseRef-b", "GPL-2.0-only WITH WITH Classpath-exception-2.0"]
WHATA_R = SATIR("H", WHATA)
GRUP = ["(GPL-2.0-only) WITH Classpath-exception-2.0", "(GPL-2.0-only WITH Classpath-exception-2.0)",
        "(MIT OR Zlib) WITH Classpath-exception-2.0", "Zlib OR (GPL-2.0-only WITH Classpath-exception-2.0)",
        "((GPL-2.0-only WITH Classpath-exception-2.0)) AND MIT"]
GRUP_R = SATIR("J", GRUP)
KAR = ["MIT\tOR Zlib", "MIT\u00a0OR Zlib", "MIT,Apache-2.0", "M\u0130T", "MIT\n", "MIT_2", "Apache-2.0;",
       "MIT\u3000", "MIT OR \uff2d\uff29\uff34", "MIT.1-a"]
KAR_R = SATIR("Ch", KAR)
NRM = ["  MIT   OR   Zlib  ", "(MIT)AND(Zlib)", "( ( MIT ) )", "((MIT OR Zlib))AND ISC",
       "GPL-2.0-only   WITH   Classpath-exception-2.0", "mit OR ZLIB", "(MIT)OR(Zlib)AND(ISC)",
       "MIT AND(Apache-2.0 OR Zlib )"]
NRM_R = SATIR("N", NRM)
DIGER = [[" ", "MIT", ""], ["\t", "MIT", ""], ["x  y", "Zlib", " "], [" ", "MIT", ""]]
ADLAR = [["MIT", "Zlib", "B1"], ["Zlib", "MIT", "B2"]]

VEKTORLER = [
    # girdi sınıfları
    {"id": "single-ids", "case": "typical", "covers": ["single-ids"], "oracle": "single-ids",
     "input": S(TEK_R, normal="normal"),
     "expected": SON(BIDN, EK(TEK_R, [I, I, Z, I, Z, Z, I],
                              ["MIT", "Apache-2.0", "Zlib", "GPL-2.0-only", "GPL-3.0-only", "Foo-1", "BSD-3-Clause"]))},
    {"id": "and-or-expressions", "case": "typical", "covers": ["and-or-expressions"], "oracle": "and-or-expressions",
     "input": S(VEOR_R), "expected": SON(BID, EK(VEOR_R, [I, Z, I, Z, I, Z, I, I]))},
    {"id": "with-exceptions", "case": "typical", "covers": ["with-exceptions"], "oracle": "with-exceptions",
     "input": S(WITH_R, normal="normal"), "expected": SON(BIDN, EK(WITH_R, [I, Z, Z, I, I, I], WITH))},
    {"id": "license-refs", "case": "typical", "covers": ["license-refs"], "oracle": "license-refs",
     "input": S(REF_R, lisans=REF_L, normal="normal", sutunlar=PI),
     "expected": SON(PIDN, EK(REF_R, [I, Z, I, Z, Z, I, I, I], REF))},
    # sınırlar
    {"id": "plus-suffix", "case": "boundary", "covers": ["plus-suffix"], "oracle": "plus-suffix",
     "input": S(ARTI_R, lisans=ARTI_L, normal="normal", sutunlar=PI),
     "expected": SON(PIDN, EK(ARTI_R, [I, Z, Z, I, I, G, G, G, G, G, G, G],
                              ARTI[:5] + [""] * 7))},
    {"id": "nesting-depth", "case": "boundary", "covers": ["nesting-depth"], "oracle": "nesting-depth",
     "input": S(DERIN_R, normal="normal"),
     "expected": SON(BIDN, EK(DERIN_R, [I, G, Z, Z, G], [D64, "", D64Z, D64B, ""]))},
    {"id": "allowed-list-forms", "case": "boundary", "covers": ["allowed-list-items", "duplicate-list-items"],
     "oracle": "allowed-list-items", "input": S(LIST_R, lisans=LIST_L, istisna=YOK),
     "expected": SON(BID, EK(LIST_R, [I, I, I, I, Z, I]))},
    {"id": "exception-list-forms", "case": "boundary", "covers": ["duplicate-list-items", "exception-list-items"],
     "oracle": "exception-list-items",
     "input": S(IST_R, lisans=["MIT", "GPL-2.0-only"], istisna=["LLVM-exception", "Classpath-exception-2.0", "MIT"]),
     "expected": SON(BID, EK(IST_R, [I, I, I, Z]))},
    {"id": "empty-allowed-list", "case": "boundary", "covers": ["empty-allowed-list"], "oracle": "empty-allowed-list",
     "input": S(BOS_R, lisans=[], istisna=[], normal="normal"),
     "expected": SON(BIDN, EK(BOS_R, [Z, Z, G, Z], ["MIT", "LicenseRef-a OR MIT", "", BOS[3]]))},
    {"id": "optional-fields", "case": "boundary", "covers": ["optional-fields"], "oracle": "optional-fields",
     "input": S(OPS_R, lisans=["GPL-2.0-only", "MIT"], istisna=YOK),
     "expected": SON(BID, EK(OPS_R, [Z, I, I]))},
    {"id": "labels-verbatim", "case": "boundary", "covers": ["labels"], "oracle": "labels",
     "input": S(SATIR("E", ["MIT", "Zlib", "MIT AND"]), etiket={"allowed": " evet ", "denied": "Hayir", "invalid": "?"}),
     "expected": SON(BID, EK(SATIR("E", ["MIT", "Zlib", "MIT AND"]), [" evet ", "Hayir", "?"]))},
    {"id": "no-rows", "case": "boundary", "covers": ["no-rows"], "oracle": "no-rows",
     "input": S([], normal="normal"), "expected": SON(BIDN, [])},
    {"id": "new-columns-case", "case": "boundary", "covers": ["column-name-exact", "new-columns"],
     "oracle": "new-columns", "input": S([["B1", "mit"]], cikis="Ifade", normal="IFADE"),
     "expected": SON(BI + ["Ifade", "IFADE"], [["B1", "mit", I, "mit"]])},
    {"id": "list-item-spaced", "case": "invalid", "covers": ["allowed-list-items"], "oracle": "sozlesme",
     "input": S([["B1", "MIT"]], lisans=[" MIT"])},
    {"id": "list-item-compound", "case": "invalid", "covers": ["allowed-list-items"], "oracle": "sozlesme",
     "input": S([["B1", "MIT"]], lisans=["MIT", "Apache-2.0 AND MIT"])},
    {"id": "list-item-plus-ref", "case": "invalid", "covers": ["allowed-list-items", "no-rows"], "oracle": "sozlesme",
     "input": S([], lisans=["MIT", "LicenseRef-ic+"])},
    {"id": "exception-item-plus", "case": "invalid", "covers": ["exception-list-items"], "oracle": "sozlesme",
     "input": S([["B1", "MIT"]], istisna=["LLVM-exception+"])},
    {"id": "duplicate-licenses", "case": "invalid", "covers": ["duplicate-list-items"], "oracle": "sozlesme",
     "input": S([["B1", "MIT"]], lisans=["Apache-2.0", "MIT", "APACHE-2.0"])},
    {"id": "duplicate-exceptions", "case": "invalid", "covers": ["duplicate-list-items", "no-rows"],
     "oracle": "sozlesme", "input": S([], istisna=["llvm-exception", "LLVM-Exception"])},
    {"id": "labels-equal", "case": "invalid", "covers": ["labels", "no-rows"], "oracle": "sozlesme",
     "input": S([], etiket={"allowed": "tamam", "denied": "red", "invalid": "tamam"})},
    {"id": "labels-blank", "case": "invalid", "covers": ["labels"], "oracle": "sozlesme",
     "input": S([["B1", "MIT"]], etiket={"allowed": "izinli", "denied": "   ", "invalid": "gecersiz"})},
    {"id": "output-equals-normalized", "case": "invalid", "covers": ["new-columns"], "oracle": "sozlesme",
     "input": S([["B1", "MIT"]], normal="durum")},
    {"id": "output-exists", "case": "invalid", "covers": ["new-columns"], "oracle": "sozlesme",
     "input": S([["B1", "MIT"]], cikis="bilesen")},
    {"id": "normalized-exists", "case": "invalid", "covers": ["new-columns"], "oracle": "sozlesme",
     "input": S([["B1", "MIT"]], normal="ifade")},
    {"id": "output-whitespace", "case": "invalid", "covers": ["new-columns"], "oracle": "sozlesme",
     "input": S([["B1", "MIT"]], cikis="  ")},
    # uçlar
    {"id": "case-insensitive-match", "case": "edge", "covers": ["case-insensitive-match"],
     "oracle": "case-insensitive-match", "input": S(HARF_R, normal="normal"),
     "expected": SON(BIDN, EK(HARF_R, [I, I, I, I, I, Z], HARF))},
    {"id": "prefix-case", "case": "edge", "covers": ["prefix-case"], "oracle": "prefix-case",
     "input": S(ONEK_R, lisans=["LicenseRef-ic-1", "DocumentRef-tedarik:LicenseRef-ozel", "MIT"], normal="normal"),
     "expected": SON(BIDN, EK(ONEK_R, [I, G, I, G, G, G, G, G, G, Z],
                              [ONEK[0], "", ONEK[2], "", "", "", "", "", "", "LicenseRef"]))},
    {"id": "lowercase-operators", "case": "edge", "covers": ["lowercase-operators"], "oracle": "lowercase-operators",
     "input": S(KUCUK_R, normal="normal"),
     "expected": SON(BIDN, EK(KUCUK_R, [G, G, G, Z, Z, I], ["", "", "", "and", "With", "MIT AND Apache-2.0"]))},
    {"id": "operator-precedence", "case": "edge", "covers": ["operator-precedence"], "oracle": "operator-precedence",
     "input": S(ONC_R), "expected": SON(BID, EK(ONC_R, [I, I, Z, Z, I, I, Z, I]))},
    {"id": "syntax-errors", "case": "edge", "covers": ["syntax-errors"], "oracle": "syntax-errors",
     "input": S(SOZ_R, normal="normal"),
     "expected": SON(BIDN, EK(SOZ_R, [I] + [G] * 13, ["MIT OR Apache-2.0"] + [""] * 13))},
    {"id": "with-errors", "case": "edge", "covers": ["syntax-errors"], "oracle": "syntax-errors",
     "input": S(WHATA_R, normal="normal"),
     "expected": SON(BIDN, EK(WHATA_R, [I] + [G] * 7, [WHATA[0]] + [""] * 7))},
    {"id": "with-on-group", "case": "edge", "covers": ["with-on-group"], "oracle": "with-on-group",
     "input": S(GRUP_R, normal="normal"),
     "expected": SON(BIDN, EK(GRUP_R, [G, I, G, I, I], ["", GRUP[1], "", GRUP[3], GRUP[4]]))},
    {"id": "character-set", "case": "edge", "covers": ["character-set"], "oracle": "character-set",
     "input": S(KAR_R, normal="normal"),
     "expected": SON(BIDN, EK(KAR_R, [G] * 9 + [Z], [""] * 9 + ["MIT.1-a"]))},
    {"id": "normalization", "case": "edge", "covers": ["normalization"], "oracle": "normalization",
     "input": S(NRM_R, normal="normal"),
     "expected": SON(BIDN, EK(NRM_R, [I, Z, I, Z, I, I, I, I],
                              ["MIT OR Zlib", "(MIT) AND (Zlib)", "((MIT))", "((MIT OR Zlib)) AND ISC",
                               "GPL-2.0-only WITH Classpath-exception-2.0", "mit OR ZLIB",
                               "(MIT) OR (Zlib) AND (ISC)", "MIT AND (Apache-2.0 OR Zlib)"]))},
    {"id": "other-columns", "case": "edge", "covers": ["other-columns"], "oracle": "other-columns",
     "input": S(DIGER, sutunlar=["not", "ifade", "bos"]),
     "expected": SON(["not", "ifade", "bos", "durum"], EK(DIGER, [I, I, Z, I]))},
    {"id": "column-name-exact", "case": "edge", "covers": ["column-name-exact"], "oracle": "column-name-exact",
     "input": S(ADLAR, cikis=" durum", normal="normal ", sutunlar=["Ifade", "ifade", "bilesen"]),
     "expected": SON(["Ifade", "ifade", "bilesen", " durum", "normal "],
                     [["MIT", "Zlib", "B1", Z, "Zlib"], ["Zlib", "MIT", "B2", I, "MIT"]])},
    # şema ve önkoşullar
    {"id": "expression-column-case", "case": "invalid", "covers": ["column-name-exact"], "oracle": "sozlesme",
     "input": S([["B1", "MIT"]], ifade="IFADE")},
    {"id": "missing-labels", "case": "invalid", "oracle": "sozlesme",
     "input": {k: v for k, v in S([["B1", "MIT"]]).items() if k != "labels"}},
    {"id": "extra-field", "case": "invalid", "oracle": "sozlesme",
     "input": {**S([["B1", "MIT"]]), "strict": True}},
    {"id": "row-width", "case": "invalid", "oracle": "sozlesme",
     "input": S([["B1", "MIT"], ["B2"]])},
]
