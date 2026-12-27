"""Convert explicitly encoded text bytes using the standard library."""


def perform(request):
    fields = {"data_hex", "source_encoding", "target_encoding", "newline"}
    if not isinstance(request, dict) or request.keys() != fields:
        raise ValueError("Invalid request fields")
    if not all(isinstance(value, str) for value in request.values()):
        raise ValueError("All fields must be strings")

    data_hex = request["data_hex"]
    source = request["source_encoding"]
    target = request["target_encoding"]
    newline = request["newline"]

    if (
        len(data_hex) > 8192
        or len(data_hex) % 2
        or any(char not in "0123456789abcdef" for char in data_hex)
    ):
        raise ValueError("Invalid hexadecimal data")

    encodings = {"utf-8", "utf-16-le", "utf-16-be", "latin-1", "cp1252"}
    if source not in encodings or target not in encodings:
        raise ValueError("Unsupported encoding")
    if newline not in {"preserve", "lf", "crlf"}:
        raise ValueError("Unsupported newline mode")

    try:
        decoded = bytes.fromhex(data_hex).decode(source, errors="strict")
        if newline != "preserve":
            decoded = decoded.replace("\r\n", "\n").replace("\r", "\n")
            if newline == "crlf":
                decoded = decoded.replace("\n", "\r\n")
        encoded = decoded.encode(target, errors="strict")
    except UnicodeError as exc:
        raise ValueError("Text conversion failed") from exc

    return {"data_hex": encoded.hex()}
