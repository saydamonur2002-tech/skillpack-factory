"""viki-duz tanımı. Beklenen sonuçlar kuraldan elle yazıldı (references/expected-results.md)."""

AD = "viki-duz"
SURUM = "0.1.0"
GOMULU = []
DOGRULUK = "sozlesme"
ACIKLAMA = ("Turn MediaWiki markup into plain text: drop comments, references, templates, tables, file and category "
            "links, headings and list markers, and keep the visible text of links. Use to read a raw Wikipedia or "
            "Wikisource page as text.")
GOVDE = (
    "Viki yazımını (MediaWiki) düz yazıya çevirir.\n\n"
    "Girdi: `viki` (metin, boş olabilir); zorunlu, başka alan yok.\n\n"
    "Kural, sırasıyla: (1) yorumlar `<!-- -->` atılır; (2) kaynak notları `<ref …/>` ve `<ref>…</ref>` atılır; "
    "(3) iç içe olabilen şablonlar `{{ }}` ve tablolar `{| |}` atılır; (4) `Dosya:`, `File:`, `Resim:`, `Image:`, "
    "`Kategori:`, `Category:` bağlantıları atılır; (5) iç bağlantıda görünen yazı kalır: `[[a|b]]` → `b`, `[[a]]` → `a`; "
    "(6) dış bağlantıda yazı kalır: `[http://x yazı]` → `yazı`, yazısız dış bağlantı atılır; (7) kalan HTML etiketleri "
    "atılır; (8) kalın ve italik imleri (`'''`, `''`) atılır, `&nbsp;` boşluk olur; (9) satır satır: boş satır, `=` ile "
    "başlayan (başlık), `|` ya da `!` ile başlayan (tablo artığı) satır atılır; baştaki liste ve girinti imleri "
    "(`*`, `#`, `:`, `;`, boşluk) atılır; ardışık boşluklar tek boşluk olur.\n\n"
    "Sonuç: `metin`; kalan satırlar satır sonu (LF) ile birleştirilir. Yazının kendisi değiştirilmez.")
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False, "required": ["viki"],
    "description": "Viki yazımıyla sayfa metni.",
    "properties": {"viki": {"type": "string"}},
}
SONUC_SEMASI = {
    "type": "object", "additionalProperties": False, "required": ["metin"],
    "properties": {"metin": {"type": "string"}},
}
BOLUMLER = ["duz-yazi", "baglantilar"]
SINIRLAR = ["bos-sayfa"]
UCLAR = ["ic-ice-sablon", "kaynak-notu", "liste-ve-baslik", "tablo"]
KAPSAM = {
    "duz-yazi": "İmsiz paragraf olduğu gibi kalır; kalın ve italik imleri atılır.",
    "baglantilar": "İç ve dış bağlantıda görünen yazı kalır; dosya ve kategori bağlantısı atılır.",
    "bos-sayfa": "Boş sayfa ya da yalnız şablon: boş metin.",
    "ic-ice-sablon": "İç içe şablon bütünüyle atılır.",
    "kaynak-notu": "`<ref>` notları ve yorumlar atılır.",
    "liste-ve-baslik": "Başlık satırı atılır; liste iminden sonraki yazı kalır.",
    "tablo": "`{| … |}` tablosu bütünüyle atılır.",
}
ORNEK_GECERLI = "ornek-kant"
ORNEK_GECERSIZ = "viki-sayi"
OGRETI = ("Viki sayfasında yazı ile biçim imleri iç içedir. Beceri yalnız imleri atar; yazıya dokunmaz, tümce "
          "eklemez. Bağlantının hedefi değil, okurun gördüğü yazı kalır.")
KAYNAK = ("Özgün kural (sözleşme). İm biçimleri MediaWiki yazımının herkese açık belgelemesindeki biçimlerdir; "
          "MediaWiki'den kod alınmadı. Beklenen sonuçlar kuraldan elle yazıldı.")
KAPSANMAYAN = ("Kapsanmayan: şablonların içeriğini açma, `<nowiki>`, matematik imleri, dipnot metnini koruma, "
               "yönlendirme sayfasını izleme (ağ gerektirir).")

BEKLENEN_MD = """# Önceden belirlenmiş beklenen sonuçlar

Kuraldan elle izlendi.

## duz-yazi
`'''Kant''' bir ''filozoftur''.` → imler atılır → `Kant bir filozoftur.`

## baglantilar
`[[Immanuel Kant|Kant]] [[filozof]]tur. [http://x.org kaynak] [http://y.org] [[Dosya:a.jpg|küçük|[[Kant]]]] [[Kategori:Filozoflar]]`
→ dosya ve kategori atılır; `[[a|b]]` → `b`; `[[filozof]]` → `filozof`; dış bağlantı yazısı kalır, yazısız olan atılır;
ardışık boşluklar tekleşir, baş ve son boşluk atılır → `Kant filozoftur. kaynak`

## bos-sayfa
`` → ``. `{{Bilgi kutusu|a=b}}` → şablon atılır → ``.

## ic-ice-sablon
`{{Kutu|a={{b|c}}}}Yazı.` → `Yazı.`

## kaynak-notu
`Kant öldü.<ref name="a">Kaynak</ref><ref name="b" /> <!-- not -->Sonra.` → `Kant öldü. Sonra.`

## liste-ve-baslik
`== Hayatı ==`, `* Doğdu.`, `# Öldü.`, `: Girinti.` → başlık atılır → üç satır: `Doğdu.`, `Öldü.`, `Girinti.`

## tablo
`Önce.`, `{| class="x"`, `! Başlık`, `| hücre`, `|}`, `Sonra.` → tablo atılır → `Önce.`, `Sonra.`
"""


def _v(kimlik, case, covers, viki, metin):
    return {"id": kimlik, "case": case, "covers": covers, "oracle": covers[0], "input": {"viki": viki},
            "expected": {"metin": metin}}


def _g(kimlik, girdi):
    return {"id": kimlik, "case": "invalid", "covers": [], "oracle": "sozlesme", "input": girdi}


VEKTORLER = [
    _v("ornek-kant", "typical", ["duz-yazi"], "'''Kant''' bir ''filozoftur''.", "Kant bir filozoftur."),
    _v("baglantilar", "typical", ["baglantilar"],
       "[[Immanuel Kant|Kant]] [[filozof]]tur. [http://x.org kaynak] [http://y.org] [[Dosya:a.jpg|küçük|[[Kant]]]] "
       "[[Kategori:Filozoflar]]", "Kant filozoftur. kaynak"),
    _v("bos", "boundary", ["bos-sayfa"], "", ""),
    _v("yalniz-sablon", "boundary", ["bos-sayfa"], "{{Bilgi kutusu|a=b}}", ""),
    _v("ic-ice", "edge", ["ic-ice-sablon"], "{{Kutu|a={{b|c}}}}Yazı.", "Yazı."),
    _v("ref", "edge", ["kaynak-notu"], "Kant öldü.<ref name=\"a\">Kaynak</ref><ref name=\"b\" /> <!-- not -->Sonra.",
       "Kant öldü. Sonra."),
    _v("liste", "edge", ["liste-ve-baslik"], "== Hayatı ==\n* Doğdu.\n# Öldü.\n: Girinti.", "Doğdu.\nÖldü.\nGirinti."),
    _v("tablo", "edge", ["tablo"], "Önce.\n{| class=\"x\"\n! Başlık\n| hücre\n|}\nSonra.", "Önce.\nSonra."),
    _g("viki-sayi", {"viki": 1}),
    _g("alan-yok", {}),
    _g("fazla-alan", {"viki": "a", "dil": "tr"}),
]
