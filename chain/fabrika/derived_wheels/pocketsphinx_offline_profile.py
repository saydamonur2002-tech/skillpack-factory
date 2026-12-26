"""Rebuild exact PocketSphinx 5.0.4 wheel for file/PCM decoding, without microphone I/O.
Native decoder, English model and Python APIs are retained unchanged. The original mixed license
is preserved and each full license section is reproduced separately for the factory inventory.
"""
import base64,csv,hashlib,io,json,zipfile
from pathlib import Path
import argparse
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("original", type=Path, help="exact upstream wheel")
parser.add_argument("--output-dir", type=Path, required=True)
args = parser.parse_args()
original = args.original.resolve()
if original.name != 'pocketsphinx-5.0.4-cp312-cp312-manylinux_2_17_x86_64.manylinux2014_x86_64.whl' or hashlib.sha256(original.read_bytes()).hexdigest() != 'efd1ab4a14560764b4d635f4995994e6d94d6fa70a00f5e38d08418a90ea8547':
    parser.error("upstream wheel name or SHA-256 differs from the pinned source")
args.output_dir.mkdir(parents=True, exist_ok=True)
output = args.output_dir / 'pocketsphinx-5.0.4.post20261226-cp312-cp312-manylinux_2_17_x86_64.manylinux2014_x86_64.whl'
version = '5.0.4.post20261226'
old='pocketsphinx-5.0.4.dist-info/';new=f'pocketsphinx-{version}.dist-info/'
with zipfile.ZipFile(original) as src:
    records={n.replace(old,new,1) if n.startswith(old) else n:src.read(n) for n in src.namelist() if not n.endswith('/') and n!=old+'RECORD'}
meta=records[new+'METADATA'].decode();lines=meta.splitlines(keepends=True);requirement=[line for line in lines if line.strip()=='Requires-Dist: sounddevice'];assert len(requirement)==1
meta=''.join(line for line in lines if line not in requirement).replace('Version: 5.0.4\n',f'Version: {version}\n',1).replace('Name: pocketsphinx\n','Name: pocketsphinx\nLicense-Expression: BSD-2-Clause AND BSD-3-Clause AND MIT\n',1)
license=records[new+'licenses/LICENSE'];cuts=[b'WebRTC VAD code',b'Python WebRTC VAD code',b'JSON parser',b'Escaping code in JSON serialization'];positions=[0]+[license.index(x) for x in cuts]+[len(license)]
for label,start,end in zip(['CMU-BSD-2','WebRTC-BSD-3','WebRTC-Python-MIT','jsmn-MIT','json-builder-BSD-2'],positions,positions[1:]):
    name=f'LICENSE-{label}';records[new+'licenses/'+name]=license[start:end];meta=meta.replace('\nDescription-Content-Type:',f'\nLicense-File: {name}\nDescription-Content-Type:',1)
records[new+'licenses/LICENSE-acoustic-model']=records['pocketsphinx/model/en-us/en-us/README'];meta=meta.replace('\nDescription-Content-Type:','\nLicense-File: LICENSE-acoustic-model\nDescription-Content-Type:',1)
records[new+'METADATA']=meta.encode();records[new+'SKILLPACK-PROVENANCE.json']=(json.dumps({'upstream_url':'https://pypi.org/project/pocketsphinx/5.0.4/','original_wheel':original.name,'original_sha256':hashlib.sha256(original.read_bytes()).hexdigest(),'derived_version':version,'removed_metadata_requirement':requirement[0].strip(),'reason':'Offline Decoder does not import sounddevice; upstream LiveSpeech alone opens the microphone. Native decoder, data and Python code all unchanged. Original mixed license retained and complete component sections copied verbatim.'},sort_keys=True,indent=2)+'\n').encode()
record=io.StringIO(newline='');writer=csv.writer(record,lineterminator='\n')
for path,data in sorted(records.items()):writer.writerow([path,'sha256='+base64.urlsafe_b64encode(hashlib.sha256(data).digest()).decode().rstrip('='),len(data)])
writer.writerow([new+'RECORD','','']);records[new+'RECORD']=record.getvalue().encode()
with zipfile.ZipFile(output,'w',compression=zipfile.ZIP_DEFLATED,compresslevel=9) as bundle:
 for path,data in sorted(records.items()):
  info=zipfile.ZipInfo(path,(1980,1,1,0,0,0));info.create_system=3;info.external_attr=0o100644<<16;info.compress_type=zipfile.ZIP_DEFLATED;bundle.writestr(info,data,compresslevel=9)
with zipfile.ZipFile(original) as upstream,zipfile.ZipFile(output) as derived:
 assert all(upstream.read(n)==derived.read(n) for n in upstream.namelist() if n.startswith('pocketsphinx/') and not n.endswith('/'))
actual = hashlib.sha256(output.read_bytes()).hexdigest()
if actual != '984dc713b31d37a7280adedcd7b5728ce3ca99c6be54885480a6e5ba9404e90f':
    raise ValueError(f"Derived wheel SHA-256 differs: {actual}")
print(output.name, actual)
