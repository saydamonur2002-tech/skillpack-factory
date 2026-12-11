"""F7 geniş fark taraması: aynı girdiler Python başvurusuna ve C paketine verilir, çıkış kodu ve
yanıt baytları karşılaştırılır. Elle yazılmış kenar durumlar, sabit tohumlu (20261211) rastgele
girdiler, kayan sayı eşikleri, desen sonu LF ve 65536 bayta sığan en derin iç içelik. Sonuç JSON olarak yazılır.

Kullanım (chain/ dizininden):
    $PY ekosistem/c/fark_tarama.py [--cikti runs/f7-capraz/fark-tarama.json]
$PY, Python paketinin çalışma ortamıdır (requirements-runtime.txt).
"""

import argparse
import hashlib
import json
import os
import random
import subprocess
import sys
import tempfile
import zipfile
from pathlib import Path

CHAIN = Path(__file__).resolve().parents[2]
PY_ARCHIVE = CHAIN / "catalog" / "sales-monthly-total-0.1.1.zip"
C_ARCHIVE = CHAIN / "catalog-deneysel" / "sales-monthly-total-c-0.1.1.zip"
ENV = {"PATH": "/usr/bin:/bin", "LANG": "C.UTF-8", "LC_ALL": "C.UTF-8", "PYTHONHASHSEED": "0", "TZ": "UTC"}


def cases():
    T=b'{"currency":"TRY","sales_rows":%s}'
    yield b''; yield b' '; yield b'\xef\xbb\xbf{}'; yield b'{} x'; yield b'{}{}'
    yield b'{"a":1,"a":2}'; yield b'{"a":1,"\\u0061":2}'; yield b'[1,]'; yield b'{"a" 1}'
    yield b'NaN'; yield b'{"a":Infinity}'; yield b'{"a":-Infinity}'; yield b'{"a":01}'; yield b'{"a":1.}'; yield b'{"a":.5}'
    yield b'{"a":1e400}'; yield b'{"a":-1e400}'; yield b'{"a":1e-400}'; yield b'{"a":9007199254740991}'; yield b'{"a":9007199254740992}'
    yield b'{"a":-9007199254740991}'; yield b'{"a":-9007199254740992}'; yield b'{"a":1'+b'0'*5000+b'}'
    yield b'{"a":"\\ud800"}'; yield b'{"a":"\\udc00"}'; yield b'{"a":"\\ud83d\\ude00"}'; yield b'{"\\ud800":1}'; yield b'{"a":"\\ud83dx"}'
    yield b'{"a":"\x01"}'; yield b'{"a":"\x7f"}'; yield b'{"a":"\\x"}'; yield b'{"a":"\\u12"}'; yield b'{"a":"\\uZZZZ"}'
    yield b'{"a":"\xc3\x28"}'; yield b'{"a":"\xed\xa0\x80"}'; yield b'{"a":"\xc0\xaf"}'; yield b'{"a":"\xf4\x90\x80\x80"}'; yield b'{"a":"\xe2\x82"}'
    yield b'\t\n\r {"currency":"TRY","sales_rows":[]} \n'; yield b'\x0c{}'; yield b'{"currency":"TRY","sales_rows":[]}\x00'
    yield b'"x"'; yield b'[]'; yield b'null'; yield b'true'; yield b'1'
    yield T%b'[]'; yield b'{"currency":"try","sales_rows":[]}'; yield b'{"currency":"TRY\\n","sales_rows":[]}'
    yield b'{"currency":"TRY\\n\\n","sales_rows":[]}'; yield b'{"currency":"TR","sales_rows":[]}'; yield b'{"currency":"\\u0054RY","sales_rows":[]}'
    yield b'{"currency":"T\xc3\x9cR","sales_rows":[]}'; yield b'{"currency":"TRY","sales_rows":{}}'; yield b'{"currency":1,"sales_rows":[]}'
    for amt in ["0","-0","00","-0.00","1.5","1.","1.123456789",".5","1e3","+1","1"*24,"1"*25,"9"*24+".99999999","-"+"9"*24,"100\n","100\n\n"," 100","100 ","١","0.10","-0.10"]:
        yield T%json.dumps([{"date":"2026-01-01","amount":amt}]).encode()
    for d in ["2024-02-29","2023-02-29","0000-01-01","0001-01-01","9999-12-31","2024-13-01","2024-00-10","2024-04-31","2024-01-00","2024-1-01","2024-01-01\n","2024-01-01T00","20240101","1900-02-29","2000-02-29"]:
        yield T%json.dumps([{"date":d,"amount":"1"}]).encode()
    yield T%b'[{"date":"2026-01-01"}]'; yield T%b'[{"date":"2026-01-01","amount":"1","x":1}]'; yield T%b'[{"date":"2026-01-01","amount":1}]'
    yield T%b'[null]'; yield T%b'[[]]'; yield b'{"currency":"TRY","sales_rows":[],"x":null}'
    yield T%json.dumps([{"date":"2026-01-01","amount":"9"*24+".99999999"}]*900).encode()
    yield T%json.dumps([{"date":"2026-%02d-01"%(i%12+1),"amount":"-0.5"} for i in range(40)]).encode()
    yield b' '*65536; yield b' '*65537; yield T%b'[]'+b' '*(65536-len(T%b'[]')); yield T%b'[]'+b' '*(65537-len(T%b'[]'))

    # kayan nokta eşikleri (sinirlar.h)
    from fractions import Fraction as Fr
    M=2**1024-2**970; Z=Fr(1,2**1075)
    def dec(fr,nd):
        # fr'yi nd kesir basamakla aşağı/yukarı yuvarla
        q=fr*10**nd; a=q.numerator//q.denominator
        return [a, a+1]
    lits=[str(M).encode(), str(M-1).encode(), str(M+1).encode(), (str(M)+".0").encode(), (str(M-1)+".9999999999").encode(),
          b"1.7976931348623157e308", b"1.7976931348623158e308", b"1.7976931348623159e308", b"17976931348623157e292",
          b"0."+b"0"*400+b"1e400", b"1e-324", b"2e-324", b"2.4703282292062327e-324", b"2.4703282292062328e-324", b"2.4703282292062327e-324", b"4.9406564584124654e-324", b"1e-400", b"0e999999999", b"0.000e-5"]
    for nd in (1075, 1080):
        for a in dec(Z, nd):
            t=str(a).rjust(nd,"0"); lits.append(("0."+t).encode())
    lits.append(("0."+"0"*323+"24703282292062327208828439643411068618252990130716238221279284125033775363510437593264991818081799618989828234772285886546332835517796989819938739800539093906315035659515570226392290858392449105184435931802849936536152500319370457678249219365623669863658480757001585769269903706311928279558551332927834338409351978015531246597263579574622766465272827220056374006485499977096599470454020828166226237857393450736339007967761930577506740176324673600968951340535537458516661134223766678604162159680461914467291840300530057530849048765391711386591646239524912623653881879636239373280423891018672348497668235089863388587925628302755995657524455507255189313690836254779186948667994968324049705821028513185451396213837722826145437693412532098591327667236328125").encode())
    for l in list(lits): lits.append(b"-"+l)
    for l in lits:
        yield b'{"a":'+l+b'}'
        yield b'['*995+l+b']'*995
        yield b'['*996+l+b']'*996
    rnd=random.Random(20261211)
    pieces=[b'{',b'}',b'[',b']',b',',b':',b'"a"',b'"currency"',b'"TRY"',b'"sales_rows"',b'"date"',b'"amount"',b'"2026-01-05"',b'"1.5"',b'1',b'-0.0',b'true',b'null',b' ',b'"\\ud800"',b'"\\n"']
    for _ in range(400):
        yield b''.join(rnd.choice(pieces) for _ in range(rnd.randint(1,14)))
    for _ in range(300):
        rows=[]
        for _ in range(rnd.randint(0,8)):
            y=rnd.choice([1,1999,2000,2023,2024,9999]); m=rnd.randint(0,13); dd=rnd.randint(0,32)
            ip=str(rnd.randint(0,10**rnd.randint(0,25))); 
            if rnd.random()<0.3: ip="-"+ip
            if rnd.random()<0.6: ip+="."+str(rnd.randint(0,10**rnd.randint(1,9)-1)).zfill(rnd.randint(1,9))
            rows.append({"date":"%04d-%02d-%02d"%(y,m,dd),"amount":ip})
        yield T%json.dumps(rows).encode()
    # derinlik modeli
    leafs=[b'1',b'true',b'null',b'"x"',b'"a\\"b"',b'1.5',b'-1.5',b'-0.0',b'0.0',b'[]',b'{}',b'{"k":1}',b'{"k\\"":1}',b'{"a\\n":"b"}',b'"\\u0001"']
    for _ in range(250):
        v=rnd.choice(leafs); n=rnd.randint(985,1000)
        for _ in range(n):
            if rnd.random()<0.5: v=b'['+v+b']'
            else: v=b'{'+rnd.choice([b'"a"',b'"q\\""'])+b':'+v+b'}'
        yield v
    for _ in range(300):
        v=rnd.choice(leafs); n=rnd.randint(975,1000)
        for _ in range(n):
            r=rnd.random()
            if r<0.8: v=b'['+v+b']'
            elif r<0.9: v=b'[1,{},'+v+b']'
            else: v=b'{'+rnd.choice([b'"a"',b'"q\\""'])+b':'+v+b'}'
        if rnd.random()<0.5: v=b'['+v+b',{"z":1}]'
        yield v
    # sınırsız iç içelik: 65536 bayta sığan en derin değerler; hepsi şemaya gider
    for n in (2000, 9000, 20000, 32766):
        yield b'['*n+b']'*n
        yield b'['*n+b']'*(n-1)
        yield b'{"a":'*(n//5)+b'1'+b'}'*(n//5)
    n=32740
    yield b'{"currency":'+b'['*n+b']'*n+b',"sales_rows":[]}'
    for leaf in (b'"\\ud800"', b'1e400', b'9007199254740992', b'{"a":1,"a":2}', b'NaN', b'"\x01"', b'1', b'"TRY"'):
        yield b'{"currency":"TRY","sales_rows":'+b'['*20000+leaf+b']'*20000+b'}'
    for s_ in (b'TRY', b'TRY\\n', b'TRY\\n\\n', b'\\nTRY', b'TRY\\r', b'TRY\\u2028'):
        yield b'{"currency":"'+s_+b'","sales_rows":[{"date":"2026-01-01","amount":"1"}]}'


def main(argv=None):
    parser = argparse.ArgumentParser()
    parser.add_argument("--cikti", default=None)
    args = parser.parse_args(argv)
    with tempfile.TemporaryDirectory(prefix="fark-") as tmp:
        roots = {}
        for key, archive in (("py", PY_ARCHIVE), ("c", C_ARCHIVE)):
            with zipfile.ZipFile(archive) as zf:
                zf.extractall(Path(tmp) / key)
                roots[key] = Path(tmp) / key / zf.namelist()[0].split("/")[0]
        os.chmod(roots["c"] / "tool/main", 0o555)
        run = {
            "py": lambda raw: subprocess.run([sys.executable, "-B", "tool/main.py"], cwd=roots["py"], input=raw,
                                             capture_output=True, env=ENV, timeout=60),
            "c": lambda raw: subprocess.run([str(roots["c"] / "tool/main")], cwd=roots["c"], input=raw,
                                            capture_output=True, env=ENV, timeout=60),
        }
        total, diffs, codes = 0, [], {}
        for raw in cases():
            total += 1
            a, b = run["py"](raw), run["c"](raw)
            a, b = (a.returncode, a.stdout), (b.returncode, b.stdout)
            codes[str(a[0])] = codes.get(str(a[0]), 0) + 1
            if a != b:
                diffs.append({"girdi_sha256": hashlib.sha256(raw).hexdigest(), "girdi_basi": raw[:120].decode("utf-8", "replace"),
                              "python": [a[0], a[1].decode("utf-8", "replace")], "c": [b[0], b[1].decode("utf-8", "replace")]})
    result = {
        "python_arsiv_sha256": hashlib.sha256(PY_ARCHIVE.read_bytes()).hexdigest(),
        "c_arsiv_sha256": hashlib.sha256(C_ARCHIVE.read_bytes()).hexdigest(),
        "python_surumu": sys.version.split()[0], "tohum": 20261211,
        "girdi_sayisi": total, "fark_sayisi": len(diffs), "cikis_kodlari": dict(sorted(codes.items())), "farklar": diffs[:20],
    }
    text = json.dumps(result, ensure_ascii=False, indent=2) + "\n"
    if args.cikti:
        Path(args.cikti).parent.mkdir(parents=True, exist_ok=True)
        Path(args.cikti).write_text(text, encoding="utf-8")
    print(json.dumps({k: result[k] for k in ("girdi_sayisi", "fark_sayisi", "cikis_kodlari")}, ensure_ascii=False))
    return 0 if not diffs else 1


if __name__ == "__main__":
    sys.exit(main())
