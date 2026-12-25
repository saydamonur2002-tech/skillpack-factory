import ast, base64, io, json, subprocess, sys, tempfile, zipfile
from pathlib import Path
from xml.etree import ElementTree as ET
YAZ = Path("/tmp/claude-0/s/829310560760/scratchpad/ods/yaz")
SRC = Path("/home/user/skillpack-factory/chain/fabrika/kaynaklar/open-document-skills-5c9986b360e1e318fd8eff5d3538509dfad62a3b")
NS = {"office": "urn:oasis:names:tc:opendocument:xmlns:office:1.0", "text": "urn:oasis:names:tc:opendocument:xmlns:text:1.0",
      "draw": "urn:oasis:names:tc:opendocument:xmlns:drawing:1.0", "manifest": "urn:oasis:names:tc:opendocument:xmlns:manifest:1.0",
      "xlink": "http://www.w3.org/1999/xlink"}
q = lambda p, l: f"{{{NS[p]}}}{l}"
def oku(ad):
    d = {}
    for s in (YAZ / f"oracle-opendocument-{ad}.txt").read_text(encoding="utf-8").splitlines():
        k, _, v = s.partition(" "); d[k] = ast.literal_eval(v)
    return d
def odt(v): return base64.b64decode(v["odt_base64"])
def content(v): return ET.fromstring(zipfile.ZipFile(io.BytesIO(odt(v))).read("content.xml"))
def say(c, etiket): return [e for e in c.iter() if e.tag == q("text", etiket)]
def validate(v, *ek):
    with tempfile.TemporaryDirectory() as t:
        p = Path(t) / "x.odt"; p.write_bytes(odt(v))
        return subprocess.run([sys.executable, str(SRC / "skills/odt/scripts/validate_refs.py"), str(p), *ek], capture_output=True, text=True)
n = 0
def ok(kosul, ad):
    global n; n += 1
    print("OK  " if kosul else "FAIL", ad)

b = oku("add-bookmark")
m = say(content(b["nokta-k1"]), "bookmark"); ok(len(m) == 1 and m[0].get(q("text", "name")) == "K1", "bookmark point K1")
for k, ad in (("aralik-paragraf-ici", "RangeB"), ("aralik-paragraflar-arasi", "CrossRange")):
    c = content(b[k]); s, e = say(c, "bookmark-start"), say(c, "bookmark-end")
    ok(len(s) == 1 and len(e) == 1 and s[0].get(q("text", "name")) == ad == e[0].get(q("text", "name")), "bookmark range " + ad)
r = validate(b["nokta-dupbm-ikinci"]); ok(r.returncode != 0 and "Duplicate" in r.stdout, "bookmark duplicate -> validate_refs Duplicate")

a = oku("add-reference")
f = say(content(a["yer-imi-c1-chapter"]), "bookmark-ref")
ok(len(f) == 1 and f[0].get(q("text", "ref-name")) == "C1" and f[0].get(q("text", "reference-format")) == "chapter", "reference C1 chapter")
r = validate(a["hedef-yok"]); ok(r.returncode != 0 and "Dangling" in r.stdout, "reference dangling -> validate_refs Dangling")

s = oku("add-sequence")
c = content(s["figure-karte"]); d = c.find(".//office:text/text:sequence-decls", NS).findall("text:sequence-decl", NS)
ok(len(d) == 1 and d[0].get(q("text", "name")) == "Figure" and c.find(".//text:sequence", NS).get(q("text", "ref-name")) == "fig:karte", "sequence creates decls")
c = content(s["figure-f2"])
ok(len(c.findall(".//office:text/text:sequence-decls/text:sequence-decl", NS)) == 1 and len(c.findall(".//text:sequence", NS)) == 2, "sequence reuses decls")
c = content(s["figure-f1-ornek"]); ok(c.find(".//text:sequence", NS).get(q("text", "ref-name")) == "f1", "sequence f1 present (first step of test_add_sequence_ref; test asserts only on later step)")

l = oku("list-refs")["yer-imi-k-ve-basvuru"]
ok(len(l["bookmarks"]) == 1 and l["bookmarks"][0]["name"] == "K" and len(l["references"]) == 1 and l["references"][0]["ref_name"] == "K", "list_refs json")
print("    list_refs:", json.dumps(l))

t = oku("add-toc")
tocs = say(content(t["basa"]), "table-of-content"); toc = tocs[0]; body = toc.find(q("text", "index-body")); ti = list(body.iter(q("text", "index-title")))
ok(len(tocs) == 1 and toc.get(q("text", "name")) == "Table of Contents1" and toc.find(q("text", "table-of-content-source")) is not None
   and len(ti) == 1 and ti[0].get(q("text", "name")) == "Table of Contents1_Head", "toc at start")
ot = content(t["ilk-bloktan-sonra"]).find(".//office:text", NS)
top = [c for c in ot if c.tag in {q("text", "h"), q("text", "p"), q("text", "table-of-content")}]
ok(top[1].tag == q("text", "table-of-content"), "toc after paragraph 1")
ok(len(say(content(t["background-ardina"]), "table-of-content")) == 1, "toc anchor")
src = next(iter(content(t["basa-bes-duzey"]).iter(q("text", "table-of-content-source"))))
ok(src.get(q("text", "outline-level")) == "5" and len(list(src.iter(q("text", "table-of-content-entry-template")))) == 5, "toc levels 5")
w = json.loads(validate(t["basa"]).stdout)["warnings"]; ok(all("no matching headings" not in x for x in w), "toc with headings: no warning")
w = json.loads(validate(t["basliksiz-basa"]).stdout)["warnings"]; ok(any("no matching headings" in x for x in w), "toc without headings: warning")

x = oku("add-alphabetical-index")["sona"]; i = say(content(x), "alphabetical-index")
ok(len(i) == 1 and i[0].find(q("text", "alphabetical-index-source")) is not None, "alphabetical index")
r = json.loads(validate(x).stdout); ok(r["status"] == "ok" and any("text:alphabetical-index" in w and "no text:alphabetical-index-mark" in w for w in r["warnings"]), "alphabetical index validate warning")

im = oku("add-index-mark")
m = say(content(im["first-chapter"]), "alphabetical-index-mark"); ok(len(m) == 1 and m[0].get(q("text", "key1")) == "Chapters" == m[0].get(q("text", "string-value")), "index mark anchor")
m = say(content(im["background-key2"]), "alphabetical-index-mark")
ok(len(m) == 1 and m[0].get(q("text", "key1")) == "Topics" and m[0].get(q("text", "key2")) == "Background" and m[0].get(q("text", "string-value")) == "Background research", "index mark key2")
ok(len(say(content(im["ikinci-paragraf"]), "alphabetical-index-mark")) == 1, "index mark paragraph 2")

il = oku("add-illustration-index")
i = say(content(il["figure-sona"]), "illustration-index"); ok(len(i) == 1 and i[0].find(q("text", "illustration-index-source")).get(q("text", "caption-sequence-name")) == "Figure", "illustration index Figure")
i = say(content(il["table-sona"]), "table-index"); ok(len(i) == 1 and i[0].find(q("text", "table-index-source")).get(q("text", "caption-sequence-name")) == "Table", "table index")
r = json.loads(validate(il["figure-sona"]).stdout); ok(r["status"] == "ok" and any("Figure" in w and "no matching text:sequence" in w for w in r["warnings"]), "illustration index validate warning")

bi = oku("add-bibliography")["sona"]; i = say(content(bi), "bibliography")
ok(len(i) == 1 and i[0].find(q("text", "bibliography-source")) is not None and i[0].find(q("text", "index-body")) is not None, "bibliography")
r = json.loads(validate(bi).stdout); ok(r["status"] == "ok" and any("text:bibliography" in w and "no text:bibliography-mark" in w for w in r["warnings"]), "bibliography validate warning")

ma = oku("add-math")
z = zipfile.ZipFile(io.BytesIO(odt(ma["pythagoras"]))); oc = z.read("Object 1/content.xml")
ok("Object 1/content.xml" in z.namelist() and b"http://www.w3.org/1998/Math/MathML" in oc and b"<math" in oc, "math mathml file")
mf = ET.fromstring(zipfile.ZipFile(io.BytesIO(odt(ma["ilk-paragraf"]))).read("META-INF/manifest.xml"))
en = {e.get(q("manifest", "full-path")): e.get(q("manifest", "media-type")) for e in mf.findall("manifest:file-entry", NS)}
ok(en.get("Object 1/") == "application/vnd.oasis.opendocument.formula" and en.get("Object 1/content.xml") == "text/xml", "math manifest entries")
ok("Object 1/content.xml" in zipfile.ZipFile(io.BytesIO(odt(ma["first"]))).namelist(), "math first step has Object 1 (test asserts after second step)")
ok(json.loads(validate(ma["eq"]).stdout)["status"] == "ok", "math validate ok")
print(n, "kontrol")
