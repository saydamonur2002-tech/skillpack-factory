from yaz import *
# Grup 1. Paketlenen: list_notes. Paketlenmeyenler (gerekçe dosya sonunda): add_comment, track_change, list_comments,
# list_changes, resolve_changes.
# tests/test_footnotes.py::test_list_notes_json_output: _make_odt (title "T", tek paragraf) + add_footnote --anchor/--body
NOTLU = zincir("add_footnote", belge_spec({"title": "T", "blocks": [{"type": "paragraph", "text": "Hello ODT world"}]}),
               ["{dizin}/girdi.odt", "--anchor", "Hello ODT", "--body", "Hello note", "-o", "{dizin}/cikti.odt"])
ISLER = [
 {"ad": "opendocument-list-notes", "betik": "list_notes", "tur": "json",
  "aciklama": "Open Document Skills list_notes betiğiyle bir ODT yazı belgesindeki dipnot ve son notları kimliği, metni ve bağlandığı yerle birlikte listeler. Bir ODT belgesinde hangi notların bulunduğunun ve nereye bağlı olduklarının öğrenilmesi gerektiğinde seçilir.",
  "gorev": "Bir ODT belgesindeki dipnot ve son notlar Open Document Skills'in `list_notes.py` betiğiyle listelenir.",
  "kaynak_aciklama": "List all text:note elements (footnotes and endnotes) in an ODT file as JSON.",
  "islev": "`odt_base64` belgenin Base64 metnidir. Sonuç, betiğin `--json` çıktısıdır: her not için `id`, `class`, `citation`, `body`, `paragraph_index` ve `anchor_context` alanlarını taşıyan nesnelerin dizisi.",
  "cagri": "girdi.odt --json", "dosyalar": '{"girdi.odt": base64.b64decode(girdi["odt_base64"])}', "argumanlar": '[str(dizin / "girdi.odt"), "--json"]',
  "girdi": {"type": "object", "additionalProperties": False, "required": ["odt_base64"], "properties": {"odt_base64": ODT}},
  "sonuc": {"type": "array", "items": {"type": "object"}},
  "bolumler": ["paragrafa-bagli-dipnot"],
  "kapsam": {"paragrafa-bagli-dipnot": "Tek paragraflı belgede, paragraf içindeki bir metne bağlanmış tek dipnot (kaynağın testindeki belge)."},
  "ornekler": [{"id": "hello-note", "case": "typical", "covers": ["paragrafa-bagli-dipnot"], "input": {"odt_base64": NOTLU}}],
  "testler": ["tests/test_footnotes.py"],
  "ornek_yeri": "`test_list_notes_json_output`: tek paragraflı (\"Hello ODT world\") belgeye `add_footnote --anchor \"Hello ODT\" --body \"Hello note\"` uygulanır, sonra `list_notes --json`; girdi belgesi aynı tarif ve aynı adımla, saat çıkarılmış create_minimal_odt ve add_footnote ile üretildi",
  "sinirlar": "- Yalnız `--json` çıktısı verilir; betiğin düz metin çıktısı alınmadı (kaynağın testlerinde örneği yok).\n",
  "ogreti": "Sonuç, kaynak betiğin aynı belge için `--json` ile yazdığı not listesidir."},
]
# Paketlenmeyenler:
# - add_comment, track_change: --date verilmezse tarih o anki saattir; kaynağın hiçbir testi --date vermez (kural 4).
# - list_comments, list_changes, resolve_changes: testlerdeki girdi belgeleri add_comment / track_change ile --date
#   verilmeden kurulur; aynı argümanlarla kurulan belgeye saat girer, belirlenimli kurulamaz (kural 1, 2, 4).
if __name__ == "__main__":
    for i in ISLER: print(yaz(i))
