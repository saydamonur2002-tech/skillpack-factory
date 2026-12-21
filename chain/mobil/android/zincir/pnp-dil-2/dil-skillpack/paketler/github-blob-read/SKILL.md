---
name: github-blob-read
description: "Read one git blob from a GitHub repository by its SHA-1 id over the GitHub REST API. A recorded response can be given instead, for offline tests."
---

# github-blob-read

DENEY. Paket api.github.com'a HTTPS ile GET isteği atar. Anahtar taşımaz, okumaz. Ağ kapalı üretim ve doğrulama ortamı için girdi `recorded_response` (kayıtlı yanıt) alır; o zaman ağa çıkmaz ve kayıtlı yanıtı canlı yanıtın kurallarıyla denetler. Ayrıntı: SOURCE.md.

[Girdi şeması](schema/input.schema.json) ve [çıktı şeması](schema/output.schema.json). Yanıt en çok 200000 bayt UTF-8 metin; içerik blob kimliğine karşı SHA-1 ile doğrulanır. HTTP 3xx/4xx/5xx yanıtı `status` ile, `content_text: null` olarak döner. Canlı çağrıda ağ hatası veya kimlik uyuşmazlığı INTERNAL_ERROR (çıkış 3); kayıtlı yanıtta aynı tutarsızlık INVALID_INPUT (çıkış 2).

## Örnekler

Kayıtlı yanıtla, ağsız. `empty-blob` vektörü, çıkış kodu 0.

```sh
printf '%s' '{"blob_sha":"e69de29bb2d1d6434b8b29ae775ad8c2e48c5391","owner":"saydamonur2002-tech","recorded_response":{"body":"","status":200},"repo":"skillpack-factory"}' | python -B tool/main.py
echo "$?"
```

Canlı çağrı, ağ gerekir. `read` vektörüyle aynı sonucu verir.

```sh
printf '%s' '{"blob_sha":"27dc998f6cc3278cc7951fd07ed5ae7b6b440204","owner":"saydamonur2002-tech","repo":"skillpack-factory"}' | python -B tool/main.py
```

Eksik zorunlu alanlar. `INVALID_INPUT`, çıkış kodu 2.

```sh
printf '%s' '{}' | python -B tool/main.py
echo "$?"
```

## Kapsam kimlikleri

- `blob` — read
- `missing-blob` — missing-blob
- `empty-blob` — empty-blob

Kapsanmayan: canlı ağ yolu vektörlerle değil, ayrı gerçek koşu kanıtıyla sınanır.
