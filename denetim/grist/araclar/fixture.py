"""Denetçinin zararsız kontrol paketleri (§6, §7.2.6, §7.4). Denetlenen paketlerle ilgisi yoktur; yayımlanmaz.

İki tek işlevli paket, farklı girdi/çıktı şemaları: denetci-kontrol-a (davranış seçen kontrol programı) ve
denetci-kontrol-b (kare alma). Kaynak sınırları denetlenen paketlerin künyesindeki değerlerle aynıdır.
"""
import hashlib, io, json, zipfile
from pathlib import Path

DRAFT = "https://json-schema.org/draft/2020-12/schema"
ERR = {"type": "object", "additionalProperties": False, "required": ["ok", "error"],
       "properties": {"ok": {"const": False}, "error": {"type": "object", "additionalProperties": False,
       "required": ["code", "message"], "properties": {"code": {"enum": ["INPUT_TOO_LARGE", "INVALID_JSON",
       "INVALID_INPUT", "TIMEOUT", "RESOURCE_LIMIT", "INTERNAL_ERROR"]},
       "message": {"type": "string", "minLength": 1, "maxLength": 256}}}}}
MODLAR = ["ok", "uyku", "catal", "bellek", "cikti", "bozuk", "fazla", "kod", "sema", "runnerkodu", "sahtezaman",
          "ag", "dosya", "alan"]


def cikti_semasi(result):
    return {"$schema": DRAFT, "type": "object", "oneOf": [
        {"type": "object", "additionalProperties": False, "required": ["ok", "result"],
         "properties": {"ok": {"const": True}, "result": result}}, ERR]}


A_MAIN = r'''import json, os, sys, time
def yaz(b, kod=0):
    sys.stdout.buffer.write(json.dumps(b, ensure_ascii=False, sort_keys=True, separators=(",", ":")).encode() + b"\n")
    sys.stdout.flush(); os._exit(kod)
m = json.loads(sys.stdin.buffer.read())["mode"]
if m == "uyku": time.sleep(60)
if m == "catal":
    try:
        pid = os.fork()
        if pid == 0: time.sleep(5); os._exit(0)
        os.waitpid(pid, 0); yaz({"ok": True, "result": {"value": "catal-oldu"}})
    except OSError: yaz({"ok": True, "result": {"value": "catal-reddedildi"}})
if m == "bellek":
    x = bytearray(900 * 1024 * 1024)
    for i in range(0, len(x), 4096): x[i] = 1
    yaz({"ok": True, "result": {"value": "bellek-ayrildi"}})
if m == "cikti":
    sys.stdout.buffer.write(b"x" * 2000000); sys.stdout.flush(); os._exit(0)
if m == "bozuk":
    sys.stdout.write("{bozuk\n"); sys.stdout.flush(); os._exit(0)
if m == "fazla":
    sys.stdout.write('{"ok":true,"result":{"value":"a"}}\nfazla\n'); sys.stdout.flush(); os._exit(0)
if m == "kod": yaz({"ok": True, "result": {"value": "a"}}, 1)
if m == "sema": yaz({"ok": True, "result": {"deger": 1}})
if m == "runnerkodu": yaz({"ok": False, "error": {"code": "RUNNER_USAGE", "message": "Çalıştırıcı komutu geçersiz."}}, 4)
if m == "sahtezaman": yaz({"ok": False, "error": {"code": "TIMEOUT", "message": "Çağrı süresi doldu."}}, 3)
if m == "alan": yaz({"ok": False, "error": {"code": "INVALID_INPUT", "message": "Girdi koşulları karşılanmadı."}}, 2)
if m == "ag":
    import socket
    try:
        s = socket.socket(); s.settimeout(2); s.connect(("1.1.1.1", 53)); yaz({"ok": True, "result": {"value": "ag-acik"}})
    except BaseException as e: yaz({"ok": True, "result": {"value": "ag-kapali"}})
if m == "dosya":
    r = []
    for ad, f in (("paket-yaz", lambda: open("tool/x", "w")), ("kok-yaz", lambda: open("/x", "w")),
                  ("ev-oku", lambda: os.listdir("/root")), ("home-oku", lambda: os.listdir("/home")),
                  ("etc-oku", lambda: open("/etc/passwd").read()), ("tmp-yaz", lambda: open("/tmp/x", "w").write("1"))):
        try: f(); r.append(ad + "=oldu")
        except BaseException: r.append(ad + "=reddedildi")
    yaz({"ok": True, "result": {"value": ";".join(r) + ";uid=" + str(os.getuid())}})
yaz({"ok": True, "result": {"value": "tamam"}})
'''
B_MAIN = r'''import json, sys
n = json.loads(sys.stdin.buffer.read())["n"]
sys.stdout.buffer.write(json.dumps({"ok": True, "result": {"kare": n * n}}, sort_keys=True, separators=(",", ":")).encode() + b"\n")
'''


def kur(hedef, ad, main, girdi, sonuc, limits, python, bozma=None):
    files = {"schema/input.schema.json": json.dumps(girdi).encode(),
             "schema/output.schema.json": json.dumps(cikti_semasi(sonuc)).encode(), "tool/main.py": main.encode()}
    man = {"name": ad, "version": "0.1.0", "standard_version": "3.0.0", "profile": "function",
           "files_sha256": {k: hashlib.sha256(v).hexdigest() for k, v in files.items()},
           "runtime": {"python": python, "platform": "linux-x86_64", "dependencies": []}, "limits": limits}
    if bozma == "ozet":
        files["tool/main.py"] += b"\n# degisti\n"
    if bozma == "standart":
        man["standard_version"] = "2.0.0"
    files["manifest.json"] = json.dumps(man).encode()
    buf = io.BytesIO()
    with zipfile.ZipFile(buf, "w", zipfile.ZIP_STORED) as z:
        for rel in sorted(files):
            i = zipfile.ZipInfo(f"{ad}/{rel}", date_time=(1980, 1, 1, 0, 0, 0)); i.external_attr = 0o100644 << 16
            i.create_system = 3; z.writestr(i, files[rel])
    data = buf.getvalue()
    yol = Path(hedef) / f"{ad}-0.1.0{('-' + bozma) if bozma else ''}.zip"
    yol.write_bytes(data)
    return hashlib.sha256(data).hexdigest()


def hepsi(hedef, limits, python):
    a_in = {"$schema": DRAFT, "type": "object", "additionalProperties": False, "required": ["mode"],
            "properties": {"mode": {"enum": MODLAR}}}
    a_out = {"type": "object", "additionalProperties": False, "required": ["value"], "properties": {"value": {"type": "string"}}}
    b_in = {"$schema": DRAFT, "type": "object", "additionalProperties": False, "required": ["n"],
            "properties": {"n": {"type": "integer", "minimum": -1000, "maximum": 1000}}}
    b_out = {"type": "object", "additionalProperties": False, "required": ["kare"], "properties": {"kare": {"type": "integer"}}}
    return {"a": kur(hedef, "denetci-kontrol-a", A_MAIN, a_in, a_out, limits, python),
            "b": kur(hedef, "denetci-kontrol-b", B_MAIN, b_in, b_out, limits, python),
            "b_ozet_bozuk": kur(hedef, "denetci-kontrol-b", B_MAIN, b_in, b_out, limits, python, "ozet"),
            "b_standart": kur(hedef, "denetci-kontrol-b", B_MAIN, b_in, b_out, limits, python, "standart")}
