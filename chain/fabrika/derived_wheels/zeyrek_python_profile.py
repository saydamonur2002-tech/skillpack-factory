"""Rebuild Zeyrek's documented Python-only installation as an explicitly versioned wheel.
The upstream CPython wheel declares a Rust accelerator requirement. In this profile upstream
Python sources and data remain byte-for-byte intact and only distribution metadata changes.
"""
import base64
import csv
import hashlib
import io
import json
from pathlib import Path
import argparse
import zipfile

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("original", type=Path, help="exact upstream wheel")
parser.add_argument("--output-dir", type=Path, required=True)
args = parser.parse_args()
original = args.original.resolve()
if original.name != 'zeyrek-1.1.0-py3-none-any.whl' or hashlib.sha256(original.read_bytes()).hexdigest() != 'ebd78a86102da0b71cf4ed0bb671ccda38099a251106151db09ae5790bb2cbfd':
    parser.error("upstream wheel name or SHA-256 differs from the pinned source")
args.output_dir.mkdir(parents=True, exist_ok=True)
output = args.output_dir / 'zeyrek-1.1.0.post20261226-py3-none-any.whl'
old='zeyrek-1.1.0.dist-info/'
new='zeyrek-1.1.0.post20261226.dist-info/'
with zipfile.ZipFile(original) as src:
    records={}
    for item in src.infolist():
        if item.is_dir() or item.filename==old+'RECORD':continue
        path=item.filename.replace(old,new,1) if item.filename.startswith(old) else item.filename
        records[path]=src.read(item)
meta=records[new+'METADATA'].decode('utf-8')
assert 'pip install --no-deps zeyrek' in meta
lines=meta.splitlines(keepends=True)
old_requirement=[line for line in lines if line.startswith('Requires-Dist: zeyrek-rs==1.1.0 ')]
assert len(old_requirement)==1
meta=''.join(line for line in lines if line not in old_requirement).replace('Version: 1.1.0\n','Version: 1.1.0.post20261226\n',1)
records[new+'METADATA']=meta.encode()
provenance={'upstream_url':'https://pypi.org/project/zeyrek/1.1.0/', 'repository':'https://github.com/obulat/zeyrek','commit':'d973c0044d90be8a3e918f4f703ef778ed8187ee','original_wheel':original.name,'original_sha256':hashlib.sha256(original.read_bytes()).hexdigest(),'derived_version':'1.1.0.post20261226','removed_metadata_requirement':old_requirement[0].strip(),'reason':'Upstream README explicitly documents Python-only operation with pip install --no-deps zeyrek. All upstream Python and resource bytes retained.'}
records[new+'SKILLPACK-PROVENANCE.json']=(json.dumps(provenance,indent=2,sort_keys=True)+'\n').encode()
record=io.StringIO(newline=''); writer=csv.writer(record,lineterminator='\n')
for path,data in sorted(records.items()):writer.writerow([path,'sha256='+base64.urlsafe_b64encode(hashlib.sha256(data).digest()).decode().rstrip('='),len(data)])
writer.writerow([new+'RECORD','','']);records[new+'RECORD']=record.getvalue().encode()
with zipfile.ZipFile(output,'w',compression=zipfile.ZIP_DEFLATED,compresslevel=9) as bundle:
    for path,data in sorted(records.items()):
        info=zipfile.ZipInfo(path,(1980,1,1,0,0,0));info.create_system=3;info.external_attr=0o100644<<16;info.compress_type=zipfile.ZIP_DEFLATED;bundle.writestr(info,data,compresslevel=9)
with zipfile.ZipFile(original) as upstream,zipfile.ZipFile(output) as derived:
    assert all(upstream.read(n)==derived.read(n) for n in upstream.namelist() if n.startswith('zeyrek/') and not n.endswith('/'))
actual = hashlib.sha256(output.read_bytes()).hexdigest()
if actual != '59f270376a7882a8818128f59ba617d88400c5cc88aaa6a289a9c226a970a616':
    raise ValueError(f"Derived wheel SHA-256 differs: {actual}")
print(output.name, actual)
