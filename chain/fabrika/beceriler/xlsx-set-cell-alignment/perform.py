def perform(request):
    from openpyxl.cell.cell import MergedCell
    from openpyxl.styles import Alignment
    kitap, ham = xlsx_ac(request["xlsx_base64"])
    sayfa = xlsx_sayfa(kitap, request["sheet"])
    c1, r1, c2, r2 = xlsx_aralik(request["range"])
    for satir in sayfa.iter_rows(min_row=r1, max_row=r2, min_col=c1, max_col=c2):
        for hucre in satir:
            if isinstance(hucre, MergedCell):   # birleşik hücrenin biçimi çapa hücresindedir
                continue
            eski = hucre.alignment
            hucre.alignment = Alignment(
                horizontal=request.get("horizontal", eski.horizontal), vertical=request.get("vertical", eski.vertical),
                wrap_text=request.get("wrap_text", eski.wrap_text), text_rotation=eski.text_rotation,
                shrink_to_fit=eski.shrink_to_fit, indent=eski.indent, relativeIndent=eski.relativeIndent,
                justifyLastLine=eski.justifyLastLine, readingOrder=eski.readingOrder)
    return {"xlsx_base64": xlsx_kaydet(kitap, ham)}
