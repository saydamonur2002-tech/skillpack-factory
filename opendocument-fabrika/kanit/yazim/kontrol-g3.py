import ast, base64, io, json, subprocess, sys, tempfile, zipfile
from pathlib import Path
from xml.etree import ElementTree as ET
Y = Path("/tmp/claude-0/s/829310560760/scratchpad/ods/yaz")
K = Path("/home/user/skillpack-factory/chain/fabrika/kaynaklar/open-document-skills-5c9986b360e1e318fd8eff5d3538509dfad62a3b")
S = K / "skills/odt/scripts"
T = "urn:oasis:names:tc:opendocument:xmlns:text:1.0"; TB = "urn:oasis:names:tc:opendocument:xmlns:table:1.0"; O = "urn:oasis:names:tc:opendocument:xmlns:office:1.0"
def orc(ad):
    d = {}
    for s in (Y / f"oracle-{ad}.txt").read_text(encoding="utf-8").splitlines():
        k, _, v = s.partition(" "); d[k] = v if v.isidentifier() else ast.literal_eval(v)
    return d
def content(v): return ET.fromstring(zipfile.ZipFile(io.BytesIO(base64.b64decode(v["odt_base64"]))).read("content.xml"))
def texts(v):
    body = content(v).find(f".//{{{O}}}text")
    return ["".join(c.itertext()) for c in body if c.tag in (f"{{{T}}}h", f"{{{T}}}p")]
o = orc("opendocument-insert-blocks")
t = texts(o["capa-arkasi"]); assert t[t.index("Alpha paragraph.")+1] == "NEW HEAD" and t[t.index("Alpha paragraph.")+2] == "NEW PARA"
t = texts(o["capa-onu"]); assert t[t.index("Beta paragraph.")-1] == "NEW PARA"
assert texts(o["belge-sonu"])[-1] == "NEW PARA"; assert o["resim-blogu-reddi"] == "ValueError"
print("insert_blocks: 4 test savı tutuyor")
o = orc("opendocument-delete-block")
t = texts(o["metne-gore"]); assert "Alpha paragraph." not in t and "Beta paragraph." in t
assert len(list(content(o["ilk-tablo"]).iter(f"{{{TB}}}table"))) == 0
assert "Alpha paragraph." not in texts(o["ucuncu-blok"])
print("delete_block: 3 test savı tutuyor")
o = orc("opendocument-edit-table")
tb = next(content(o["satir-ekle"]).iter(f"{{{TB}}}table"))
rows = [["".join(c.itertext()) for c in r if c.tag == f"{{{TB}}}table-cell"] for r in tb.findall(f"{{{TB}}}table-row")]
assert len(rows) == 3 and rows[-1] == ["2021", "150"], rows; assert o["bilinmeyen-tablo"] == "ValueError"
print("edit_table: 2 test savı tutuyor", rows)
o = orc("opendocument-restyle")
st = lambda v, tag: [n.attrib.get(f"{{{T}}}style-name") for n in content(v).iter(f"{{{T}}}{tag}")]
assert set(st(o["basliklar-fancy"], "h")) == {"Fancy"} and "Fancy" not in st(o["basliklar-fancy"], "p")
print("restyle: belge savları tutuyor; tanımsız:", st(o["tanimsiz-bicem"], "h"))
# restyle stdout savları: değiştirilmemiş betik, testin run_script çağrısı gibi (stderr stdout'a)
girdi = json.loads(open(Y / "opendocument-restyle.py", encoding="utf-8").read().split("VEKTORLER = ")[1].split("\n")[0].replace("'", '"')) if False else None
ns = {}; exec(open(Y / "opendocument-restyle.py", encoding="utf-8").read(), ns)
for v in ns["VEKTORLER"][:2]:
    with tempfile.TemporaryDirectory() as d:
        (Path(d) / "g.odt").write_bytes(base64.b64decode(v["input"]["odt_base64"]))
        r = subprocess.run([sys.executable, "-B", str(S / "restyle.py"), f"{d}/g.odt", "--headings", "--style", v["input"]["style"], "-o", f"{d}/c.odt"],
                           cwd=S, text=True, stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
        print("restyle stdout", v["id"], repr(r.stdout))
o = orc("opendocument-list-citations"); d = o["mueller2020"]
assert len(d) == 1 and d[0]["identifier"] == "Mueller2020" and d[0]["fields"]["bibliography-type"] == "article" and d[0]["fields"]["year"] == "2020"
print("list_citations: test savları tutuyor", d)
