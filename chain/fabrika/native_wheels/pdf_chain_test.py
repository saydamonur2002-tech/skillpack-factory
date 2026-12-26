"""End-to-end PDF signature preparation, signing and verification in the real Runner.

The test creates a disposable RSA key at runtime. No production key is read or saved.
"""
import base64
import datetime
import hashlib
import json
import re
import subprocess
import sys
import tempfile
from pathlib import Path

CHAIN = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(CHAIN))
from skillchain.runner import Catalog, Environment, Runner
from skillchain.sozlesme import jcs


def encode(data):
    return base64.b64encode(data).decode('ascii')


def unsigned_pdf():
    objects = [
        b'<< /Type /Catalog /Pages 2 0 R >>',
        b'<< /Type /Pages /Kids [3 0 R] /Count 1 >>',
        b'<< /Type /Page /Parent 2 0 R /MediaBox [0 0 200 200] /Resources << >> >>',
    ]
    data = bytearray(b'%PDF-1.4\n')
    offsets = []
    for index, obj in enumerate(objects, 1):
        offsets.append(len(data))
        data.extend(f'{index} 0 obj\n'.encode() + obj + b'\nendobj\n')
    xref = len(data)
    data.extend(b'xref\n0 4\n0000000000 65535 f \n')
    for offset in offsets:
        data.extend(f'{offset:010d} 00000 n \n'.encode())
    data.extend(f'trailer\n<< /Size 4 /Root 1 0 R >>\nstartxref\n{xref}\n%%EOF\n'.encode())
    return bytes(data)


def call(runner, catalog, name, version, request):
    archive = catalog / f'{name}-{version}.zip'
    digest = hashlib.sha256(archive.read_bytes()).hexdigest()
    code, response = runner.call(name, version, digest, jcs(request))
    result = json.loads(response)
    if code != 0 or result.get('ok') is not True:
        raise AssertionError(f'{name}: {code}, {result.get("error")}')
    return result['result']


def verify_openssl(pdf, directory):
    match = re.search(rb'/ByteRange\s*\[\s*0\s+(\d+)\s+(\d+)\s+(\d+)\s*\]', pdf)
    assert match
    start, end, remain = (int(value) for value in match.groups())
    assert end + remain == len(pdf) and pdf[start:start+1] == b'<' and pdf[end-1:end] == b'>'
    padded = bytes.fromhex(pdf[start+1:end-1].decode('ascii'))
    assert padded[0] == 0x30
    count = padded[1] & 0x7f
    if padded[1] & 0x80:
        assert 1 <= count <= 4
        length = 2 + count + int.from_bytes(padded[2:2+count], 'big')
    else:
        length = 2 + padded[1]
    assert length <= len(padded) and not any(padded[length:])
    signature = directory / 'signature.der'
    content = directory / 'signed-content.bin'
    signature.write_bytes(padded[:length])
    content.write_bytes(pdf[:start] + pdf[end:])
    subprocess.run(['openssl', 'cms', '-verify', '-binary', '-inform', 'DER', '-in', str(signature),
                    '-content', str(content), '-noverify', '-out', str(directory/'verified.bin')],
                   capture_output=True, check=True)
    assert (directory/'verified.bin').read_bytes() == content.read_bytes()


def main():
    catalog = CHAIN / 'catalog'
    with tempfile.TemporaryDirectory(prefix='skillpack-synthetic-pdf-signing-') as tmp:
        directory = Path(tmp)
        pem, key, cert = (directory/'ephemeral.pem', directory/'ephemeral.der', directory/'certificate.der')
        subprocess.run(['openssl', 'req', '-new', '-x509', '-newkey', 'rsa:2048', '-nodes',
                        '-subj', '/CN=SkillPack disposable signing test', '-keyout', str(pem),
                        '-outform', 'DER', '-out', str(cert), '-days', '2'], capture_output=True, check=True)
        subprocess.run(['openssl', 'pkcs8', '-topk8', '-nocrypt', '-in', str(pem), '-outform', 'DER',
                        '-out', str(key)], capture_output=True, check=True)
        reference = datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')
        with Runner(Catalog(catalog), Environment(sys.executable)) as runner:
            prepared = call(runner, catalog, 'pdf-signature-prepare', '0.1.0',
                            {'pdf_base64': encode(unsigned_pdf()), 'reference_time': reference})
            signed = call(runner, catalog, 'pdf-private-key-sign', '0.1.0',
                          {'pdf_base64': prepared['pdf_base64'], 'certificate_base64': encode(cert.read_bytes()),
                           'pkcs8_der_base64': encode(key.read_bytes()), 'reference_time': reference})
            request = {'pdf_base64': signed['pdf_base64'], 'trusted_certificate_base64': encode(cert.read_bytes()),
                       'reference_time': reference}
            assert call(runner, catalog, 'pdf-signature-verify', '0.1.1', request) == {'valid': True, 'reason': 'valid'}
            pdf = base64.b64decode(signed['pdf_base64'])
            verify_openssl(pdf, directory)
            altered = bytearray(pdf)
            altered[7] = ord('7') if altered[7] != ord('7') else ord('4')
            request['pdf_base64'] = encode(altered)
            assert call(runner, catalog, 'pdf-signature-verify', '0.1.1', request) == {'valid': False, 'reason': 'document_digest'}
    print('PDF signature chain: preparation, private signing, verification, independent OpenSSL CMS and tamper rejection PASS')


if __name__ == '__main__':
    main()
