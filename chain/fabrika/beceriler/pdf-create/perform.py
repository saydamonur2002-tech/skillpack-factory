import base64
from io import BytesIO
from pypdf import PdfWriter


def _fields(value, keys):
    if not isinstance(value, dict) or set(value) != set(keys):
        raise ValueError("unexpected fields")


def _integer(value, low, high):
    if (isinstance(value, bool) or not isinstance(value, (int, float))
            or not low <= value <= high or int(value) != value):
        raise ValueError("invalid integer")
    return int(value)


def perform(request):
    _fields(request, ("pages", "width", "height"))
    pages = _integer(request["pages"], 1, 10)
    width = _integer(request["width"], 1, 2000)
    height = _integer(request["height"], 1, 2000)
    writer = PdfWriter()
    for _ in range(pages):
        writer.add_blank_page(width, height)
    stream = BytesIO()
    writer.write(stream)
    return {"pdf_base64": base64.b64encode(stream.getvalue()).decode("ascii")}
