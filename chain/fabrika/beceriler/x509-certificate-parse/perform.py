import base64
import binascii
import datetime
import hashlib
from asn1crypto.x509 import Certificate


def _decode(value, minimum, maximum):
    if not isinstance(value, str) or len(value) > 4 * ((maximum + 2) // 3):
        raise ValueError("invalid Base64")
    try:
        raw = base64.b64decode(value, validate=True)
    except (ValueError, binascii.Error) as error:
        raise ValueError("invalid Base64") from error
    if not minimum <= len(raw) <= maximum or base64.b64encode(raw).decode("ascii") != value:
        raise ValueError("noncanonical Base64 or invalid byte count")
    return raw


def _timestamp(value):
    if not isinstance(value, datetime.datetime) or value.utcoffset() is None:
        raise ValueError("invalid certificate timestamp")
    return value.astimezone(datetime.timezone.utc).isoformat(timespec="seconds").removesuffix("+00:00") + "Z"


def perform(request):
    if not isinstance(request, dict) or set(request) != {"der_base64"}:
        raise ValueError("unexpected fields")
    data = _decode(request["der_base64"], 0, 8192)
    try:
        certificate = Certificate.load(data, strict=True)
        if certificate.dump() != data:
            raise ValueError("noncanonical certificate")
        validity = certificate["tbs_certificate"]["validity"]
        return {"subject": certificate.subject.human_friendly,
                "issuer": certificate.issuer.human_friendly,
                "serial": str(certificate.serial_number),
                "not_before": _timestamp(validity["not_before"].native),
                "not_after": _timestamp(validity["not_after"].native),
                "sha256": hashlib.sha256(data).hexdigest()}
    except (ValueError, TypeError, AttributeError, KeyError, IndexError, OverflowError) as error:
        raise ValueError("invalid DER certificate") from error
