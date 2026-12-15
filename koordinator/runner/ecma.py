"""JSON Schema `pattern` anahtarının ECMA-262 anlamı (§5.1 Draft 2020-12 → ECMA-262).

Runner ve fabrika aynı çeviriyi kullanır. Desteklenen alt küme: `$` yalnız dizenin sonunda,
`\\d` ASCII. ECMA ile Python'un farklı yorumladığı `.`, `\\s`, `\\S`, `\\b`, `\\B` desteklenmez;
fabrika bunları içeren şemayı reddeder (desteklenmeyen_oge).
"""
import re

import jsonschema
from jsonschema.exceptions import ValidationError



def desteklenmeyen_oge(desen):
    """Desteklenmeyen öge varsa ilkini, yoksa None döner (karakter sınıfı içi `.` serbest)."""
    i, sinif = 0, False
    while i < len(desen):
        c = desen[i]
        if c == "\\":
            if not sinif and desen[i + 1:i + 2] in ("s", "S", "b", "B"):
                return desen[i:i + 2]
            i += 2
            continue
        if c == "[":
            sinif = True
        elif c == "]":
            sinif = False
        elif c == "." and not sinif:
            return "."
        i += 1
    return None


def derle(desen):
    parca, i, sinif = [], 0, False
    while i < len(desen):
        c = desen[i]
        if c == "\\":
            parca.append(desen[i:i + 2])
            i += 2
            continue
        if c == "[":
            sinif = True
        elif c == "]":
            sinif = False
        elif c == "$" and not sinif:
            c = r"\Z"
        parca.append(c)
        i += 1
    return re.compile("".join(parca), re.ASCII)


def _pattern(dogrulayici, desen, deger, sema):
    if dogrulayici.is_type(deger, "string") and not derle(desen).search(deger):
        yield ValidationError(f"{deger!r} does not match {desen!r}")


EcmaDogrulayici = jsonschema.validators.extend(jsonschema.Draft202012Validator, {"pattern": _pattern})
