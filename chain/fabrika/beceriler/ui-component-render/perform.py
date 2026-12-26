import html
import re


def _fields(value, keys):
    if not isinstance(value, dict) or set(value) != set(keys):
        raise ValueError("unexpected fields")


def _string(value, maximum, minimum=0):
    if not isinstance(value, str) or not minimum <= len(value) <= maximum:
        raise ValueError("invalid string")
    return value


def perform(request):
    _fields(request, ("type", "label", "id"))
    kind = request["type"]
    label = html.escape(_string(request["label"], 256), quote=True)
    identity = _string(request["id"], 32, 1)
    if re.fullmatch(r"[A-Za-z_][A-Za-z0-9_-]{0,31}", identity) is None:
        raise ValueError("invalid component id")
    if kind == "button":
        output = f'<button id="{identity}">{label}</button>'
    elif kind == "label":
        output = f'<label for="{identity}">{label}</label>'
    elif kind == "input":
        output = f'<input id="{identity}" aria-label="{label}"/>'
    else:
        raise ValueError("invalid component type")
    return {"html": output}
