import base64 as _jpd_base64
import binascii as _jpd_binascii

_JPD_UZUNLUKSUZ = {0x01} | set(range(0xD0, 0xD8))
_JPD_GECERLI_SOF = {0xC0, 0xC1, 0xC2}
_JPD_GECERSIZ_SOF = {0xC3, 0xC5, 0xC6, 0xC7, 0xC9, 0xCA, 0xCB, 0xCD, 0xCE, 0xCF}


def _jpd_b64_coz(metin):
    """Kanonik standart Base64 (RFC 4648 §4, dolgulu, boşluksuz); değilse ValueError."""
    if not isinstance(metin, str):
        raise ValueError("base64 metin degil")
    try:
        veri = _jpd_base64.b64decode(metin, validate=True)
    except (_jpd_binascii.Error, ValueError):
        raise ValueError("gecersiz base64") from None
    if _jpd_base64.b64encode(veri).decode("ascii") != metin:
        raise ValueError("kanonik olmayan base64")
    return veri


def _jpd_sof(veri):
    """(genişlik, yükseklik, bileşen sayısı); JPEG sözleşmedeki okuma kuralına uymazsa ValueError."""
    if len(veri) < 4 or veri[:2] != b"\xff\xd8" or veri[-2:] != b"\xff\xd9":
        raise ValueError("SOI ya da EOI yok")
    yer = 2
    while True:
        if yer + 2 > len(veri):
            raise ValueError("SOF'tan once dosya sonu")
        if veri[yer] != 0xFF or veri[yer + 1] in (0x00, 0xFF):
            raise ValueError("gecersiz isaretci")
        isaret = veri[yer + 1]
        if isaret in _JPD_UZUNLUKSUZ:
            yer += 2
            continue
        if isaret in (0xDA, 0xD9):
            raise ValueError("SOF'tan once SOS ya da EOI")
        if isaret in _JPD_GECERSIZ_SOF:
            raise ValueError("desteklenmeyen SOF")
        if yer + 4 > len(veri):
            raise ValueError("SOF'tan once dosya sonu")
        uzunluk = (veri[yer + 2] << 8) | veri[yer + 3]
        if uzunluk < 2:
            raise ValueError("gecersiz bolum uzunlugu")
        if isaret in _JPD_GECERLI_SOF:
            if uzunluk < 8 or yer + 2 + uzunluk > len(veri):
                raise ValueError("kisa SOF bolumu")
            hassasiyet = veri[yer + 4]
            yukseklik = (veri[yer + 5] << 8) | veri[yer + 6]
            genislik = (veri[yer + 7] << 8) | veri[yer + 8]
            bilesen = veri[yer + 9]
            if hassasiyet != 8 or not 1 <= yukseklik <= 65535 or not 1 <= genislik <= 65535 \
                    or bilesen not in (1, 3):
                raise ValueError("desteklenmeyen SOF degerleri")
            return genislik, yukseklik, bilesen
        yer += 2 + uzunluk


def perform(request):
    if not isinstance(request, dict) or set(request) != {"images"}:
        raise ValueError("istek alanlari")
    goruntuler = request["images"]
    if not isinstance(goruntuler, list) or not 1 <= len(goruntuler) <= 100:
        raise ValueError("goruntu listesi")
    jpegler = []
    for metin in goruntuler:
        veri = _jpd_b64_coz(metin)
        jpegler.append((veri,) + _jpd_sof(veri))
    n = len(jpegler)
    m = 3 + 3 * n
    pdf = bytearray(b"%PDF-1.4\n%\xe2\xe3\xcf\xd3\n")
    ofsetler = []

    def nesne(govde):
        ofsetler.append(len(pdf))
        pdf.extend(govde)

    kids = " ".join(f"{3 + 3 * i} 0 R" for i in range(n))
    nesne(b"1 0 obj\n<< /Type /Catalog /Pages 2 0 R >>\nendobj\n")
    nesne(f"2 0 obj\n<< /Type /Pages /Kids [{kids}] /Count {n} >>\nendobj\n".encode("ascii"))
    for i, (veri, w, h, bilesen) in enumerate(jpegler):
        k = 3 + 3 * i
        renk = "/DeviceRGB" if bilesen == 3 else "/DeviceGray"
        akis = f"q {w} 0 0 {h} 0 0 cm /Im0 Do Q".encode("ascii")
        nesne(f"{k} 0 obj\n<< /Type /Page /Parent 2 0 R /MediaBox [0 0 {w} {h}] /Resources << /XObject << "
              f"/Im0 {k + 1} 0 R >> >> /Contents {k + 2} 0 R >>\nendobj\n".encode("ascii"))
        nesne(f"{k + 1} 0 obj\n<< /Type /XObject /Subtype /Image /Width {w} /Height {h} /ColorSpace {renk} "
              f"/BitsPerComponent 8 /Filter /DCTDecode /Length {len(veri)} >>\nstream\n".encode("ascii")
              + veri + b"\nendstream\nendobj\n")
        nesne(f"{k + 2} 0 obj\n<< /Length {len(akis)} >>\nstream\n".encode("ascii") + akis
              + b"\nendstream\nendobj\n")
    xref = len(pdf)
    pdf += f"xref\n0 {m}\n0000000000 65535 f \n".encode("ascii")
    pdf += "".join(f"{ofset:010d} 00000 n \n" for ofset in ofsetler).encode("ascii")
    pdf += f"trailer\n<< /Size {m} /Root 1 0 R >>\nstartxref\n{xref}\n%%EOF\n".encode("ascii")
    return {"pdf_base64": _jpd_base64.b64encode(bytes(pdf)).decode("ascii")}
