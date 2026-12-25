from yaz import *
MD = json.load(open('/tmp/claude-0/s/829310560760/scratchpad/ods/tanim/sample_md.json'))
ISLER = [
 {"ad": "opendocument-create-from-markdown", "betik": "create_from_markdown", "tur": "odt", "surum": "1.2.0",
  "aciklama": "Open Document Skills create_from_markdown betiğiyle Markdown metninden ODT yazı belgesi üretir ve belgeyi Base64 olarak verir. Başlık, liste, tablo, bağlantı ve dipnot içeren bir Markdown metninin ODT belgesine çevrilmesi gerektiğinde seçilir.",
  "gorev": "Bir Markdown metni Open Document Skills'in `create_from_markdown.py` betiğiyle ODT yazı belgesine çevrilir.",
  "kaynak_aciklama": "Create an ODT file from a Markdown document (headings, bold/italic, links, nested lists, tables, footnotes).",
  "islev": "`markdown` belgenin Markdown metnidir. Sonuç üretilen belgedir (`odt_base64`).",
  "cagri": "girdi.md cikti.odt", "dosyalar": '{"girdi.md": girdi["markdown"].encode("utf-8")}',
  "argumanlar": '[str(dizin / "girdi.md"), str(dizin / "cikti.odt")]',
  "girdi": {"type": "object", "additionalProperties": False, "required": ["markdown"], "properties": {"markdown": {"type": "string"}}},
  "bolumler": ["zengin-markdown"],
  "kapsam": {"zengin-markdown": "Başlık, vurgu, bağlantı, liste, tablo ve dipnot içeren Markdown metni (kaynağın SAMPLE_MD örneği)."},
  "ornekler": [{"id": "sample-md", "case": "typical", "covers": ["zengin-markdown"], "input": {"markdown": MD}}],
  "testler": ["tests/test_markdown_to_odt.py"], "ornek_yeri": "`EndToEndTests`, `SAMPLE_MD`",
  "sinirlar": "- Markdown içindeki yerel resim dosyaları pakette bulunmaz; örnek resimsizdir. Betiğin `--title` ve `--theme` seçenekleri alınmadı.\n",
  "ogreti": "Sonuç, kaynak betiğin aynı Markdown metniyle ürettiği ODT dosyasıdır; yalnız oluşturma zamanı ve arşiv tarihleri taşımaz."},
]
if __name__ == "__main__":
    for i in ISLER: print(yaz(i))
