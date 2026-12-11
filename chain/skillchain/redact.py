"""Koşu kaydı ve raporda gizli veri maskeleme (F6, PAT-108).

İki katman:
1. Plan, gizli başlangıç girdilerini `"sensitive": true` ile işaretler. Bu değerlerin kendisi,
   özetleri ve onlardan türeyen istek/yanıt özetleri kayda yazılmaz (yürütücü yapar).
2. Son savunma: kayda veya rapora yazılan her metin, işaretli değerlerin tam eşleşmesine ve
   bilinen sır/kişisel veri desenlerine karşı taranır; eşleşen parça MASK ile değiştirilir.

Bu modül iş verisini değiştirmez; yalnız günlük ve rapor metnine uygulanır.
"""

import hashlib
import json
import re

MASK = "[MASKELENDİ]"

# Desenler bilerek dar tutuldu: SHA-256 özetleri, koşu kimlikleri ve zaman damgaları eşleşmemeli.
_EDGE_L = r"(?<![0-9A-Za-z])"
_EDGE_R = r"(?![0-9A-Za-z])"
PATTERNS = [
    ("api_token", re.compile(r"\b(?:sk|pk|rk)-[A-Za-z0-9_-]{16,}")),
    ("api_token", re.compile(r"\b(?:ghp|gho|ghs|ghu|ghr)_[A-Za-z0-9]{20,}")),
    ("api_token", re.compile(r"\bgithub_pat_[A-Za-z0-9_]{20,}")),
    ("api_token", re.compile(r"\bhf_[A-Za-z0-9]{20,}")),
    ("api_token", re.compile(r"\bxox[abprs]-[A-Za-z0-9-]{10,}")),
    ("api_token", re.compile(r"\bAKIA[0-9A-Z]{16}\b")),
    ("api_token", re.compile(r"(?i)\bbearer\s+[A-Za-z0-9._~+/=-]{8,}")),
    ("api_token", re.compile(r"(?i)\b(?:api[_-]?key|token|secret|password|parola|şifre)\s*[:=]\s*[^\s,;\"']{6,}")),
    ("email", re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}")),
    ("iban", re.compile(_EDGE_L + r"TR[0-9]{2}(?: ?[0-9A-Z]{4}){5} ?[0-9A-Z]{2}" + _EDGE_R)),
    ("phone", re.compile(_EDGE_L + r"(?:\+90|0)[ (]*5[0-9]{2}[ )]*[0-9]{3}[ -]?[0-9]{2}[ -]?[0-9]{2}" + _EDGE_R)),
    ("card", re.compile(_EDGE_L + r"[0-9]{4}(?:[ -]?[0-9]{4}){3}" + _EDGE_R)),
    ("tckn", re.compile(_EDGE_L + r"[1-9][0-9]{10}" + _EDGE_R)),
]


def _variants(secret):
    """Bir değerin metinde görünebileceği biçimler: kendisi ve JSON kaçışlı hali."""
    out = {secret}
    escaped = json.dumps(secret, ensure_ascii=False)[1:-1]
    out.add(escaped)
    out.add(json.dumps(secret)[1:-1])
    return {v for v in out if v}


def secret_values(plan, inputs):
    """Plan tarafından gizli işaretli girdilerin metin değerleri (en az 4 karakterlik olanlar)."""
    found = []
    for name, decl in plan.get("inputs", {}).items():
        if decl.get("sensitive") and name in inputs:
            value = inputs[name]
            text = value if isinstance(value, str) else json.dumps(value, ensure_ascii=False, sort_keys=True)
            if len(text) >= 4:
                found.append(text)
    return found


def scrub_text(text, secrets=()):
    for secret in sorted(secrets, key=len, reverse=True):
        for variant in sorted(_variants(secret), key=len, reverse=True):
            text = text.replace(variant, MASK)
    for _kind, pattern in PATTERNS:
        text = pattern.sub(MASK, text)
    return text


def scrub(value, secrets=()):
    """JSON değerindeki her metni (anahtarlar dahil) maskeler."""
    if isinstance(value, str):
        return scrub_text(value, secrets)
    if isinstance(value, list):
        return [scrub(v, secrets) for v in value]
    if isinstance(value, dict):
        return {scrub_text(k, secrets): scrub(v, secrets) for k, v in value.items()}
    return value


def find_leaks(text, secrets=()):
    """Metinde kalan sızıntıları listeler: gizli değer, onun SHA-256 özeti veya desen eşleşmesi."""
    leaks = []
    for secret in secrets:
        if any(v in text for v in _variants(secret)):
            leaks.append("secret_value")
        if hashlib.sha256(secret.encode("utf-8")).hexdigest() in text:
            leaks.append("secret_sha256")
    for kind, pattern in PATTERNS:
        if pattern.search(text):
            leaks.append(kind)
    return leaks
