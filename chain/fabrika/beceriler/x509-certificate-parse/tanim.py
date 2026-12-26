"""KUDÜS test tanımı. Beklentiler üretim kodundan bağımsız belirlenmiştir."""

AD = 'x509-certificate-parse'

SURUM = '0.1.0'

GOMULU = []

DOGRULUK = 'sozlesme'

ACIKLAMA = 'X509 certificate parse.'

GOVDE = ('# x509-certificate-parse 0.1.0\n'
 'Original wrapper using pinned asn1crypto 1.5.1 MIT (locks.json). Input exactly {"der_base64":string} '
 'RFC4648 canonical standard padded Base64, <=8192 decoded bytes, no whitespace. Parse a single X.509 DER '
 'certificate with asn1crypto.x509.Certificate.load(data, strict=True), require certificate.dump()==data. '
 'Extract subject.human_friendly, issuer.human_friendly, serial_number decimal string, '
 'not_valid_before/not_valid_after from '
 'certificate["tbs_certificate"]["validity"]["not_before"/"not_after"].native as UTC ISO second precision '
 '"YYYY-MM-DDTHH:MM:SSZ"; fingerprint SHA-256 lowercase hex of supplied DER. Return '
 '{"subject":string,"issuer":string,"serial":string,"not_before":string,"not_after":string,"sha256":string}. '
 'Parse/DER/time errors ValueError. No certificate trust or signature validation. KUDÜS may generate a '
 'synthetic certificate fixture using OpenSSL in scratch, never bundle private keys, then direct upstream '
 'parser oracle.')

GIRDI_SEMASI = {'type': 'object',
 'required': ['der_base64'],
 'additionalProperties': False,
 'properties': {'der_base64': {'type': 'string',
                               'minLength': 0,
                               'maxLength': 10924,
                               'pattern': '^(?:[A-Za-z0-9+/]{4})*(?:[A-Za-z0-9+/]{2}==|[A-Za-z0-9+/]{3}=)?$'}}}

SONUC_SEMASI = {'type': 'object',
 'required': ['subject', 'issuer', 'serial', 'not_before', 'not_after', 'sha256'],
 'additionalProperties': False,
 'properties': {'subject': {'type': 'string'},
                'issuer': {'type': 'string'},
                'serial': {'type': 'string', 'pattern': '^-?[0-9]+$'},
                'not_before': {'type': 'string',
                               'pattern': '^[0-9]{4}-[0-9]{2}-[0-9]{2}T[0-9]{2}:[0-9]{2}:[0-9]{2}Z$'},
                'not_after': {'type': 'string',
                              'pattern': '^[0-9]{4}-[0-9]{2}-[0-9]{2}T[0-9]{2}:[0-9]{2}:[0-9]{2}Z$'},
                'sha256': {'type': 'string', 'pattern': '^[0-9a-f]{64}$'}}}

BOLUMLER = ['operation']

SINIRLAR = ['limits']

UCLAR = ['edges']

KAPSAM = {'operation': 'Temel işlev sınıfı ve başarı sonucu.',
 'limits': 'Sözleşmedeki sayı, uzunluk, tip, dizilim ve alan sınırları.',
 'edges': 'Özel durumlar ve bağımsız beklenen sonuç.'}

ORNEK_GECERLI = 'self-synthetic'

ORNEK_GECERSIZ = 'empty'

OGRETI = ('Direct pinned asn1crypto 1.5.1 oracle, separate deterministic synthetic public DER certificates assembled '
 'with ephemeral signing keys in process only. No private key material is retained. Signature modification '
 'tests parser-only contract.')

KAYNAK = ('Özgün Python standart kitaplığı, SP03 sözleşmesi. Direct pinned asn1crypto 1.5.1 oracle, separate '
 'deterministic synthetic public DER certificates assembled with ephemeral signing keys in process only. No '
 'private key material is retained. Signature modification tests parser-only contract. Beklenen vektörler '
 'üretim koduna başvurulmadan sabitlendi.')

BEKLENEN_MD = ('# Önceden belirlenmiş beklenen sonuçlar\n'
 '\n'
 'Özgün Python standart kitaplığı, SP03 sözleşmesi. Direct pinned asn1crypto 1.5.1 oracle, separate '
 'deterministic synthetic public DER certificates assembled with ephemeral signing keys in process only. No '
 'private key material is retained. Signature modification tests parser-only contract. Beklenen vektörler '
 'üretim koduna başvurulmadan sabitlendi.\n'
 '\n'
 '## self-synthetic\n'
 '\n'
 'Direct pinned asn1crypto DER parsing of invented Ed25519 certificate.\n'
 '\n'
 'Beklenen: {"subject":"Common Name: SYNTHETIC Demo Certificate, Organization: SYNTHETIC TEST '
 'ONLY","issuer":"Common Name: SYNTHETIC Demo Certificate, Organization: SYNTHETIC TEST '
 'ONLY","serial":"42","not_before":"2024-01-01T00:00:00Z","not_after":"2025-01-01T00:00:00Z","sha256":"4aff81f920d1c729cb8e8fc70620e8ba3c88d89261ee7359f620394bf8d5e5fb"}\n'
 '\n'
 '## utc-bounds\n'
 '\n'
 '1950-2049 UTCTime boundary years and positive serial 1.\n'
 '\n'
 'Beklenen: {"subject":"Common Name: SYNTHETIC Leaf","issuer":"Common Name: SYNTHETIC '
 'Issuer","serial":"1","not_before":"1950-01-01T00:00:00Z","not_after":"2049-12-31T23:59:59Z","sha256":"a266e881821526759c62dab5fbebfe79e3599ff786501813e4b9e94d2aa3fc51"}\n'
 '\n'
 '## generalized-time\n'
 '\n'
 'GeneralizedTime 2050+, 80-bit serial decimal, extension accepted.\n'
 '\n'
 'Beklenen: {"subject":"Common Name: SYNTHETIC Future","issuer":"Common Name: SYNTHETIC '
 'Issuer","serial":"1208925819614629174706299","not_before":"2050-01-01T01:02:03Z","not_after":"2099-12-31T23:59:59Z","sha256":"462571e2a376109b580b47aa18736abe9c413266719fa191c7f1e410f0d5f16b"}\n'
 '\n'
 '## signature-tamper\n'
 '\n'
 'The contract extracts fields/fingerprint and does not verify certificate signatures.\n'
 '\n'
 'Beklenen: {"subject":"Common Name: SYNTHETIC Demo Certificate, Organization: SYNTHETIC TEST '
 'ONLY","issuer":"Common Name: SYNTHETIC Demo Certificate, Organization: SYNTHETIC TEST '
 'ONLY","serial":"42","not_before":"2024-01-01T00:00:00Z","not_after":"2025-01-01T00:00:00Z","sha256":"3a5e16bd058611cdad56df66890c01bf06653f13b435d1b3be2d3abaebb13df2"}\n'
 '\n'
 '## empty\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## oversize\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## truncated\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## trailing-byte\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## concatenated\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## random-data\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## noncanonical-padding\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## whitespace\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## invalid-alphabet\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## type\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## missing-der_base64\n'
 '\n'
 'Zorunlu alan eksik.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## extra\n'
 '\n'
 'Fazla alan.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n')

VEKTORLER = [{'id': 'self-synthetic',
  'case': 'typical',
  'covers': ['operation'],
  'input': {'der_base64': 'MIIBMjCB5aADAgECAgEqMAUGAytlcDBDMRwwGgYDVQQKDBNTWU5USEVUSUMgVEVTVCBPTkxZMSMwIQYDVQQDDBpTWU5USEVUSUMgRGVtbyBDZXJ0aWZpY2F0ZTAeFw0yNDAxMDEwMDAwMDBaFw0yNTAxMDEwMDAwMDBaMEMxHDAaBgNVBAoME1NZTlRIRVRJQyBURVNUIE9OTFkxIzAhBgNVBAMMGlNZTlRIRVRJQyBEZW1vIENlcnRpZmljYXRlMCowBQYDK2VwAyEAiojj3XQJ8ZX9UtstPLpdcspnCb8dlBIb83SIAbQPb1wwBQYDK2VwA0EAAvFIHcncumX7AFcm3Ltg/ve+DZzYTuPXlAgRSgduojql5S4BrnxExu74ql0QQsnl8nri/UfRFyCExz18ZK0FAg=='},
  'expected': {'subject': 'Common Name: SYNTHETIC Demo Certificate, Organization: SYNTHETIC TEST ONLY',
               'issuer': 'Common Name: SYNTHETIC Demo Certificate, Organization: SYNTHETIC TEST ONLY',
               'serial': '42',
               'not_before': '2024-01-01T00:00:00Z',
               'not_after': '2025-01-01T00:00:00Z',
               'sha256': '4aff81f920d1c729cb8e8fc70620e8ba3c88d89261ee7359f620394bf8d5e5fb'},
  'oracle': 'self-synthetic'},
 {'id': 'utc-bounds',
  'case': 'boundary',
  'covers': ['limits'],
  'input': {'der_base64': 'MIHgMIGToAMCAQICAQEwBQYDK2VwMBsxGTAXBgNVBAMMEFNZTlRIRVRJQyBJc3N1ZXIwHhcNNTAwMTAxMDAwMDAwWhcNNDkxMjMxMjM1OTU5WjAZMRcwFQYDVQQDDA5TWU5USEVUSUMgTGVhZjAqMAUGAytlcAMhAIE5dw6ofRdfVqNUZsNMfszLjYqRtO43ol32D1uPybOUMAUGAytlcANBAD/yIYVK1vnC3aeFlU/F9BW93WO6LzeAsTbu+y+AWpXF5BQsuzmTxS5bLuplHMeCREsbcmi2BbxM0gkObrsyJA0='},
  'expected': {'subject': 'Common Name: SYNTHETIC Leaf',
               'issuer': 'Common Name: SYNTHETIC Issuer',
               'serial': '1',
               'not_before': '1950-01-01T00:00:00Z',
               'not_after': '2049-12-31T23:59:59Z',
               'sha256': 'a266e881821526759c62dab5fbebfe79e3599ff786501813e4b9e94d2aa3fc51'},
  'oracle': 'utc-bounds'},
 {'id': 'generalized-time',
  'case': 'boundary',
  'covers': ['limits'],
  'input': {'der_base64': 'MIIBBTCBuKADAgECAgsBAAAAAAAAAAAAezAFBgMrZXAwGzEZMBcGA1UEAwwQU1lOVEhFVElDIElzc3VlcjAiGA8yMDUwMDEwMTAxMDIwM1oYDzIwOTkxMjMxMjM1OTU5WjAbMRkwFwYDVQQDDBBTWU5USEVUSUMgRnV0dXJlMCowBQYDK2VwAyEA7UkoxijRwsbq6QM4kFmVYSlZJzpcY/k2NsFGFKyHN9GjEzARMA8GA1UdEwEB/wQFMAMBAf8wBQYDK2VwA0EAxgXRmd8FaPmODzTVuAOgr5bPiT1+79LfEwbA+1ZsDP4e3+pS37w3X5x+/M+HI6VAcgzqN4h0JOFvRAsE4I3lBA=='},
  'expected': {'subject': 'Common Name: SYNTHETIC Future',
               'issuer': 'Common Name: SYNTHETIC Issuer',
               'serial': '1208925819614629174706299',
               'not_before': '2050-01-01T01:02:03Z',
               'not_after': '2099-12-31T23:59:59Z',
               'sha256': '462571e2a376109b580b47aa18736abe9c413266719fa191c7f1e410f0d5f16b'},
  'oracle': 'generalized-time'},
 {'id': 'signature-tamper',
  'case': 'edge',
  'covers': ['edges'],
  'input': {'der_base64': 'MIIBMjCB5aADAgECAgEqMAUGAytlcDBDMRwwGgYDVQQKDBNTWU5USEVUSUMgVEVTVCBPTkxZMSMwIQYDVQQDDBpTWU5USEVUSUMgRGVtbyBDZXJ0aWZpY2F0ZTAeFw0yNDAxMDEwMDAwMDBaFw0yNTAxMDEwMDAwMDBaMEMxHDAaBgNVBAoME1NZTlRIRVRJQyBURVNUIE9OTFkxIzAhBgNVBAMMGlNZTlRIRVRJQyBEZW1vIENlcnRpZmljYXRlMCowBQYDK2VwAyEAiojj3XQJ8ZX9UtstPLpdcspnCb8dlBIb83SIAbQPb1wwBQYDK2VwA0EAAvFIHcncumX7AFcm3Ltg/ve+DZzYTuPXlAgRSgduojql5S4BrnxExu74ql0QQsnl8nri/UfRFyCExz18ZK0FAw=='},
  'expected': {'subject': 'Common Name: SYNTHETIC Demo Certificate, Organization: SYNTHETIC TEST ONLY',
               'issuer': 'Common Name: SYNTHETIC Demo Certificate, Organization: SYNTHETIC TEST ONLY',
               'serial': '42',
               'not_before': '2024-01-01T00:00:00Z',
               'not_after': '2025-01-01T00:00:00Z',
               'sha256': '3a5e16bd058611cdad56df66890c01bf06653f13b435d1b3be2d3abaebb13df2'},
  'oracle': 'signature-tamper'},
 {'id': 'empty', 'case': 'invalid', 'covers': ['limits'], 'input': {'der_base64': ''}, 'oracle': 'sozlesme'},
 {'id': 'oversize',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'der_base64': 'WFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhYWFhY'},
  'oracle': 'sozlesme'},
 {'id': 'truncated',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'der_base64': 'MIIBMjCB5aADAgECAgEqMAUGAytlcDBDMRwwGgYDVQQKDBNTWU5USEVUSUMgVEVTVCBPTkxZMSMwIQYDVQQDDBpTWU5USEVUSUMgRGVtbyBDZXJ0aWZpY2F0ZTAeFw0yNDAxMDEwMDAwMDBaFw0yNTAxMDEwMDAwMDBaMEMxHDAaBgNVBAoME1NZTlRIRVRJQyBURVNUIE9OTFkxIzAhBgNVBAMMGlNZTlRIRVRJQyBEZW1vIENlcnRpZmljYXRlMCowBQYDK2VwAyEAiojj3XQJ8ZX9UtstPLpdcspnCb8dlBIb83SIAbQPb1wwBQYDK2VwA0EAAvFIHcncumX7AFcm3Ltg/ve+DZzYTuPXlAgRSgduojql5S4BrnxExu74ql0QQsnl8nri/UfRFyCExz18ZK0F'},
  'oracle': 'sozlesme'},
 {'id': 'trailing-byte',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'der_base64': 'MIIBMjCB5aADAgECAgEqMAUGAytlcDBDMRwwGgYDVQQKDBNTWU5USEVUSUMgVEVTVCBPTkxZMSMwIQYDVQQDDBpTWU5USEVUSUMgRGVtbyBDZXJ0aWZpY2F0ZTAeFw0yNDAxMDEwMDAwMDBaFw0yNTAxMDEwMDAwMDBaMEMxHDAaBgNVBAoME1NZTlRIRVRJQyBURVNUIE9OTFkxIzAhBgNVBAMMGlNZTlRIRVRJQyBEZW1vIENlcnRpZmljYXRlMCowBQYDK2VwAyEAiojj3XQJ8ZX9UtstPLpdcspnCb8dlBIb83SIAbQPb1wwBQYDK2VwA0EAAvFIHcncumX7AFcm3Ltg/ve+DZzYTuPXlAgRSgduojql5S4BrnxExu74ql0QQsnl8nri/UfRFyCExz18ZK0FAgA='},
  'oracle': 'sozlesme'},
 {'id': 'concatenated',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'der_base64': 'MIIBMjCB5aADAgECAgEqMAUGAytlcDBDMRwwGgYDVQQKDBNTWU5USEVUSUMgVEVTVCBPTkxZMSMwIQYDVQQDDBpTWU5USEVUSUMgRGVtbyBDZXJ0aWZpY2F0ZTAeFw0yNDAxMDEwMDAwMDBaFw0yNTAxMDEwMDAwMDBaMEMxHDAaBgNVBAoME1NZTlRIRVRJQyBURVNUIE9OTFkxIzAhBgNVBAMMGlNZTlRIRVRJQyBEZW1vIENlcnRpZmljYXRlMCowBQYDK2VwAyEAiojj3XQJ8ZX9UtstPLpdcspnCb8dlBIb83SIAbQPb1wwBQYDK2VwA0EAAvFIHcncumX7AFcm3Ltg/ve+DZzYTuPXlAgRSgduojql5S4BrnxExu74ql0QQsnl8nri/UfRFyCExz18ZK0FAjCB4DCBk6ADAgECAgEBMAUGAytlcDAbMRkwFwYDVQQDDBBTWU5USEVUSUMgSXNzdWVyMB4XDTUwMDEwMTAwMDAwMFoXDTQ5MTIzMTIzNTk1OVowGTEXMBUGA1UEAwwOU1lOVEhFVElDIExlYWYwKjAFBgMrZXADIQCBOXcOqH0XX1ajVGbDTH7My42KkbTuN6Jd9g9bj8mzlDAFBgMrZXADQQA/8iGFStb5wt2nhZVPxfQVvd1jui83gLE27vsvgFqVxeQULLs5k8UuWy7qZRzHgkRLG3JotgW8TNIJDm67MiQN'},
  'oracle': 'sozlesme'},
 {'id': 'random-data',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'der_base64': 'U1lOVEhFVElDIE5PTi1DRVJUSUZJQ0FURQ=='},
  'oracle': 'sozlesme'},
 {'id': 'noncanonical-padding',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'der_base64': 'AB=='},
  'oracle': 'sozlesme'},
 {'id': 'whitespace',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'der_base64': 'MIIBMjCB5aADAgECAgEqMAUGAytlcDBDMRwwGgYDVQQKDBNTWU5USEVUSUMgVEVTVCBPTkxZMSMwIQYDVQQDDBpTWU5USEVUSUMgRGVtbyBDZXJ0aWZpY2F0ZTAeFw0yNDAxMDEwMDAwMDBaFw0yNTAxMDEwMDAwMDBaMEMxHDAaBgNVBAoME1NZTlRIRVRJQyBURVNUIE9OTFkxIzAhBgNVBAMMGlNZTlRIRVRJQyBEZW1vIENlcnRpZmljYXRlMCowBQYDK2VwAyEAiojj3XQJ8ZX9UtstPLpdcspnCb8dlBIb83SIAbQPb1wwBQYDK2VwA0EAAvFIHcncumX7AFcm3Ltg/ve+DZzYTuPXlAgRSgduojql5S4BrnxExu74ql0QQsnl8nri/UfRFyCExz18ZK0FAg==\n'},
  'oracle': 'sozlesme'},
 {'id': 'invalid-alphabet',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'der_base64': '!!!!'},
  'oracle': 'sozlesme'},
 {'id': 'type', 'case': 'invalid', 'covers': ['limits'], 'input': {'der_base64': 1}, 'oracle': 'sozlesme'},
 {'id': 'missing-der_base64', 'case': 'invalid', 'covers': ['limits'], 'input': {}, 'oracle': 'sozlesme'},
 {'id': 'extra',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'der_base64': 'MIIBMjCB5aADAgECAgEqMAUGAytlcDBDMRwwGgYDVQQKDBNTWU5USEVUSUMgVEVTVCBPTkxZMSMwIQYDVQQDDBpTWU5USEVUSUMgRGVtbyBDZXJ0aWZpY2F0ZTAeFw0yNDAxMDEwMDAwMDBaFw0yNTAxMDEwMDAwMDBaMEMxHDAaBgNVBAoME1NZTlRIRVRJQyBURVNUIE9OTFkxIzAhBgNVBAMMGlNZTlRIRVRJQyBEZW1vIENlcnRpZmljYXRlMCowBQYDK2VwAyEAiojj3XQJ8ZX9UtstPLpdcspnCb8dlBIb83SIAbQPb1wwBQYDK2VwA0EAAvFIHcncumX7AFcm3Ltg/ve+DZzYTuPXlAgRSgduojql5S4BrnxExu74ql0QQsnl8nri/UfRFyCExz18ZK0FAg==',
            'extra': 1},
  'oracle': 'sozlesme'}]

KAPSANMAYAN = 'İlan edilen kapsam dışında ek işlev yok.'

EK_BAGIMLILIK = [{'ad': 'asn1crypto',
  'surum': '1.5.1',
  'dagitim': 'asn1crypto-1.5.1-py2.py3-none-any.whl',
  'sha256': 'db4e40728b728508912cbb3d44f19ce188f218e9eba635821bb4b68564f8fd67',
  'spdx': 'MIT',
  'effective_spdx': ['MIT'],
  'declared_expression': 'MIT',
  'hak_sahibi': 'wbond',
  'lisans_dosyalari': ['asn1crypto-1.5.1-0-LICENSE']}]
