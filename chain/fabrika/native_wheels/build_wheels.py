"""Package the pinned locally compiled native OCR and RSA extensions."""
import argparse
import base64
import csv
import hashlib
import io
import json
from pathlib import Path
import subprocess
import zipfile

MIT = b'''MIT License

Copyright (c) 2026 Skillpack contributors

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
'''

SOURCES = {
    'openssl': ('c1eeb9406b6142148f267594197d853403d10208', 'https://github.com/openssl/openssl'),
    'leptonica': ('63aef18d98432b8582a1565e241f7bd2ee9cc8d9', 'https://github.com/DanBloomberg/leptonica'),
    'tesseract': ('3b7c70e34dea179549ed3e995872e2e019eb8477', 'https://github.com/tesseract-ocr/tesseract'),
    'tessdata_fast': ('65727574dfcd264acbb0c3e07860e4e9e9b22185', 'https://github.com/tesseract-ocr/tessdata_fast'),
}

def sha(data):
    return hashlib.sha256(data).hexdigest()


def source_bytes(root, project, filename):
    repo = root / 'sources' / project
    commit, _ = SOURCES[project]
    actual = subprocess.check_output(['git', '-C', str(repo), 'rev-parse', 'HEAD'], text=True).strip()
    if actual != commit:
        raise ValueError(f'Wrong {project} commit')
    data = (repo / filename).read_bytes()
    expected = subprocess.check_output(['git', '-C', str(repo), 'show', f'{commit}:{filename}'])
    if data != expected:
        raise ValueError(f'Changed upstream file {project}/{filename}')
    return data


def write_wheel(output, name, versions, expression, files, licenses, provenance):
    project = name.replace('-', '_')
    info = f'{project}-{versions}.dist-info/'
    files = dict(files)
    for label, data in sorted(licenses.items()):
        files[info + 'licenses/' + label] = data
    metadata = '\n'.join(['Metadata-Version: 2.4', f'Name: {name}', f'Version: {versions}',
                          'Summary: SkillPack pinned native offline engine', 'Author: Skillpack contributors',
                          'Requires-Python: >=3.12,<3.13', f'License-Expression: {expression}',
                          *(f'License-File: {label}' for label in sorted(licenses)), '', ''])
    files[info + 'METADATA'] = metadata.encode()
    files[info + 'WHEEL'] = b'Wheel-Version: 1.0\nGenerator: SkillPack native wheel recipe\nRoot-Is-Purelib: false\nTag: cp312-cp312-linux_x86_64\n'
    files[info + 'SOURCE-PROVENANCE.json'] = (json.dumps(provenance, sort_keys=True, indent=2) + '\n').encode()
    record = io.StringIO(newline='')
    writer = csv.writer(record, lineterminator='\n')
    for path, data in sorted(files.items()):
        digest = base64.urlsafe_b64encode(hashlib.sha256(data).digest()).decode().rstrip('=')
        writer.writerow([path, 'sha256=' + digest, len(data)])
    writer.writerow([info + 'RECORD', '', ''])
    files[info + 'RECORD'] = record.getvalue().encode()
    destination = output / f'{project}-{versions}-cp312-cp312-linux_x86_64.whl'
    with zipfile.ZipFile(destination, 'w', compression=zipfile.ZIP_DEFLATED, compresslevel=9) as archive:
        for path, data in sorted(files.items()):
            entry = zipfile.ZipInfo(path, (1980, 1, 1, 0, 0, 0))
            entry.create_system = 3
            entry.external_attr = 0o100644 << 16
            entry.compress_type = zipfile.ZIP_DEFLATED
            archive.writestr(entry, data, compresslevel=9)
    print(destination.name, sha(destination.read_bytes()))


def pinned_sources(*names):
    return {name: {'commit': SOURCES[name][0], 'repository': SOURCES[name][1]} for name in names}


def rsa(root, output):
    native = root / 'native/skillpack_rsa.cpython-312-x86_64-linux-gnu.so'
    binary = native.read_bytes()
    if str(root).encode('utf-8') in binary:
        raise ValueError('Native code contains a private build path')
    write_wheel(output, 'skillpack-rsa', '1.0.0', 'MIT AND Apache-2.0', {native.name: binary},
                {'LICENSE-MIT': MIT, 'LICENSE-OpenSSL': source_bytes(root, 'openssl', 'LICENSE.txt')},
                {'sources': pinned_sources('openssl'), 'wrapper_sha256': sha((root/'native/rsa_sign.c').read_bytes()),
                 'build': 'static libcrypto 3.5.4, no-shared no-tests no-module no-legacy no-zlib no-comp no-ssl3 no-seed, PIC, O1; EVP RSA SHA256 PKCS1 v1.5 only',
                 'source_date_epoch':1759235860, 'additional_dual_licensed_code':'OpenSSL source files with dual BSD/Apache headers selected under Apache-2.0; separate SEED code disabled.',
                 'native_sha256':sha(binary)})


def ocr(root, output):
    native = root / 'native/_native.cpython-312-x86_64-linux-gnu.so'
    binary = native.read_bytes()
    if str(root).encode('utf-8') in binary:
        raise ValueError('Native code contains a private build path')
    wrapper = b'''from pathlib import Path\nfrom . import _native\n\ndef recognize(language, pixels, width, height, psm):\n    if language not in ("eng", "tur"):\n        raise ValueError("invalid OCR language")\n    return _native.recognize(str(Path(__file__).with_name("tessdata")), language, pixels, width, height, psm)\n'''
    files = {'skillpack_tesseract/__init__.py':wrapper, 'skillpack_tesseract/'+native.name:binary}
    models = {}
    for language in ('eng', 'tur'):
        filename = language + '.traineddata'
        data = source_bytes(root, 'tessdata_fast', filename)
        files['skillpack_tesseract/tessdata/'+filename] = data
        models[filename]=sha(data)
    licenses = {'LICENSE-MIT':MIT, 'LICENSE-Tesseract':source_bytes(root,'tesseract','LICENSE'),
                'LICENSE-Leptonica':source_bytes(root,'leptonica','leptonica-license.txt'),
                'LICENSE-tessdata-fast':source_bytes(root,'tessdata_fast','LICENSE')}
    write_wheel(output, 'skillpack-tesseract', '1.0.0', 'MIT AND Apache-2.0 AND BSD-2-Clause', files, licenses,
                {'sources':pinned_sources('tesseract','leptonica','tessdata_fast'),'models':models,
                 'wrapper_sha256':sha((root/'native/ocr.cpp').read_bytes()), 'native_sha256':sha(binary),
                 'build':'Tesseract 5.5.1 LSTM-only static and Leptonica 1.85.0 static; disabled zlib/png/gif/jpeg/tiff/webp/openjpeg/archive/curl/OpenMP/ICU/graphics/training; explicit model directory, UTF8 word bounding boxes; private source paths mapped out'})


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('engine', choices=['rsa','ocr'])
    parser.add_argument('--root', type=Path, required=True)
    parser.add_argument('--output-dir', type=Path, required=True)
    args = parser.parse_args()
    args.output_dir.mkdir(parents=True, exist_ok=True)
    (rsa if args.engine=='rsa' else ocr)(args.root.resolve(),args.output_dir.resolve())

if __name__=='__main__':
    main()
