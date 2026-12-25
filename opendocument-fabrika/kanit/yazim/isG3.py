"""Grup 3: insert_blocks, delete_block, edit_table (satır ekleme), restyle (başlıklar), list_citations.
inspect_package, pack_fodt, unpack_fodt paketlenmedi (gerekçe rapor edildi)."""
from yaz import *

GIRDI_ODT = '{"girdi.odt": base64.b64decode(girdi["odt_base64"])}'
CSL = str(KAYNAK / "tests/fixtures/refs.csl.json")

# tests/test_block_editing.py: base_odt ve fragment
BLOK_SPEC = {"title": "Doc", "blocks": [
    {"type": "heading", "level": 1, "text": "Intro"},
    {"type": "paragraph", "text": "Alpha paragraph."},
    {"type": "paragraph", "text": "Beta paragraph."},
    {"type": "table", "name": "T", "rows": [["a", "b"]]}]}
PARCA = [{"type": "heading", "level": 2, "text": "NEW HEAD"}, {"type": "paragraph", "text": "NEW PARA"}]
# tests/test_table_editing.py: base_odt
TABLO_SPEC = {"title": "T", "blocks": [{"type": "table", "name": "Data", "rows": [["Year", "Value"], ["2020", "100"]]}]}
# tests/test_restyle.py: base_odt
BICEM_SPEC = {"title": "T", "blocks": [
    {"type": "heading", "level": 1, "text": "One"},
    {"type": "paragraph", "text": "Body para."},
    {"type": "heading", "level": 2, "text": "Two"}]}
# tests/test_citations.py: _make_odt
ATIF_SPEC = {"title": "T", "blocks": [{"type": "paragraph", "text": "frühere Studien"}]}


def isler():
    blok = belge_spec(BLOK_SPEC)
    tablo = belge_spec(TABLO_SPEC)
    bicem = belge_spec(BICEM_SPEC)
    atifli = zincir("add_citation", belge_spec(ATIF_SPEC),
                    ["{dizin}/girdi.odt", "--anchor", "frühere Studien", "--source", CSL, "--key", "Mueller2020", "-o", "{dizin}/cikti.odt"])
    return [
     {"ad": "opendocument-insert-blocks", "betik": "insert_blocks", "tur": "odt", "json_gerek": True,
      "aciklama": "Open Document Skills insert_blocks betiğiyle bir ODT belgesine, verilen metni içeren bloğun önüne ya da arkasına veya belgenin sonuna yeni bloklar (başlık, paragraf, liste, tablo) ekler ve yeni belgeyi verir. Var olan bir ODT belgesinin belirli bir yerine yeni içerik blokları eklenmesi gerektiğinde seçilir.",
      "gorev": "Bir ODT belgesine Open Document Skills'in `insert_blocks.py` betiğiyle, verilen konuma yeni bloklar eklenir.",
      "kaynak_aciklama": "Insert a block fragment into an existing ODT.",
      "islev": "`odt_base64` belgenin Base64 metni, `blocks` eklenecek blokların dizisidir (create_minimal_odt tarifindeki blok biçimi). Konum tam olarak bir alanla verilir: `after_anchor` (bu metni içeren bloğun arkasına), `before_anchor` (bu metni içeren bloğun önüne) ya da `at` (`end`: belgenin sonuna). Sonuç blokları eklenmiş belgedir (`odt_base64`).",
      "cagri": "girdi.odt --blocks blocks.json (--after-anchor <after_anchor> | --before-anchor <before_anchor> | --at <at>) -o cikti.odt",
      "dosyalar": '{"girdi.odt": base64.b64decode(girdi["odt_base64"]), "blocks.json": json.dumps(girdi["blocks"], ensure_ascii=False).encode("utf-8")}',
      "argumanlar": '[str(dizin / "girdi.odt"), "--blocks", str(dizin / "blocks.json")]'
                    ' + (["--after-anchor", girdi["after_anchor"]] if "after_anchor" in girdi else [])'
                    ' + (["--before-anchor", girdi["before_anchor"]] if "before_anchor" in girdi else [])'
                    ' + (["--at", girdi["at"]] if "at" in girdi else [])'
                    ' + ["-o", str(dizin / "cikti.odt")]',
      "girdi": {"type": "object", "additionalProperties": False, "required": ["odt_base64", "blocks"],
                "properties": {"odt_base64": ODT, "blocks": {"type": "array", "minItems": 1, "items": {"type": "object"}},
                               "after_anchor": {"type": "string", "minLength": 1}, "before_anchor": {"type": "string", "minLength": 1},
                               "at": {"type": "string", "enum": ["end"]}},
                "oneOf": [{"required": ["after_anchor"]}, {"required": ["before_anchor"]}, {"required": ["at"]}]},
      "bolumler": ["capanin-arkasina", "capanin-onune", "belge-sonuna"],
      "kapsam": {"capanin-arkasina": "Bloklar, verilen metni içeren bloğun hemen arkasına eklenir.",
                 "capanin-onune": "Bloklar, verilen metni içeren bloğun hemen önüne eklenir.",
                 "belge-sonuna": "Bloklar belge gövdesinin sonuna eklenir."},
      "ornekler": [
          {"id": "capa-arkasi", "case": "typical", "covers": ["capanin-arkasina"], "input": {"odt_base64": blok, "blocks": PARCA, "after_anchor": "Alpha paragraph"}},
          {"id": "capa-onu", "case": "typical", "covers": ["capanin-onune"], "input": {"odt_base64": blok, "blocks": PARCA, "before_anchor": "Beta paragraph"}},
          {"id": "belge-sonu", "case": "typical", "covers": ["belge-sonuna"], "input": {"odt_base64": blok, "blocks": PARCA, "at": "end"}},
          {"id": "resim-blogu-reddi", "case": "invalid",
           "input": {"odt_base64": blok, "blocks": [{"type": "image", "path": "x.png"}], "at": "end"}}],
      "testler": ["tests/test_block_editing.py"],
      "ornek_yeri": "`InsertBlocksTests`: `test_insert_after_anchor`, `test_insert_before_anchor`, `test_insert_at_end`, `test_insert_rejects_image_block`; girdi belgesi testin `base_odt` tarifinden, saat çıkarılmış create_minimal_odt ile üretildi",
      "sinirlar": "- Resim bloğu (`type: image`) reddedilir; betik yalnız başlık, paragraf, liste ve tablo bloklarını ekler.\n- Konum alanlarından tam olarak biri verilir. Betiğin `--at-paragraph` seçeneği ve `--at start` değeri alınmadı (kaynağın testlerinde örneği yok).\n",
      "ogreti": "Sonuç, kaynak betiğin aynı belgeye aynı blokları aynı konuma eklediği belgedir."},

     {"ad": "opendocument-delete-block", "betik": "delete_block", "tur": "odt",
      "aciklama": "Open Document Skills delete_block betiğiyle bir ODT belgesinden tek bir bloğu (paragraf, başlık, liste ya da tablo) içerdiği metne ya da sırasına göre siler ve yeni belgeyi verir. Var olan bir ODT belgesinden bütün bir bloğun çıkarılması gerektiğinde seçilir.",
      "gorev": "Bir ODT belgesinden Open Document Skills'in `delete_block.py` betiğiyle tek bir blok silinir.",
      "kaynak_aciklama": "Delete a whole block — a paragraph, heading, list, or table — from an ODT.",
      "islev": "`odt_base64` belgenin Base64 metnidir. Blok tam olarak bir alanla seçilir: `anchor` (bu metni içeren ilk blok) ya da `paragraph` (üst düzey blokların 1'den başlayan sırası). `type` verilirse seçim o blok türüyle sınırlanır ve sıra yalnız o türdeki bloklar arasında sayılır. Sonuç bloğu silinmiş belgedir (`odt_base64`).",
      "cagri": "girdi.odt (--anchor <anchor> | --paragraph <paragraph>) [--type <type>] -o cikti.odt",
      "dosyalar": GIRDI_ODT,
      "argumanlar": '[str(dizin / "girdi.odt")]'
                    ' + (["--anchor", girdi["anchor"]] if "anchor" in girdi else [])'
                    ' + (["--paragraph", str(girdi["paragraph"])] if "paragraph" in girdi else [])'
                    ' + (["--type", girdi["type"]] if "type" in girdi else [])'
                    ' + ["-o", str(dizin / "cikti.odt")]',
      "girdi": {"type": "object", "additionalProperties": False, "required": ["odt_base64"],
                "properties": {"odt_base64": ODT, "anchor": {"type": "string", "minLength": 1},
                               "paragraph": {"type": "integer", "minimum": 1}, "type": {"type": "string", "enum": ["table"]}},
                "oneOf": [{"required": ["anchor"]}, {"required": ["paragraph"]}]},
      "bolumler": ["metne-gore", "siraya-gore", "ture-gore-sira"],
      "kapsam": {"metne-gore": "Verilen metni içeren blok silinir.",
                 "siraya-gore": "Üst düzey bloklar arasında verilen sıradaki blok silinir.",
                 "ture-gore-sira": "`type: table` ile yalnız tablolar sayılır ve verilen sıradaki tablo silinir."},
      "ornekler": [
          {"id": "metne-gore", "case": "typical", "covers": ["metne-gore"], "input": {"odt_base64": blok, "anchor": "Alpha paragraph"}},
          {"id": "ilk-tablo", "case": "typical", "covers": ["ture-gore-sira"], "input": {"odt_base64": blok, "paragraph": 1, "type": "table"}},
          {"id": "ucuncu-blok", "case": "typical", "covers": ["siraya-gore"], "input": {"odt_base64": blok, "paragraph": 3}}],
      "testler": ["tests/test_block_editing.py"],
      "ornek_yeri": "`DeleteBlockTests`: `test_delete_by_anchor`, `test_delete_table_by_type`, `test_delete_by_paragraph_index`; girdi belgesi testin `base_odt` tarifinden, saat çıkarılmış create_minimal_odt ile üretildi",
      "sinirlar": "- `anchor` ve `paragraph` alanlarından tam olarak biri verilir. `type` için yalnız `table` değeri alındı (kaynağın testlerindeki tek değer).\n",
      "ogreti": "Sonuç, kaynak betiğin aynı belgeden aynı seçimle bloğu sildiği belgedir."},

     {"ad": "opendocument-edit-table", "betik": "edit_table", "tur": "odt",
      "aciklama": "Open Document Skills edit_table betiğiyle bir ODT belgesindeki adı verilen tablonun sonuna bir satır ekler ve yeni belgeyi verir. Var olan bir ODT belgesindeki tabloya yeni bir veri satırı eklenmesi gerektiğinde seçilir.",
      "gorev": "Bir ODT belgesindeki adı verilen tablonun sonuna Open Document Skills'in `edit_table.py` betiğiyle bir satır eklenir.",
      "kaynak_aciklama": "Edit a table inside an ODT — add/delete rows and columns, set cells.",
      "islev": "`odt_base64` belgenin Base64 metni, `table` tablonun adı (`table:name`), `values` yeni satırın hücre değerleridir (eksik hücreler boş kalır, fazlası atılır). Sonuç satırı eklenmiş belgedir (`odt_base64`).",
      "cagri": "girdi.odt --table <table> --add-row <values...> -o cikti.odt", "dosyalar": GIRDI_ODT,
      "argumanlar": '[str(dizin / "girdi.odt"), "--table", girdi["table"], "--add-row"] + list(girdi["values"]) + ["-o", str(dizin / "cikti.odt")]',
      "girdi": {"type": "object", "additionalProperties": False, "required": ["odt_base64", "table", "values"],
                "properties": {"odt_base64": ODT, "table": {"type": "string", "minLength": 1},
                               "values": {"type": "array", "items": {"type": "string", "pattern": "^[^-]"}}}},
      "bolumler": ["satir-eklenir"],
      "kapsam": {"satir-eklenir": "Adı verilen tablo bulunur ve sonuna verilen değerlerle bir satır eklenir."},
      "ornekler": [
          {"id": "satir-ekle", "case": "typical", "covers": ["satir-eklenir"], "input": {"odt_base64": tablo, "table": "Data", "values": ["2021", "150"]}},
          {"id": "bilinmeyen-tablo", "case": "invalid", "input": {"odt_base64": tablo, "table": "Missing", "values": []}}],
      "testler": ["tests/test_table_editing.py"],
      "ornek_yeri": "`TableEditingTests`: `test_add_row`, `test_unknown_table_errors`; girdi belgesi testin `base_odt` tarifinden, saat çıkarılmış create_minimal_odt ile üretildi",
      "sinirlar": "- Belgede o adda tablo yoksa betik reddeder.\n- Bu pakette yalnız satır ekleme vardır; betiğin `--add-column`, `--delete-row`, `--delete-column`, `--set-cell` işlemleri alınmadı.\n"
                  "- Hücre değeri `-` ile başlayamaz (komut satırında seçenek sayılır).\n",
      "ogreti": "Sonuç, kaynak betiğin aynı belgedeki aynı tabloya aynı değerlerle satır eklediği belgedir."},

     {"ad": "opendocument-restyle", "betik": "restyle", "tur": "odt",
      "aciklama": "Open Document Skills restyle betiğiyle bir ODT belgesindeki bütün başlıklara verilen paragraf biçemi adını atar ve yeni belgeyi verir. Var olan bir ODT belgesindeki başlıkların biçeminin topluca değiştirilmesi gerektiğinde seçilir.",
      "gorev": "Bir ODT belgesindeki bütün başlıkların biçemi Open Document Skills'in `restyle.py` betiğiyle verilen biçem adına çevrilir.",
      "kaynak_aciklama": "Bulk-restyle paragraphs and headings in an ODT.",
      "islev": "`odt_base64` belgenin Base64 metni, `style` başlıklara (`text:h`) atanacak biçem adıdır. Paragraflara dokunulmaz. Biçem belgede tanımlı olmasa da ad atanır. Sonuç yeniden biçemlenmiş belgedir (`odt_base64`).",
      "cagri": "girdi.odt --headings --style <style> -o cikti.odt", "dosyalar": GIRDI_ODT,
      "argumanlar": '[str(dizin / "girdi.odt"), "--headings", "--style", girdi["style"], "-o", str(dizin / "cikti.odt")]',
      "girdi": {"type": "object", "additionalProperties": False, "required": ["odt_base64", "style"],
                "properties": {"odt_base64": ODT, "style": {"type": "string", "minLength": 1, "pattern": "^[^-]"}}},
      "bolumler": ["basliklar-yeniden-bicemlenir"], "uclar": ["tanimsiz-bicem-adi"],
      "kapsam": {"basliklar-yeniden-bicemlenir": "Belgedeki bütün başlıklara verilen biçem adı atanır.",
                 "tanimsiz-bicem-adi": "Biçem adı belgede tanımlı değildir; betik uyarır ama adı yine atar (kaynağın iki örneğinde de biçem tanımsızdır)."},
      "ornekler": [
          {"id": "basliklar-fancy", "case": "typical", "covers": ["basliklar-yeniden-bicemlenir", "tanimsiz-bicem-adi"], "input": {"odt_base64": bicem, "style": "Fancy"}},
          {"id": "tanimsiz-bicem", "case": "edge", "covers": ["tanimsiz-bicem-adi"], "input": {"odt_base64": bicem, "style": "Nonexistent"}}],
      "testler": ["tests/test_restyle.py"],
      "ornek_yeri": "`RestyleTests`: `test_restyle_headings_only`, `test_unknown_style_warns`; girdi belgesi testin `base_odt` tarifinden, saat çıkarılmış create_minimal_odt ile üretildi",
      "sinirlar": "- Bu pakette yalnız başlıkların topluca biçemlenmesi vardır; betiğin `--paragraphs`, `--current-style`, `--level` seçicileri alınmadı.\n"
                  "- Betiğin standart çıktısı (kaç ögenin biçemlendiği) ve tanımsız biçem uyarısı sonuçta yer almaz; sonuç yalnız belgedir.\n",
      "ogreti": "Sonuç, kaynak betiğin aynı belgede başlıklara aynı biçem adını atadığı belgedir."},

     {"ad": "opendocument-list-citations", "betik": "list_citations", "tur": "json",
      "aciklama": "Open Document Skills list_citations betiğiyle bir ODT belgesindeki kaynakça atıflarını (text:bibliography-mark) kimlik, paragraf sırası ve alanlarıyla listeler. Bir ODT belgesinde hangi kaynaklara atıf yapıldığının okunması gerektiğinde seçilir.",
      "gorev": "Bir ODT belgesindeki kaynakça atıfları Open Document Skills'in `list_citations.py` betiğiyle listelenir.",
      "kaynak_aciklama": "List all text:bibliography-mark citations in an ODT file as JSON.",
      "islev": "`odt_base64` belgenin Base64 metnidir. Sonuç, betiğin `--json` çıktısıdır: belge sırasındaki atıfların dizisi; her atıfta `identifier`, `text`, `paragraph_index` (1'den başlar) ve `fields` (atıf işaretinin öteki alanları) bulunur.",
      "cagri": "girdi.odt --json", "dosyalar": GIRDI_ODT, "argumanlar": '[str(dizin / "girdi.odt"), "--json"]',
      "girdi": {"type": "object", "additionalProperties": False, "required": ["odt_base64"], "properties": {"odt_base64": ODT}},
      "sonuc": {"type": "array", "items": {"type": "object", "additionalProperties": False,
                                           "required": ["identifier", "text", "paragraph_index", "fields"],
                                           "properties": {"identifier": {"type": ["string", "null"]}, "text": {"type": ["string", "null"]},
                                                          "paragraph_index": {"type": "integer", "minimum": 1},
                                                          "fields": {"type": "object", "additionalProperties": {"type": "string"}}}}},
      "bolumler": ["tek-atifli-belge"],
      "kapsam": {"tek-atifli-belge": "Bir paragrafında tek kaynakça atıfı bulunan belge."},
      "ornekler": [{"id": "mueller2020", "case": "typical", "covers": ["tek-atifli-belge"], "input": {"odt_base64": atifli}}],
      "testler": ["tests/test_citations.py"], "veriler": ["tests/fixtures/refs.csl.json"],
      "ornek_yeri": "`test_list_citations_json_output`: testin tek paragraflı belgesine add_citation ile `tests/fixtures/refs.csl.json` içindeki `Mueller2020` atıfı eklenir; girdi belgesi aynı adımlarla, saat çıkarılmış create_minimal_odt ve add_citation ile üretildi",
      "sinirlar": "- Betiğin `--json` verilmediğindeki düz metin çıktısı alınmadı.\n",
      "ogreti": "Sonuç, kaynak betiğin aynı belge için `--json` ile yazdığı atıf listesidir."},
    ]


if __name__ == "__main__":
    for i in isler(): print(yaz(i))
