import io
import re
import xml.etree.ElementTree as ET


def _fields(value, keys):
    if not isinstance(value, dict) or set(value) != set(keys):
        raise ValueError("unexpected fields")


def _string(value, maximum, minimum=0):
    if not isinstance(value, str) or not minimum <= len(value) <= maximum:
        raise ValueError("invalid string")
    return value


def _whitespace(value):
    return value is None or all(char in " \t\r\n" for char in value)


def perform(request):
    _fields(request, ("xml",))
    xml = _string(request["xml"], 4096)
    if re.search(r"<!DOCTYPE|<!ENTITY", xml, flags=re.IGNORECASE):
        raise ValueError("forbidden XML declaration")
    try:
        parser = ET.iterparse(io.StringIO(xml), events=("start-ns", "end"))
        for event, _ in parser:
            if event == "start-ns":
                raise ValueError("namespaces are forbidden")
        root = parser.root
    except ET.ParseError as error:
        raise ValueError("invalid XML") from error
    if root.tag != "records" or root.attrib or not _whitespace(root.text):
        raise ValueError("invalid records root")
    result = []
    for record in root:
        if (record.tag != "record" or record.attrib or not _whitespace(record.text)
                or not _whitespace(record.tail)):
            raise ValueError("invalid record")
        fields = {}
        for field in record:
            if (re.fullmatch(r"[A-Za-z_][A-Za-z0-9_-]{0,63}", field.tag) is None
                    or field.tag in fields or field.attrib or len(field)
                    or not _whitespace(field.tail)):
                raise ValueError("invalid field")
            fields[field.tag] = field.text or ""
        result.append(fields)
    return {"records": result}
