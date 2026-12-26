import email.parser
import email.policy
import re


def _fields(value, keys):
    if not isinstance(value, dict) or set(value) != set(keys):
        raise ValueError("unexpected fields")


def _string(value, maximum, minimum=0):
    if not isinstance(value, str) or not minimum <= len(value) <= maximum:
        raise ValueError("invalid string")
    return value


def perform(request):
    _fields(request, ("message",))
    message = _string(request["message"], 8192)
    if not message.isascii() or re.search(r"(?:\A|\n)\r?\n", message) is None:
        raise ValueError("invalid ASCII message")
    parsed = email.parser.Parser(policy=email.policy.default).parsestr(message)
    if (parsed.defects or parsed.is_multipart() or parsed.get_content_type() != "text/plain"
            or str(parsed.get("Content-Transfer-Encoding", "7bit")).lower() not in ("7bit", "8bit")):
        raise ValueError("unsupported message")
    if any(getattr(value, "defects", ()) for _, value in parsed.items()):
        raise ValueError("invalid header")
    body = parsed.get_payload()
    if not isinstance(body, str):
        raise ValueError("invalid payload")
    return {"subject": str(parsed.get("Subject", "")), "from": str(parsed.get("From", "")), "body": body}
