from yaz import *

GIRDI_ODT = '{"girdi.odt": base64.b64decode(girdi["odt_base64"])}'
G, C = 'str(dizin / "girdi.odt")', '"-o", str(dizin / "cikti.odt")'
METIN = {"type": "string", "minLength": 1}
SIRA = {"type": "integer", "minimum": 1}
YER = {"type": "string", "enum": ["start", "end"]}


def sec(alan, bayrak):
    """Alan girdide varsa betiğin ilgili seçeneği olarak geçirilir."""
    return f'(["{bayrak}", str(girdi["{alan}"])] if "{alan}" in girdi else [])'


def belge(*paragraflar):
    """Testlerdeki `_make_odt`: başlığı "T" olan, verilen paragraflardan oluşan belge."""
    return belge_spec({"title": "T", "blocks": [{"type": "paragraph", "text": p} for p in paragraflar]})


def sema(gerekli, **alanlar):
    return {"type": "object", "additionalProperties": False, "required": ["odt_base64"] + gerekli,
            "properties": {"odt_base64": ODT, **alanlar}}


def ornek(kimlik, kapsar, girdi, tur="typical"):
    return {"id": kimlik, "case": tur, "covers": [kapsar], "input": girdi}


# Testlerdeki `_doc_with_headings` belgesi.
BASLIKLI = belge_spec({"title": "T", "blocks": [
    {"type": "heading", "level": 1, "text": "Intro"}, {"type": "paragraph", "text": "First chapter."},
    {"type": "heading", "level": 2, "text": "Background"}, {"type": "paragraph", "text": "More."},
    {"type": "heading", "level": 1, "text": "Methods"}, {"type": "paragraph", "text": "Description."}]})
BASLIKSIZ = belge_spec({"blocks": [{"type": "paragraph", "text": "Just prose, no headings."}]})
CR, IX, MA = "tests/test_cross_refs.py", "tests/test_indexes.py", "tests/test_math.py"
URETIM = "girdi belgeleri testteki tariften, saat çıkarılmış create_minimal_odt ile üretildi"

# ---- add_bookmark
ilk_dup = zincir("add_bookmark", belge("First", "Second"), ["{dizin}/girdi.odt", "--name", "DupBM", "--anchor", "First", "-o", "{dizin}/cikti.odt"])
YER_IMI = {"ad": "opendocument-add-bookmark", "betik": "add_bookmark", "tur": "odt",
  "aciklama": "Open Document Skills add_bookmark betiğiyle bir ODT belgesine adlı bir yer imi (bir metnin ardına nokta ya da iki metin arasına aralık) ekler ve yeni belgeyi verir. Var olan bir ODT belgesinde çapraz başvuru hedefi olacak bir yer imi gerektiğinde seçilir.",
  "gorev": "Bir ODT belgesine Open Document Skills'in `add_bookmark.py` betiğiyle adlı bir yer imi eklenir.",
  "kaynak_aciklama": "Insert a text:bookmark (point or range) into an ODT paragraph.",
  "islev": "`odt_base64` belgenin Base64 metni, `name` yer iminin adıdır. Yer ya `anchor` (bu metnin ilk geçtiği yerin ardına nokta yer imi) ya da `start_anchor` ile `end_anchor` (bu iki metni saran aralık yer imi) ile verilir; ikisi birlikte ya da hiçbiri verilmezse betik reddeder. Sonuç yer imi eklenmiş belgedir (`odt_base64`).",
  "cagri": "girdi.odt --name <name> [--anchor <anchor>] [--start-anchor <start_anchor> --end-anchor <end_anchor>] -o cikti.odt",
  "dosyalar": GIRDI_ODT,
  "argumanlar": f'[{G}, "--name", girdi["name"]] + {sec("anchor", "--anchor")} + {sec("start_anchor", "--start-anchor")} + {sec("end_anchor", "--end-anchor")} + [{C}]',
  "girdi": sema(["name"], name=METIN, anchor=METIN, start_anchor=METIN, end_anchor=METIN),
  "bolumler": ["nokta-yer-imi", "paragraf-ici-aralik", "paragraflar-arasi-aralik"], "uclar": ["ayni-adla-ikinci-yer-imi"],
  "kapsam": {"nokta-yer-imi": "`anchor` metninin ardına tek `text:bookmark` eklenir.",
             "paragraf-ici-aralik": "Başlangıç ve bitiş metni aynı paragraftadır; `text:bookmark-start` ve `text:bookmark-end` çifti eklenir.",
             "paragraflar-arasi-aralik": "Başlangıç ve bitiş metni ayrı paragraflardadır; çift paragraflar arasına yayılır.",
             "ayni-adla-ikinci-yer-imi": "Belgede aynı adla bir yer imi zaten vardır; betik ikinciyi de ekler (kaynağın yinelenen ad testi)."},
  "ornekler": [
    ornek("nokta-k1", "nokta-yer-imi", {"odt_base64": belge("Hello world"), "name": "K1", "anchor": "Hello"}),
    ornek("aralik-paragraf-ici", "paragraf-ici-aralik", {"odt_base64": belge("before START middle END after"), "name": "RangeB", "start_anchor": "START", "end_anchor": "END"}),
    ornek("nokta-c1", "nokta-yer-imi", {"odt_base64": belge("Chapter target", "see chapter"), "name": "C1", "anchor": "Chapter target"}),
    ornek("nokta-k", "nokta-yer-imi", {"odt_base64": belge("Hello world", "see Hello"), "name": "K", "anchor": "Hello"}),
    ornek("aralik-paragraflar-arasi", "paragraflar-arasi-aralik", {"odt_base64": belge("first START here", "middle paragraph", "third END text"), "name": "CrossRange", "start_anchor": "START", "end_anchor": "END"}),
    ornek("nokta-dupbm-ilk", "nokta-yer-imi", {"odt_base64": belge("First", "Second"), "name": "DupBM", "anchor": "First"}),
    ornek("nokta-dupbm-ikinci", "ayni-adla-ikinci-yer-imi", {"odt_base64": ilk_dup, "name": "DupBM", "anchor": "Second"}, "edge")],
  "testler": [CR],
  "ornek_yeri": "`test_add_point_bookmark_with_anchor`, `test_add_range_bookmark_intra_paragraph`, `test_add_bookmark_ref_with_chapter_display`, `test_list_refs_json_output`, `test_add_bookmark_cross_paragraph_range`, `test_validate_refs_detects_duplicate_bookmark_names` içindeki add_bookmark çağrıları; " + URETIM,
  "sinirlar": "- Betiğin `--paragraph` ve `--position` seçenekleri alınmadı (kaynağın testlerinde örneği yok).\n",
  "ogreti": "Sonuç, kaynak betiğin aynı belgeye aynı ad ve yer metniyle eklediği yer imini taşıyan belgedir."}

# ---- add_reference (yalnız --ref-to)
c1 = zincir("add_bookmark", belge("Chapter target", "see chapter"), ["{dizin}/girdi.odt", "--name", "C1", "--anchor", "Chapter target", "-o", "{dizin}/cikti.odt"])
k = zincir("add_bookmark", belge("Hello world", "see Hello"), ["{dizin}/girdi.odt", "--name", "K", "--anchor", "Hello", "-o", "{dizin}/cikti.odt"])
BASVURU = {"ad": "opendocument-add-reference", "betik": "add_reference", "tur": "odt",
  "aciklama": "Open Document Skills add_reference betiğiyle bir ODT belgesinde verilen metnin ardına adlı bir yer imine ya da başvuru işaretine giden çapraz başvuru alanı ekler ve yeni belgeyi verir. Var olan bir ODT belgesinde bir hedefe çapraz başvuru yapılması gerektiğinde seçilir.",
  "gorev": "Bir ODT belgesine Open Document Skills'in `add_reference.py` betiğiyle bir hedefe giden çapraz başvuru alanı eklenir.",
  "kaynak_aciklama": "Insert reference marks or references-TO into an ODT.",
  "islev": "`odt_base64` belgenin Base64 metni, `ref_to` hedefin adı, `kind` hedefin türü (`bookmark` ya da `reference`), `anchor` başvurunun ardına ekleneceği metindir; `display` verilirse başvurunun gösterim biçimidir (verilmezse betiğin varsayılanı `text`). Sonuç başvuru eklenmiş belgedir (`odt_base64`).",
  "cagri": "girdi.odt --ref-to <ref_to> --kind <kind> --anchor <anchor> [--display <display>] -o cikti.odt",
  "dosyalar": GIRDI_ODT,
  "argumanlar": f'[{G}, "--ref-to", girdi["ref_to"], "--kind", girdi["kind"], "--anchor", girdi["anchor"]] + {sec("display", "--display")} + [{C}]',
  "girdi": sema(["ref_to", "kind", "anchor"], ref_to=METIN, kind={"type": "string", "enum": ["bookmark", "reference"]}, anchor=METIN,
                display={"type": "string", "enum": ["page", "chapter", "direction", "number", "text"]}),
  "bolumler": ["yer-imine-basvuru", "gosterim-bicimi-verilir"], "uclar": ["hedef-belgede-yok"],
  "kapsam": {"yer-imine-basvuru": "Belgedeki bir yer imine `text:bookmark-ref` eklenir; gösterim biçimi verilmez.",
             "gosterim-bicimi-verilir": "`display` verilir (`chapter`) ve başvurunun `text:reference-format` değeri olur.",
             "hedef-belgede-yok": "Hedef adıyla bir yer imi belgede yoktur; betik başvuruyu yine ekler (kaynağın sarkan başvuru testi)."},
  "ornekler": [
    ornek("yer-imi-k", "yer-imine-basvuru", {"odt_base64": k, "ref_to": "K", "kind": "bookmark", "anchor": "see Hello"}),
    ornek("yer-imi-c1-chapter", "gosterim-bicimi-verilir", {"odt_base64": c1, "ref_to": "C1", "kind": "bookmark", "anchor": "see chapter", "display": "chapter"}),
    ornek("hedef-yok", "hedef-belgede-yok", {"odt_base64": belge("see X"), "ref_to": "DoesNotExist", "kind": "bookmark", "anchor": "see X"}, "edge")],
  "testler": [CR],
  "ornek_yeri": "`test_list_refs_json_output`, `test_add_bookmark_ref_with_chapter_display`, `test_validate_refs_detects_dangling_bookmark_ref` içindeki add_reference çağrıları; " + URETIM + ", yer imi testteki add_bookmark adımıyla eklendi",
  "sinirlar": "- Yalnız başvuru ekleme (`--ref-to`) vardır; betiğin başvuru işareti koyan `--mark` ve `--mark-range` kipleri ayrı iştir, alınmadı.\n- `kind` için kaynağın testlerinde yalnız `bookmark`, `display` için yalnız `chapter` örneği vardır.\n",
  "ogreti": "Sonuç, kaynak betiğin aynı belgeye aynı hedef, tür ve yer metniyle eklediği başvuruyu taşıyan belgedir."}

# ---- add_sequence (yalnız --sequence + --name)
SARGS = lambda ad, yer: ["{dizin}/girdi.odt", "--sequence", "Figure", "--name", ad, "--anchor", yer, "-o", "{dizin}/cikti.odt"]
f1 = zincir("add_sequence", belge("Figure one", "Figure two"), SARGS("f1", "Figure one"))
DIZI = {"ad": "opendocument-add-sequence", "betik": "add_sequence", "tur": "odt",
  "aciklama": "Open Document Skills add_sequence betiğiyle bir ODT belgesinde verilen metnin ardına otomatik numaralı dizi alanı (Figure, Table gibi başlık numarası) ekler ve yeni belgeyi verir. Var olan bir ODT belgesinde şekil ya da tablo başlığına numara alanı gerektiğinde seçilir.",
  "gorev": "Bir ODT belgesine Open Document Skills'in `add_sequence.py` betiğiyle otomatik numaralı bir dizi alanı eklenir.",
  "kaynak_aciklama": "Insert auto-numbered sequence captions (Figure, Table, Equation, ...) or refs.",
  "islev": "`odt_base64` belgenin Base64 metni, `sequence` dizinin türü (ör. `Figure`), `name` bu dizi değerinin başvuru adı, `anchor` alanın ardına ekleneceği metindir. Belgede dizi bildirimi yoksa betik ekler. Sonuç dizi alanı eklenmiş belgedir (`odt_base64`).",
  "cagri": "girdi.odt --sequence <sequence> --name <name> --anchor <anchor> -o cikti.odt",
  "dosyalar": GIRDI_ODT,
  "argumanlar": f'[{G}, "--sequence", girdi["sequence"], "--name", girdi["name"], "--anchor", girdi["anchor"], {C}]',
  "girdi": sema(["sequence", "name", "anchor"], sequence=METIN, name=METIN, anchor=METIN),
  "bolumler": ["bildirim-yok", "bildirim-var"],
  "kapsam": {"bildirim-yok": "Belgede bu dizi türünün bildirimi yoktur; betik `text:sequence-decls` içine ekler ve alanı koyar.",
             "bildirim-var": "Belgede aynı türün bildirimi ve bir dizi alanı zaten vardır; bildirim yinelenmez, ikinci alan eklenir."},
  "ornekler": [
    ornek("figure-karte", "bildirim-yok", {"odt_base64": belge("Figure label"), "sequence": "Figure", "name": "fig:karte", "anchor": "Figure label"}),
    ornek("figure-f1", "bildirim-yok", {"odt_base64": belge("Figure one", "Figure two"), "sequence": "Figure", "name": "f1", "anchor": "Figure one"}),
    ornek("figure-f2", "bildirim-var", {"odt_base64": f1, "sequence": "Figure", "name": "f2", "anchor": "Figure two"}),
    ornek("figure-f1-ornek", "bildirim-yok", {"odt_base64": belge("Figure 1: example", "see figure"), "sequence": "Figure", "name": "f1", "anchor": "Figure 1:"})],
  "testler": [CR],
  "ornek_yeri": "`test_add_sequence_creates_decls_if_missing`, `test_add_sequence_reuses_existing_decls` (iki adım), `test_add_sequence_ref` (ilk adım) içindeki `--sequence` çağrıları; " + URETIM,
  "sinirlar": "- Yalnız dizi alanı ekleme vardır; betiğin dizi alanına başvuru ekleyen `--ref-to` (ve `--display`) kipi ayrı iştir, alınmadı.\n- Kaynağın testlerinde yalnız `Figure` türü örneği vardır.\n",
  "ogreti": "Sonuç, kaynak betiğin aynı belgeye aynı tür, ad ve yer metniyle eklediği dizi alanını taşıyan belgedir."}

# ---- list_refs
k_ref = zincir("add_reference", k, ["{dizin}/girdi.odt", "--ref-to", "K", "--kind", "bookmark", "--anchor", "see Hello", "-o", "{dizin}/cikti.odt"])
NESNELER = {"type": "array", "items": {"type": "object"}}
LISTE = {"ad": "opendocument-list-refs", "betik": "list_refs", "tur": "json",
  "aciklama": "Open Document Skills list_refs betiğiyle bir ODT belgesindeki yer imlerini, başvuru işaretlerini, dizi alanlarını ve çapraz başvuruları listeler. Bir ODT belgesinde hangi başvuru hedeflerinin ve başvuruların bulunduğunun öğrenilmesi gerektiğinde seçilir.",
  "gorev": "Bir ODT belgesindeki yer imleri, başvuru işaretleri, dizi alanları ve başvurular Open Document Skills'in `list_refs.py` betiğiyle listelenir.",
  "kaynak_aciklama": "List all bookmarks, reference-marks, sequences, and references in an ODT.",
  "islev": "`odt_base64` belgenin Base64 metnidir. Sonuç, betiğin `--json` çıktısıdır: `bookmarks`, `reference_marks`, `sequences` ve `references` dizileri.",
  "cagri": "girdi.odt --json", "dosyalar": GIRDI_ODT, "argumanlar": f'[{G}, "--json"]',
  "girdi": sema([]),
  "sonuc": {"type": "object", "additionalProperties": False, "required": ["bookmarks", "reference_marks", "sequences", "references"],
            "properties": {"bookmarks": NESNELER, "reference_marks": NESNELER, "sequences": NESNELER, "references": NESNELER}},
  "bolumler": ["yer-imi-ve-basvuru"],
  "kapsam": {"yer-imi-ve-basvuru": "Belgede bir yer imi ve ona giden bir başvuru vardır; başvuru işareti ve dizi alanı yoktur."},
  "ornekler": [ornek("yer-imi-k-ve-basvuru", "yer-imi-ve-basvuru", {"odt_base64": k_ref})],
  "testler": [CR],
  "ornek_yeri": "`test_list_refs_json_output`; " + URETIM + ", yer imi ve başvuru testteki add_bookmark ve add_reference adımlarıyla eklendi",
  "sinirlar": "- Betiğin `--json` vermeden yazdığı düz metin özeti alınmadı (kaynağın testlerinde örneği yok).\n",
  "ogreti": "Sonuç, kaynak betiğin aynı belge için `--json` ile yazdığı listedir."}

# ---- add_toc
ICINDEKILER = {"ad": "opendocument-add-toc", "betik": "add_toc", "tur": "odt",
  "aciklama": "Open Document Skills add_toc betiğiyle bir ODT belgesine içindekiler tablosu yer tutucusu (text:table-of-content) ekler ve yeni belgeyi verir. Var olan bir ODT belgesine başlıklardan üretilecek içindekiler bölümü gerektiğinde seçilir.",
  "gorev": "Bir ODT belgesine Open Document Skills'in `add_toc.py` betiğiyle içindekiler tablosu yer tutucusu eklenir.",
  "kaynak_aciklama": "Insert a ``text:table-of-content`` placeholder into an existing ODT.",
  "islev": "`odt_base64` belgenin Base64 metnidir. Yer şu üçünden tam biriyle verilir: `at` (`start` ya da `end`), `paragraph` (bu sıradaki üst düzey bloktan sonra, 1'den başlar) ya da `anchor` (bu metni içeren bloktan sonra); başka durumda betik reddeder. `levels` verilirse tabloya girecek en derin başlık düzeyidir (1-10; verilmezse 3). Tablonun gövdesi yer tutucudur; girdileri LibreOffice belgeyi yenilerken doldurur. Sonuç tablo eklenmiş belgedir (`odt_base64`).",
  "cagri": "girdi.odt [--at <at>] [--paragraph <paragraph>] [--anchor <anchor>] [--levels <levels>] -o cikti.odt",
  "dosyalar": GIRDI_ODT,
  "argumanlar": f'[{G}] + {sec("at", "--at")} + {sec("paragraph", "--paragraph")} + {sec("anchor", "--anchor")} + {sec("levels", "--levels")} + [{C}]',
  "girdi": sema([], at=YER, paragraph=SIRA, anchor=METIN, levels={"type": "integer", "minimum": 1, "maximum": 10}),
  "bolumler": ["belge-basina", "bloktan-sonra", "metinden-sonra", "duzey-verilir"], "uclar": ["basliksiz-belge"],
  "kapsam": {"belge-basina": "`at` = `start`: tablo gövdenin başına eklenir.",
             "bloktan-sonra": "`paragraph` verilir: tablo o sıradaki üst düzey bloktan sonra eklenir.",
             "metinden-sonra": "`anchor` verilir: tablo o metni içeren bloktan sonra eklenir.",
             "duzey-verilir": "`levels` verilir (5): kaynak tanımında o kadar düzey şablonu oluşur.",
             "basliksiz-belge": "Belgede hiç başlık yoktur; yer tutucu yine eklenir (kaynağın boş içindekiler uyarısı testi)."},
  "ornekler": [
    ornek("basa", "belge-basina", {"odt_base64": BASLIKLI, "at": "start"}),
    ornek("ilk-bloktan-sonra", "bloktan-sonra", {"odt_base64": BASLIKLI, "paragraph": 1}),
    ornek("background-ardina", "metinden-sonra", {"odt_base64": BASLIKLI, "anchor": "Background"}),
    ornek("basa-bes-duzey", "duzey-verilir", {"odt_base64": BASLIKLI, "at": "start", "levels": 5}),
    ornek("basliksiz-basa", "basliksiz-belge", {"odt_base64": BASLIKSIZ, "at": "start"}, "edge")],
  "testler": [IX],
  "ornek_yeri": "`test_add_toc_at_start` (ve `test_validate_no_warning_for_toc_with_headings`), `test_add_toc_after_paragraph`, `test_add_toc_with_anchor`, `test_add_toc_levels_clamp`, `test_validate_warns_on_empty_toc`; " + URETIM,
  "sinirlar": "- Betiğin `--title` ve `--name` seçenekleri alınmadı (kaynağın testlerinde örneği yok); başlık \"Table of Contents\", ad \"Table of Contents1\" olur.\n- Tablonun girdileri üretilmez; onları LibreOffice doldurur (bu paket LibreOffice çalıştırmaz).\n",
  "ogreti": "Sonuç, kaynak betiğin aynı belgeye aynı yere eklediği içindekiler yer tutucusunu taşıyan belgedir."}

# ---- add_alphabetical_index
ALFABETIK = {"ad": "opendocument-add-alphabetical-index", "betik": "add_alphabetical_index", "tur": "odt",
  "aciklama": "Open Document Skills add_alphabetical_index betiğiyle bir ODT belgesine alfabetik dizin yer tutucusu (text:alphabetical-index) ekler ve yeni belgeyi verir. Var olan bir ODT belgesine dizin işaretlerinden üretilecek alfabetik dizin bölümü gerektiğinde seçilir.",
  "gorev": "Bir ODT belgesine Open Document Skills'in `add_alphabetical_index.py` betiğiyle alfabetik dizin yer tutucusu eklenir.",
  "kaynak_aciklama": "Insert a ``text:alphabetical-index`` placeholder into an existing ODT.",
  "islev": "`odt_base64` belgenin Base64 metni, `at` dizinin ekleneceği yerdir (`start` ya da `end`). Dizinin gövdesi boştur; girdileri LibreOffice belgedeki dizin işaretlerinden doldurur. Sonuç dizin eklenmiş belgedir (`odt_base64`).",
  "cagri": "girdi.odt --at <at> -o cikti.odt", "dosyalar": GIRDI_ODT, "argumanlar": f'[{G}, "--at", girdi["at"], {C}]',
  "girdi": sema(["at"], at=YER),
  "bolumler": ["belge-sonuna"], "kapsam": {"belge-sonuna": "`at` = `end`: dizin gövdenin sonuna eklenir."},
  "ornekler": [ornek("sona", "belge-sonuna", {"odt_base64": BASLIKLI, "at": "end"})],
  "testler": [IX],
  "ornek_yeri": "`test_add_alphabetical_index` (ve `test_validate_warns_on_alphabetical_index_without_marks`); " + URETIM,
  "sinirlar": "- Betiğin `--anchor`, `--paragraph`, `--title` ve `--name` seçenekleri alınmadı (kaynağın testlerinde örneği yok); `at` için yalnız `end` örneği vardır.\n- Dizinin girdileri üretilmez; onları LibreOffice doldurur (bu paket LibreOffice çalıştırmaz).\n",
  "ogreti": "Sonuç, kaynak betiğin aynı belgenin sonuna eklediği alfabetik dizin yer tutucusunu taşıyan belgedir."}

# ---- add_index_mark
ISARET = {"ad": "opendocument-add-index-mark", "betik": "add_index_mark", "tur": "odt",
  "aciklama": "Open Document Skills add_index_mark betiğiyle bir ODT belgesinde bir metnin ardına ya da bir paragrafa alfabetik dizin işareti (text:alphabetical-index-mark) ekler ve yeni belgeyi verir. Var olan bir ODT belgesinde bir yerin alfabetik dizine girdi olarak işaretlenmesi gerektiğinde seçilir.",
  "gorev": "Bir ODT belgesine Open Document Skills'in `add_index_mark.py` betiğiyle bir alfabetik dizin işareti eklenir.",
  "kaynak_aciklama": "Insert a ``text:alphabetical-index-mark`` point marker into an ODT.",
  "islev": "`odt_base64` belgenin Base64 metni, `key1` girdinin altında görüneceği ana başlıktır. Yer ya `anchor` (bu metnin ilk geçtiği yerin ardına) ya da `paragraph` (bu sıradaki paragrafın sonuna, 1'den başlar) ile verilir; ikisi birlikte ya da hiçbiri verilmezse betik reddeder. `key2` verilirse ikinci düzey başlık, `string_value` verilirse dizinde görünecek metindir (verilmezse `key1`). Sonuç işaret eklenmiş belgedir (`odt_base64`).",
  "cagri": "girdi.odt [--anchor <anchor>] [--paragraph <paragraph>] --key1 <key1> [--key2 <key2>] [--string-value <string_value>] -o cikti.odt",
  "dosyalar": GIRDI_ODT,
  "argumanlar": f'[{G}] + {sec("anchor", "--anchor")} + {sec("paragraph", "--paragraph")} + ["--key1", girdi["key1"]] + {sec("key2", "--key2")} + {sec("string_value", "--string-value")} + [{C}]',
  "girdi": sema(["key1"], key1=METIN, anchor=METIN, paragraph=SIRA, key2=METIN, string_value=METIN),
  "bolumler": ["metinden-sonra", "ikinci-baslik-ve-gorunen-metin", "paragraf-sirasiyla"],
  "kapsam": {"metinden-sonra": "`anchor` ve yalnız `key1` verilir; görünen metin `key1` olur.",
             "ikinci-baslik-ve-gorunen-metin": "`key2` ve `string_value` de verilir.",
             "paragraf-sirasiyla": "Yer `paragraph` ile verilir; işaret o paragrafın sonuna eklenir."},
  "ornekler": [
    ornek("first-chapter", "metinden-sonra", {"odt_base64": BASLIKLI, "anchor": "First chapter", "key1": "Chapters"}),
    ornek("background-key2", "ikinci-baslik-ve-gorunen-metin", {"odt_base64": BASLIKLI, "anchor": "Background", "key1": "Topics", "key2": "Background", "string_value": "Background research"}),
    ornek("ikinci-paragraf", "paragraf-sirasiyla", {"odt_base64": BASLIKLI, "paragraph": 2, "key1": "K"})],
  "testler": [IX],
  "ornek_yeri": "`test_add_index_mark_with_anchor`, `test_add_index_mark_with_key2_and_string_value`, `test_add_index_mark_by_paragraph`; " + URETIM,
  "sinirlar": "- Betiğin `--position` seçeneği alınmadı (kaynağın testlerinde örneği yok).\n",
  "ogreti": "Sonuç, kaynak betiğin aynı belgeye aynı yer ve başlıklarla eklediği dizin işaretini taşıyan belgedir."}

# ---- add_illustration_index
SEKIL = {"ad": "opendocument-add-illustration-index", "betik": "add_illustration_index", "tur": "odt",
  "aciklama": "Open Document Skills add_illustration_index betiğiyle bir ODT belgesine şekil dizini ya da tablo dizini yer tutucusu (text:illustration-index, text:table-index) ekler ve yeni belgeyi verir. Var olan bir ODT belgesine numaralı şekil ya da tablo başlıklarından üretilecek dizin bölümü gerektiğinde seçilir.",
  "gorev": "Bir ODT belgesine Open Document Skills'in `add_illustration_index.py` betiğiyle şekil ya da tablo dizini yer tutucusu eklenir.",
  "kaynak_aciklama": "Insert a ``text:illustration-index`` (or table-index) placeholder.",
  "islev": "`odt_base64` belgenin Base64 metni, `at` dizinin ekleneceği yer (`start` ya da `end`), `sequence` dizine girecek başlık dizisinin adıdır: `Figure` şekil dizini, `Table` tablo dizini üretir. Dizinin gövdesi boştur; girdileri LibreOffice doldurur. Sonuç dizin eklenmiş belgedir (`odt_base64`).",
  "cagri": "girdi.odt --at <at> --sequence <sequence> -o cikti.odt", "dosyalar": GIRDI_ODT,
  "argumanlar": f'[{G}, "--at", girdi["at"], "--sequence", girdi["sequence"], {C}]',
  "girdi": sema(["at", "sequence"], at=YER, sequence=METIN),
  "bolumler": ["sekil-dizini", "tablo-dizini"],
  "kapsam": {"sekil-dizini": "`sequence` = `Figure`: `text:illustration-index` eklenir.",
             "tablo-dizini": "`sequence` = `Table`: `text:table-index` eklenir."},
  "ornekler": [
    ornek("figure-sona", "sekil-dizini", {"odt_base64": BASLIKLI, "at": "end", "sequence": "Figure"}),
    ornek("table-sona", "tablo-dizini", {"odt_base64": BASLIKLI, "at": "end", "sequence": "Table"})],
  "testler": [IX],
  "ornek_yeri": "`test_add_illustration_index_figure` (ve `test_validate_warns_on_illustration_index_without_sequence`), `test_add_illustration_index_table`; " + URETIM,
  "sinirlar": "- Betiğin `--anchor`, `--paragraph`, `--title` ve `--name` seçenekleri alınmadı (kaynağın testlerinde örneği yok); `at` için yalnız `end`, `sequence` için yalnız `Figure` ve `Table` örneği vardır.\n- Dizinin girdileri üretilmez; onları LibreOffice doldurur (bu paket LibreOffice çalıştırmaz).\n",
  "ogreti": "Sonuç, kaynak betiğin aynı belgenin sonuna aynı dizi adıyla eklediği dizin yer tutucusunu taşıyan belgedir."}

# ---- add_bibliography
KAYNAKCA = {"ad": "opendocument-add-bibliography", "betik": "add_bibliography", "tur": "odt",
  "aciklama": "Open Document Skills add_bibliography betiğiyle bir ODT belgesine kaynakça yer tutucusu (text:bibliography) ekler ve yeni belgeyi verir. Var olan bir ODT belgesine atıf işaretlerinden üretilecek kaynakça bölümü gerektiğinde seçilir.",
  "gorev": "Bir ODT belgesine Open Document Skills'in `add_bibliography.py` betiğiyle kaynakça yer tutucusu eklenir.",
  "kaynak_aciklama": "Insert a ``text:bibliography`` placeholder into an existing ODT.",
  "islev": "`odt_base64` belgenin Base64 metni, `at` kaynakçanın ekleneceği yerdir (`start` ya da `end`). Kaynakçanın gövdesi boştur; girdileri LibreOffice belgedeki atıf işaretlerinden doldurur. Sonuç kaynakça eklenmiş belgedir (`odt_base64`).",
  "cagri": "girdi.odt --at <at> -o cikti.odt", "dosyalar": GIRDI_ODT, "argumanlar": f'[{G}, "--at", girdi["at"], {C}]',
  "girdi": sema(["at"], at=YER),
  "bolumler": ["belge-sonuna"], "kapsam": {"belge-sonuna": "`at` = `end`: kaynakça gövdenin sonuna eklenir."},
  "ornekler": [ornek("sona", "belge-sonuna", {"odt_base64": BASLIKLI, "at": "end"})],
  "testler": [IX],
  "ornek_yeri": "`test_add_bibliography_at_end` (ve `test_validate_warns_on_empty_bibliography`); " + URETIM,
  "sinirlar": "- Betiğin `--anchor`, `--paragraph`, `--title` ve `--name` seçenekleri alınmadı (kaynağın testlerinde örneği yok); `at` için yalnız `end` örneği vardır.\n- Kaynakçanın girdileri üretilmez; onları LibreOffice doldurur (bu paket LibreOffice çalıştırmaz).\n",
  "ogreti": "Sonuç, kaynak betiğin aynı belgenin sonuna eklediği kaynakça yer tutucusunu taşıyan belgedir."}

# ---- add_math (yalnız --mathml dosyası)
MML = (KAYNAK / "tests/fixtures/sample_formula.mml").read_bytes().decode("utf-8")
FORMUL = {"ad": "opendocument-add-math", "betik": "add_math", "tur": "odt",
  "aciklama": "Open Document Skills add_math betiğiyle MathML olarak verilen bir formülü bir ODT belgesine gömülü formül nesnesi olarak ekler ve yeni belgeyi verir. Var olan bir ODT belgesine MathML metni hazır olan bir formül eklenmesi gerektiğinde seçilir.",
  "gorev": "MathML olarak verilen bir formül Open Document Skills'in `add_math.py` betiğiyle bir ODT belgesine formül nesnesi olarak gömülür.",
  "kaynak_aciklama": "Embed a MathML formula into an ODT as an Object N/ sub-file.",
  "islev": "`odt_base64` belgenin Base64 metni, `mathml` formülün MathML XML metnidir (betiğe dosya olarak verilir). Yer ya `anchor` (bu metnin ilk geçtiği yerin ardına) ya da `paragraph` (bu sıradaki paragrafın sonuna, 1'den başlar) ile verilir; ikisi birlikte ya da hiçbiri verilmezse betik reddeder. Formül belgede `Object N/content.xml` olarak durur ve bildirim dosyasına iki kayıt eklenir. Sonuç formül eklenmiş belgedir (`odt_base64`).",
  "cagri": "girdi.odt --mathml formul.mml [--anchor <anchor>] [--paragraph <paragraph>] -o cikti.odt",
  "dosyalar": '{"girdi.odt": base64.b64decode(girdi["odt_base64"]), "formul.mml": girdi["mathml"].encode("utf-8")}',
  "argumanlar": f'[{G}, "--mathml", str(dizin / "formul.mml")] + {sec("anchor", "--anchor")} + {sec("paragraph", "--paragraph")} + [{C}]',
  "girdi": sema(["mathml"], mathml=METIN, anchor=METIN, paragraph=SIRA),
  "bolumler": ["metinden-sonra", "paragraf-sirasiyla"],
  "kapsam": {"metinden-sonra": "Yer `anchor` ile verilir; formül o metnin ardına gömülür.",
             "paragraf-sirasiyla": "Yer `paragraph` ile verilir; formül o paragrafın sonuna gömülür."},
  "ornekler": [
    ornek("pythagoras", "metinden-sonra", {"odt_base64": belge("Pythagoras"), "mathml": MML, "anchor": "Pythagoras"}),
    ornek("ilk-paragraf", "paragraf-sirasiyla", {"odt_base64": belge("P"), "mathml": MML, "paragraph": 1}),
    ornek("first", "metinden-sonra", {"odt_base64": belge("First", "Second"), "mathml": MML, "anchor": "First"}),
    ornek("eq", "metinden-sonra", {"odt_base64": belge("Eq"), "mathml": MML, "anchor": "Eq"})],
  "testler": [MA], "veriler": ["tests/fixtures/sample_formula.mml"],
  "ornek_yeri": "`test_add_math_mathml_file`, `test_add_math_creates_two_manifest_entries`, `test_add_math_two_consecutive_uses_object_1_and_object_2` (ilk adım), `test_validate_refs_passes_with_math`; formül `tests/fixtures/sample_formula.mml`; " + URETIM,
  "sinirlar": "- LaTeX girdisi (`--latex`) alınmadı: betik onu dış program pandoc ile çevirir. `--mathml-inline`, `--position`, `--width` ve `--height` seçenekleri de alınmadı; nesne 4cm x 1cm çerçeveyle eklenir.\n",
  "ogreti": "Sonuç, kaynak betiğin aynı belgeye aynı MathML dosyasıyla aynı yere gömdüğü formül nesnesini taşıyan belgedir."}

ISLER = [YER_IMI, BASVURU, DIZI, LISTE, ICINDEKILER, ALFABETIK, ISARET, SEKIL, KAYNAKCA, FORMUL]
if __name__ == "__main__":
    for i in ISLER:
        try:
            print(yaz(i))
        except Exception as hata:
            print("HATA", i["ad"], type(hata).__name__, str(hata)[-1500:])
