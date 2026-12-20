"""KUDÜS: pdf-sayfa-numarasi 0.1.0 test tanımı.

Doğrulama yöntemi kaynak kıyasıdır (usta kararı, 2026-12-19). Girdi PDF'leri PDF kütüphanesi kullanılmadan, ISO
32000-1'deki yapıya göre bayt bayt elle kurulur (`_pdf`, `_belge`; şifreli girdi RC4 40 bit R2, `_sifreli`).
Başarı vektörlerinin beklenen PDF'i, sözleşmedeki pypdf 6.17.0 çağrı tarifini doğrudan uygulayan ayrı oracle
betiğinin (`ORACLE_BETIK`, pakette references/upstream-oracle.py) ayrı süreçte (`python -I`) çalıştırılmasıyla
alındı ve aşağıya sabit olarak yazıldı. Sayfa numarasının konumu (w, x, y) ve sayı yazımı oracle'da sözleşmedeki
kuralla ayrıca yazıldı; aynı hesap aşağıda `_hesap` ile kesin ondalıkla elle yapılır ve beklenen PDF'te bulunduğu
denetlenir. Bu dosya içe aktarılırken pypdf çağrılmaz; beceri kodu kullanılmadı. Geçersiz vektörler sözleşmenin
yazılı kurallarına dayanır.
"""

import hashlib
import json
from decimal import ROUND_HALF_EVEN, Decimal

AD = "pdf-sayfa-numarasi"
SURUM = "0.1.0"
GOMULU = []
DOGRULUK = "sozlesme"
EK_BAGIMLILIK = [{"ad": "pypdf", "surum": "6.17.0", "dagitim": "pypdf-6.17.0-py3-none-any.whl",
                  "sha256": "5bd827266a21553b74d910e350131a6227b72f2ab4209bf372814b8195fa11c5",
                  "spdx": "BSD-3-Clause", "hak_sahibi": "Mathieu Fenniak ve katkıcılar",
                  "lisans_dosyasi": "pypdf-6.17.0-LICENSE"}]
UPSTREAM = {
    "repository": "https://github.com/py-pdf/pypdf", "commit": "c76eed7bdd6c6a6f05dbcfea147bd41d6d21e598",
    "entry_path": "pypdf/_writer.py", "symbol": "PdfWriter",
    "yerel_kok": "kaynaklar/pypdf-c76eed7bdd6c6a6f05dbcfea147bd41d6d21e598",
    "esleme": ("perform girdiyi doğrular (kanonik Base64, `%PDF-` başlığı, şifresiz ve en az bir sayfalı belge; "
               "`position` üç değerden biri; `start` 0–999999, `font_size` 6–72, `margin` 0–200 JSON tam sayıları), "
               "belgeyi `PdfReader(akış, strict=False)` ile okur; her sayfa için numara metnini, Helvetica rakam "
               "genişliğiyle (556/1000 em) x ve y'yi kesin ondalıkla hesaplayıp 3 basamağa `ROUND_HALF_EVEN` ile "
               "yazar, `PageObject.create_blank_page` ile kurulan katmana `/SPNum` Helvetica kaynağını ve içerik "
               "akışını koyar, `merge_page(katman, expand=False, over=True)` çağırır, sayfayı yeni bir "
               "`PdfWriter()` üzerine `add_page` ile ekler ve `write` baytlarını Base64 olarak döndürür; pypdf "
               "değiştirilmedi."),
    "files": [{"upstream_path": "LICENSE", "role": "license", "package_path": "licenses/pypdf-6.17.0-LICENSE"},
              {"upstream_path": "pypdf/_writer.py", "role": "code"},
              {"upstream_path": "pypdf/_page.py", "role": "code"},
              {"upstream_path": "pypdf/_reader.py", "role": "code"}],
}
ACIKLAMA = ("Print page numbers in Helvetica at the bottom left, center or right of every page of a Base64-encoded "
            "PDF, placed from each page's MediaBox with exact decimal arithmetic, using pypdf 6.17.0 "
            "PageObject.merge_page, and return the rewritten PDF.")
GOVDE = (
    "Bir PDF belgesinin her sayfasına Helvetica yazı tipiyle sayfa numarası basar (iLovePDF \"Add page numbers\"). "
    "Çalışma zamanı bağımlılığı pypdf 6.17.0 (`pypdf-6.17.0-py3-none-any.whl`, SHA-256 "
    "`5bd827266a21553b74d910e350131a6227b72f2ab4209bf372814b8195fa11c5`, BSD-3-Clause); sarmalama kodu ve içerik "
    "akışı özgündür (reportlab gerekmez).\n\n"
    "Girdi: `{\"pdf_base64\": Base64, \"position\": \"bottom-left\"|\"bottom-center\"|\"bottom-right\", \"start\": "
    "n, \"font_size\": n, \"margin\": n}`; beş alan zorunlu; başka alan yok. `start` 0–999999, `font_size` 6–72, "
    "`margin` 0–200; üçü de JSON tam sayısıdır (`true`, `10.5`, `\"10\"` geçersiz).\n\n"
    "- Her sayfa i (0'dan) için numara metni `str(start + i)` (ASCII rakamlar). Helvetica'da her rakamın genişliği "
    "556/1000 em: metin genişliği `w = uzunluk × 556 × font_size / 1000` (kesin ondalık).\n"
    "- Konum sayfanın MediaBox'ına göredir (`/Rotate` yok sayılır): `sol, alt, sağ` = pypdf'in okuduğu "
    "`mediabox.left`, `mediabox.bottom`, `mediabox.right` değerlerinin `Decimal(str(değer))` karşılığı. "
    "`y = alt + margin`; `x`: bottom-left `sol + margin`, bottom-center `(sol + sağ)/2 − w/2`, bottom-right "
    "`sağ − margin − w`.\n"
    "- Sayı yazımı: x ve y 3 kesir basamağına `ROUND_HALF_EVEN` ile yuvarlanır, sondaki sıfırlar ve gereksiz nokta "
    "atılır, üs gösterimi yok, `-0` yazılmaz (`72.000` → `72`, `0.500` → `0.5`).\n"
    "- Katman: `pypdf.PageObject.create_blank_page(width=sayfa.mediabox.width, height=sayfa.mediabox.height)`; "
    "kaynaklarına `/Font << /SPNum << /Type /Font /Subtype /Type1 /BaseFont /Helvetica /Encoding "
    "/WinAnsiEncoding >> >>`, içerik akışı olarak tam `q BT /SPNum <font_size> Tf <x> <y> Td (<numara>) Tj ET Q` "
    "baytları (tek boşluk, sonda satır sonu yok) konur; sonra `sayfa.merge_page(katman, expand=False, over=True)`.\n"
    "- Base64: RFC 4648 §4 standart alfabe, `=` dolgulu, boşluk ve satır sonu yok; kanonik olmalı.\n"
    "- Bayt dizisi `%PDF-` ile başlamalı; belge `pypdf.PdfReader(akış, strict=False)` ile açılır. Açılamayan, "
    "şifreli (`is_encrypted` doğru) ya da sayfası olmayan belge geçersizdir. Okuma ya da yazma sırasında pypdf'in "
    "fırlattığı her hata girdiyi geçersiz yapar.\n"
    "- Yeni bir `pypdf.PdfWriter()` kurulur; sayfalar belge sırasıyla, her biri numara basıldıktan sonra "
    "`writer.add_page(sayfa)` ile eklenir; başka hiçbir şey eklenmez; çıktı `writer.write(akış)` baytlarıdır.\n\n"
    "Çıktı: `{\"pdf_base64\": Base64}`.\n\n"
    "Kurala uymayan girdi bütünüyle INVALID_INPUT olur; kısmi sonuç yoktur. Aynı girdi her işletim sisteminde bayt "
    "bayt aynı çıktıyı verir; pypdf sürümü (commit c76eed7bdd6c6a6f05dbcfea147bd41d6d21e598) künyede sabittir. "
    "Girdi sınırı 65.536 bayttır.")
B64_DESEN = "^(?:[A-Za-z0-9+/]{4})*(?:[A-Za-z0-9+/]{2}==|[A-Za-z0-9+/]{3}=)?$"
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False,
    "required": ["pdf_base64", "position", "start", "font_size", "margin"],
    "description": "PDF belgesinin Base64 metni, numaranın konumu, ilk sayfanın numarası, punto ve kenar boşluğu "
                   "(PDF birimi).",
    "properties": {
        "pdf_base64": {"type": "string", "pattern": B64_DESEN},
        "position": {"type": "string", "enum": ["bottom-left", "bottom-center", "bottom-right"]},
        "start": {"type": "integer", "minimum": 0, "maximum": 999999},
        "font_size": {"type": "integer", "minimum": 6, "maximum": 72},
        "margin": {"type": "integer", "minimum": 0, "maximum": 200},
    },
}
SONUC_SEMASI = {
    "type": "object", "additionalProperties": False, "required": ["pdf_base64"],
    "properties": {"pdf_base64": {"type": "string", "pattern": B64_DESEN,
                                  "description": "pypdf PdfWriter.write baytlarının Base64 metni."}},
}
BOLUMLER = ["bottom-center", "bottom-left", "bottom-right"]
SINIRLAR = ["font-size", "margin", "start"]
UCLAR = ["decimal-mediabox", "empty-page", "encrypted", "font-name-conflict", "nonzero-origin-mediabox",
         "number-format", "rotated-page"]
KAPSAM = {
    "bottom-left": "`x = sol + margin`, `y = alt + margin`.",
    "bottom-center": "`x = (sol + sağ)/2 − w/2`, `y = alt + margin`.",
    "bottom-right": "`x = sağ − margin − w`, `y = alt + margin`.",
    "start": "`start` 0 ve 999999 geçerli (999999'dan başlayan 3 sayfa 7 haneli 1000001'e ulaşır); -1 ve 1000000 "
             "INVALID_INPUT; `true` INVALID_INPUT.",
    "font-size": "`font_size` 6 ve 72 geçerli; 5, 73 ve 10.5 INVALID_INPUT.",
    "margin": "`margin` 0 ve 200 geçerli; 201 INVALID_INPUT.",
    "nonzero-origin-mediabox": "MediaBox `[50 100 662 892]` ve `[-100 -50 500 700]`: konum sol alt köşe değerleriyle "
                               "hesaplanır (negatif x, y dahil).",
    "decimal-mediabox": "MediaBox `[0 0 595.5 842]`, `[0 0 595.273 842]`, `[0.25 0.5 612.25 792.5]`: pypdf'in "
                        "okuduğu kesirli değerlerle kesin ondalık hesap.",
    "number-format": "3 basamağa `ROUND_HALF_EVEN` (295.1345 → 295.134), sondaki sıfırlar atılır (303.220 → 303.22, "
                     "72.000 → 72, 0.500 → 0.5).",
    "font-name-conflict": "Sayfada zaten `/SPNum` adlı başka bir yazı tipi kaynağı var: pypdf katmanın adını yeniden "
                          "adlandırır.",
    "rotated-page": "`/Rotate 90` ve `/Rotate 270` olan sayfalarda döndürme yok sayılır; konum döndürülmemiş "
                    "MediaBox'a göre.",
    "empty-page": "`/Contents` anahtarı olmayan sayfaya da numara basılır.",
    "encrypted": "RC4 40 bit (R2) `/Encrypt` sözlüklü belge, kullanıcı parolası boş olsa da INVALID_INPUT.",
}
ORNEK_GECERLI = "ornek-bottom-center"
ORNEK_GECERSIZ = "position-top-center"
OGRETI = ("Beceri metni kendisi yerleştirir, PDF'i pypdf 6.17.0 ile yazar: her sayfa için numara metnini "
          "`str(start + i)` olarak kurar, genişliği Helvetica rakam genişliğiyle (556/1000 em) ve konumu MediaBox'tan "
          "kesin ondalıkla hesaplar, sayıları 3 basamağa `ROUND_HALF_EVEN` ile yazar; `create_blank_page` ile kurduğu "
          "katmana `/SPNum` Helvetica kaynağını ve `q BT … Tj ET Q` içerik akışını koyup `merge_page(…, "
          "expand=False, over=True)` ile sayfanın üstüne basar. Kapıdaki kurallar: kanonik Base64, `%PDF-`, "
          "şifresiz, en az bir sayfa, `position` üç değerden biri, `start` 0–999999, `font_size` 6–72, `margin` "
          "0–200 tam sayı; pypdf'in her hatası bütün girdiyi geçersiz kılar.")
KAYNAK = (
    "Kaynak: Linear belgesi \"Beceri kataloğu — açık küçük LLM’ler, PDF siteleri ve arşiv uygulamaları "
    "(19 Ara 2026)\", işlev 21 (iLovePDF \"Add page numbers\", pypdf + özgün içerik akışı, Helvetica; taslak paket "
    "adı pdf-sayfa-numarasi). PDF biçimi ISO 32000-1:2008: §7.5 dosya yapısı, §7.6.3 standart güvenlik işleyicisi "
    "(RC4), §7.7.3.3 sayfa nesneleri (`/MediaBox`), §9.4 metin nesneleri (`BT`, `Tf`, `Td`, `Tj`), §9.6.2.2 standart "
    "14 yazı tipi (Helvetica; rakam genişliği 556, Adobe Helvetica AFM).\n\n"
    "Kaynak kıyası: girdi PDF'leri test tanımında nesne nesne elle kuruldu; başarı vektörlerinin beklenenleri "
    "references/upstream-oracle.py ile (sözleşmedeki `PdfReader(strict=False)`, `is_encrypted`, `pages`, "
    "`mediabox`, `create_blank_page`, `merge_page`, `PdfWriter()`, `add_page`, `write` adımları ve sözleşmedeki "
    "konum ve sayı yazımı kuralı) pypdf 6.17.0 ile ayrı süreçte alındı; üç koşuda (biri `PYTHONHASHSEED=1`, "
    "`TZ=Asia/Tokyo`) bayt bayt aynı. Konum hesabı references/expected-results.md'de sayfa sayfa elle "
    "gösterilir. Doğruluk düzeyi `sozlesme`: bağımsız kıyas yok.")
KAPSANMAYAN = (
    "Kapsanmayan: ikilik kayan noktayla tam gösterilemeyen ve 8 anlamlı basamağı aşan MediaBox değerleri "
    "(pypdf `FloatObject` okuması ile `Decimal(str(değer))` arasındaki fark), ters yazılmış MediaBox, devralınan "
    "MediaBox, bozuk xref ile `strict=False` onarımı, 65.536 baytı aşan girdi (`INPUT_TOO_LARGE`, sarmalayıcının "
    "işi) vektörle sınanmadı. Not: pypdf `merge_page` katman içeriğini katmanın `[0 0 genişlik yükseklik]` "
    "kutusuna kırpar; MediaBox'ı (0, 0)'dan başlamayan sayfada numara bu kutunun dışına düşerse çıktıda yer alır "
    "ama görünmez (`nonzero-origin-*` vektörleri).")

_ABC = "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789+/"


def _b64(veri):
    """RFC 4648 §4: 3 bayt → 4 karakter, eksik grup `=` ile."""
    parcalar = []
    for i in range(0, len(veri), 3):
        grup = veri[i:i + 3]
        sayi = int.from_bytes(grup + b"\0" * (3 - len(grup)), "big")
        harf = [_ABC[(sayi >> kay) & 63] for kay in (18, 12, 6, 0)]
        if len(grup) < 3:
            harf[len(grup) + 1:] = ["="] * (3 - len(grup))
        parcalar.append("".join(harf))
    return "".join(parcalar)


def _kanonik_degil(metin):
    """Dolgudan önceki son karakterin kullanılmayan en düşük bitini 1 yapar: aynı baytlara çözülür, kanonik değil."""
    i = -3 if metin.endswith("==") else -2
    return metin[:i] + _ABC[_ABC.index(metin[i]) | 1] + metin[i + 1:]


# --- PDF yapısı (ISO 32000-1 §7.5), elle ---
BASLIK = b"%PDF-1.4\n%\xe2\xe3\xcf\xd3\n"
KATALOG = b"<< /Type /Catalog /Pages 2 0 R >>"
HELV = b"<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica /Encoding /WinAnsiEncoding >>"


def _pdf(nesneler, ek_trailer=b"", baslik=BASLIK):
    """nesneler: {numara: gövde}. Her nesne `N 0 obj\\n` + gövde + `\\nendobj\\n`; xref ofsetleri yazılırken sayılır."""
    veri = baslik
    ofset = {}
    for no in sorted(nesneler):
        ofset[no] = len(veri)
        veri += f"{no} 0 obj\n".encode("ascii") + nesneler[no] + b"\nendobj\n"
    m = max(nesneler) + 1
    xref = len(veri)
    veri += f"xref\n0 {m}\n".encode("ascii") + b"0000000000 65535 f \n"
    for no in range(1, m):
        veri += f"{ofset[no]:010d} 00000 n \n".encode("ascii")
    veri += (f"trailer\n<< /Size {m} /Root 1 0 R".encode("ascii") + ek_trailer
             + f" >>\nstartxref\n{xref}\n%%EOF\n".encode("ascii"))
    return veri


def _akis(icerik, ek=b""):
    return f"<< /Length {len(icerik)}".encode("ascii") + ek + b" >>\nstream\n" + icerik + b"\nendstream"


def _metin(dizge, x=72, y=720, boy=12):
    return f"BT /F1 {boy} Tf {x} {y} Td (".encode("ascii") + dizge + b") Tj ET"


def _belge(sayfalar, baslik=BASLIK, kok_ek=b""):
    """Düz sayfa ağacı: 1 katalog, 2 sayfalar, 3 yazı tipi, sonra her sayfa ve içerik akışı.

    Sayfa öğesi: (MediaBox metni, ek sözlük baytları, içerik baytları ya da None)."""
    n = {1: KATALOG, 3: HELV}
    kids = []
    sira = 4
    for kutu, ek, icerik in sayfalar:
        p = sira
        kids.append(p)
        sira += 1
        govde = f"<< /Type /Page /Parent 2 0 R /MediaBox [{kutu}]".encode("ascii") + ek
        govde += b" /Resources << /Font << /F1 3 0 R >> >>"
        if icerik is not None:
            n[sira] = _akis(icerik)
            govde += f" /Contents {sira} 0 R".encode("ascii")
            sira += 1
        n[p] = govde + b" >>"
    n[2] = (f"<< /Type /Pages /Kids [{' '.join(f'{k} 0 R' for k in kids)}] /Count {len(kids)}".encode("ascii")
            + kok_ek + b" >>")
    return _pdf(n, baslik=baslik)


# --- Şifreleme (ISO 32000-1 §7.6.3, RC4 40 bit, R2) ---
DOLGU = bytes.fromhex("28BF4E5E4E758A4164004E56FFFA01082E2E00B6D0683E802F0CA9FE6453697A")


def _rc4(anahtar, veri):
    s = list(range(256))
    j = 0
    for i in range(256):
        j = (j + s[i] + anahtar[i % len(anahtar)]) % 256
        s[i], s[j] = s[j], s[i]
    i = j = 0
    cikti = bytearray()
    for b in veri:
        i = (i + 1) % 256
        j = (j + s[i]) % 256
        s[i], s[j] = s[j], s[i]
        cikti.append(b ^ s[(s[i] + s[j]) % 256])
    return bytes(cikti)


def _sifreli(kullanici, sahip, icerik):
    """Algoritma 3 (O), 2 (dosya anahtarı), 4 (U); içerik akışı nesne anahtarıyla RC4 (§7.6.2 algoritma 1)."""
    kimlik = bytes(range(16))
    izin = -44
    o = _rc4(hashlib.md5((sahip + DOLGU)[:32]).digest()[:5], (kullanici + DOLGU)[:32])
    anahtar = hashlib.md5((kullanici + DOLGU)[:32] + o + izin.to_bytes(4, "little", signed=True)
                          + kimlik).digest()[:5]
    u = _rc4(anahtar, DOLGU)
    nesne_anahtari = hashlib.md5(anahtar + (5).to_bytes(3, "little") + b"\0\0").digest()[:10]
    n = {1: KATALOG, 2: b"<< /Type /Pages /Kids [4 0 R] /Count 1 >>", 3: HELV,
         4: b"<< /Type /Page /Parent 2 0 R /MediaBox [0 0 612 792] /Resources << /Font << /F1 3 0 R >> >> "
            b"/Contents 5 0 R >>",
         5: _akis(_rc4(nesne_anahtari, icerik)),
         6: (f"<< /Filter /Standard /V 1 /R 2 /O <{o.hex().upper()}> /U <{u.hex().upper()}> "
             f"/P {izin} >>").encode("ascii")}
    kid = kimlik.hex().upper()
    return _pdf(n, ek_trailer=f" /Encrypt 6 0 R /ID [<{kid}> <{kid}>]".encode("ascii"))


def _b64_coz(metin):
    """_b64'ün tersi (yalnız sabit fikstür için)."""
    bitler = 0
    sayi = 0
    cikti = bytearray()
    for h in metin.rstrip("="):
        sayi = (sayi << 6) | _ABC.index(h)
        bitler += 6
        if bitler >= 8:
            bitler -= 8
            cikti.append((sayi >> bitler) & 0xFF)
    return bytes(cikti)


# --- Ortak girdi PDF'leri (elle) ---
L = "0 0 612 792"
P_A = _belge([(L, b"", _metin(f"Belge A sayfa {i}".encode("ascii"))) for i in (1, 2, 3)])
P_B = _belge([(L, b"", _metin(b"Belge B tek sayfa"))])
P_DONUK = _belge([(L, b" /Rotate 90", _metin(b"Dondu 90")), (L, b" /Rotate 270", _metin(b"Dondu 270"))])
P_BOS = _belge([(L, b"", None), (L, b"", _metin(b"Ikinci sayfa"))])
P_17 = _belge([(L, b"", _metin(b"Surum 1.7"))], baslik=b"%PDF-1.7\n")
P_SIFIR = _pdf({1: KATALOG, 2: b"<< /Type /Pages /Kids [] /Count 0 >>"})
P_SIFRELI_BOS = _sifreli(b"", b"sahip", _metin(b"Gizli"))
M_B64 = _b64(_belge([(L, b"", _metin(b"Base64"))]))
assert M_B64.endswith("=") and "+" in M_B64
COURIER = b"<< /Type /Font /Subtype /Type1 /BaseFont /Courier /Encoding /WinAnsiEncoding >>"
P_KOKEN = _belge([("50 100 662 892", b"", _metin(b"Kayik baslangic", 60, 800)),
                  ("-100 -50 500 700", b"", _metin(b"Negatif baslangic", 0, 0))])
P_ONDALIK = _belge([("0 0 595.5 842", b"", _metin(b"A4 yarim")), ("0 0 595.273 842", b"", _metin(b"Uc basamak")),
                    ("0.25 0.5 612.25 792.5", b"", _metin(b"Kesirli kose"))])
P_SPNUM = _pdf({1: KATALOG, 2: b"<< /Type /Pages /Kids [4 0 R] /Count 1 >>", 3: HELV,
                4: b"<< /Type /Page /Parent 2 0 R /MediaBox [0 0 612 792] /Resources << /Font << /F1 3 0 R "
                   b"/SPNum 6 0 R >> >> /Contents 5 0 R >>",
                5: _akis(b"BT /SPNum 14 Tf 72 720 Td (Courier SPNum) Tj ET"), 6: COURIER})
# Elle hesap için her belgenin MediaBox'ı (sol, alt, sağ), PDF'e yazılan metinlerle aynı.
KUTU = {"P_A": [("0", "0", "612")] * 3, "P_B": [("0", "0", "612")],
        "P_KOKEN": [("50", "100", "662"), ("-100", "-50", "500")],
        "P_ONDALIK": [("0", "0", "595.5"), ("0", "0", "595.273"), ("0.25", "0.5", "612.25")],
        "P_SPNUM": [("0", "0", "612")], "P_DONUK": [("0", "0", "612")] * 2, "P_BOS": [("0", "0", "612")] * 2}
BELGE = {"P_A": P_A, "P_B": P_B, "P_KOKEN": P_KOKEN, "P_ONDALIK": P_ONDALIK, "P_SPNUM": P_SPNUM, "P_DONUK": P_DONUK,
         "P_BOS": P_BOS}


def _g(pdf, position, start, font_size, margin):
    return {"pdf_base64": _b64(pdf), "position": position, "start": start, "font_size": font_size, "margin": margin}


def _b(ad, position, start, font_size, margin):
    return _g(BELGE[ad], position, start, font_size, margin), ad


BC, BL, BR = "bottom-center", "bottom-left", "bottom-right"
BASARI = {
    "ornek-bottom-center": ("typical", ["bottom-center"], _b("P_A", BC, 7, 10, 36),
                            "A (3 sayfa Letter), bottom-center, `start` 7, `font_size` 10, `margin` 36."),
    "bottom-left": ("typical", ["bottom-left"], _b("P_A", BL, 1, 12, 20),
                    "A, bottom-left, `start` 1, `font_size` 12, `margin` 20."),
    "bottom-right": ("typical", ["bottom-right"], _b("P_A", BR, 1, 12, 20),
                     "A, bottom-right, `start` 1, `font_size` 12, `margin` 20."),
    "start-0": ("boundary", ["bottom-center", "start"], _b("P_B", BC, 0, 10, 36),
                "B (1 sayfa Letter), bottom-center, `start` 0, `font_size` 10, `margin` 36."),
    "start-999999": ("boundary", ["bottom-right", "start"], _b("P_A", BR, 999999, 10, 36),
                     "A, bottom-right, `start` 999999 (numaralar 999999, 1000000, 1000001), `font_size` 10, "
                     "`margin` 36."),
    "font-size-6": ("boundary", ["bottom-center", "font-size"], _b("P_B", BC, 1, 6, 36),
                    "B, bottom-center, `start` 1, `font_size` 6, `margin` 36."),
    "font-size-72": ("boundary", ["bottom-right", "font-size"], _b("P_B", BR, 1, 72, 36),
                     "B, bottom-right, `start` 1, `font_size` 72, `margin` 36."),
    "margin-0": ("boundary", ["bottom-left", "margin"], _b("P_B", BL, 1, 10, 0),
                 "B, bottom-left, `start` 1, `font_size` 10, `margin` 0."),
    "margin-200": ("boundary", ["bottom-right", "margin"], _b("P_B", BR, 1, 10, 200),
                   "B, bottom-right, `start` 1, `font_size` 10, `margin` 200."),
    "nonzero-origin-center": ("edge", ["nonzero-origin-mediabox"], _b("P_KOKEN", BC, 1, 10, 36),
                              "MediaBox `[50 100 662 892]` ve `[-100 -50 500 700]` olan 2 sayfa, bottom-center, "
                              "`start` 1, `font_size` 10, `margin` 36."),
    "nonzero-origin-left": ("edge", ["nonzero-origin-mediabox"], _b("P_KOKEN", BL, 1, 10, 0),
                            "Aynı 2 sayfa, bottom-left, `start` 1, `font_size` 10, `margin` 0."),
    "decimal-mediabox": ("edge", ["decimal-mediabox", "number-format"], _b("P_ONDALIK", BC, 1, 9, 0),
                         "MediaBox `[0 0 595.5 842]`, `[0 0 595.273 842]`, `[0.25 0.5 612.25 792.5]` olan 3 sayfa, "
                         "bottom-center, `start` 1, `font_size` 9, `margin` 0."),
    "number-format-integer": ("edge", ["number-format"], _b("P_B", BL, 1, 10, 72),
                              "B, bottom-left, `start` 1, `font_size` 10, `margin` 72 (x = y = 72.000 → `72`)."),
    "font-name-conflict": ("edge", ["font-name-conflict"], _b("P_SPNUM", BC, 1, 10, 36),
                           "Sayfa kaynaklarında `/SPNum` adlı Courier yazı tipi var; bottom-center, `start` 1, "
                           "`font_size` 10, `margin` 36."),
    "rotated-page": ("edge", ["rotated-page"], _b("P_DONUK", BC, 1, 10, 36),
                     "`/Rotate` 90 ve 270 olan 2 Letter sayfa, bottom-center, `start` 1, `font_size` 10, `margin` 36."),
    "empty-page": ("edge", ["empty-page"], _b("P_BOS", BL, 1, 10, 36),
                   "1. sayfası `/Contents` olmayan 2 Letter sayfa, bottom-left, `start` 1, `font_size` 10, "
                   "`margin` 36."),
}
BASARI = {k: (c, cov, g[0], a, g[1]) for k, (c, cov, g, a) in BASARI.items()}

# --- Elle hesap (sözleşme kuralı, kesin ondalık; pypdf yok) ---
_BIN = Decimal("0.001")


def _sayi(d):
    """3 kesir basamağına ROUND_HALF_EVEN, sondaki sıfırlar ve gereksiz nokta atılır, üs yok, -0 yok."""
    metin = format(d.quantize(_BIN, rounding=ROUND_HALF_EVEN), "f")
    if "." in metin:
        metin = metin.rstrip("0").rstrip(".")
    return "0" if metin == "-0" else metin


def _tam(d):
    """Ara değerin kesin yazımı (yalnız gösterim)."""
    metin = format(d, "f")
    if "." in metin:
        metin = metin.rstrip("0").rstrip(".")
    return metin


def _hesap(belge, position, start, font_size, margin):
    satirlar = []
    for i, (sol, alt, sag) in enumerate(KUTU[belge]):
        numara = str(start + i)
        w = Decimal(len(numara) * 556 * font_size) / Decimal(1000)
        s, a, g = Decimal(sol), Decimal(alt), Decimal(sag)
        y = a + margin
        if position == BL:
            x = s + margin
            yol = f"x = {sol} + {margin} = {_tam(x)}"
        elif position == BC:
            orta = (s + g) / 2
            x = orta - w / 2
            yol = f"x = ({sol} + {sag})/2 − {_tam(w)}/2 = {_tam(orta)} − {_tam(w / 2)} = {_tam(x)}"
        else:
            x = g - margin - w
            yol = f"x = {sag} − {margin} − {_tam(w)} = {_tam(x)}"
        satirlar.append({"numara": numara, "w": w, "x": _sayi(x), "y": _sayi(y), "yol": (
            f"numara `{numara}` ({len(numara)} hane), w = {len(numara)} × 556 × {font_size} / 1000 = {_tam(w)}; "
            f"{yol} → `{_sayi(x)}`; y = {alt} + {margin} = {_tam(y)} → `{_sayi(y)}`"),
            "akis": f"q BT /SPNum {font_size} Tf {_sayi(x)} {_sayi(y)} Td ({numara}) Tj ET Q"})
    return satirlar


# Görevdeki örnek: 612 genişlik, bottom-center, font 10, numara 7 → w = 5.56, x = 306 − 2.78 = 303.22.
assert _hesap("P_A", BC, 7, 10, 36)[0]["x"] == "303.22"
assert [h["x"] for h in _hesap("P_ONDALIK", BC, 1, 9, 0)] == ["295.248", "295.134", "303.748"]
assert [h["y"] for h in _hesap("P_ONDALIK", BC, 1, 9, 0)] == ["0", "0", "0.5"]


def _oracle_betik():
    satirlar = []
    for k, (_c, _cov, girdi, _a, _b) in BASARI.items():
        satirlar.append(f"    {json.dumps(k)}: json.loads('{json.dumps(girdi, sort_keys=True, separators=(',', ':'))}'),")
    return _ORACLE_SABLON.replace("@@GIRDILER@@\n", "\n".join(satirlar) + "\n")


_ORACLE_SABLON = r'''"""pdf-sayfa-numarasi 0.1.0 kaynak kıyası (upstream oracle).

Sözleşmedeki pypdf çağrı tarifini doğrudan uygular: belge `pypdf.PdfReader(akış, strict=False)` ile okunur
(`is_encrypted` yanlış, en az bir sayfa), yeni bir `pypdf.PdfWriter()` kurulur; her sayfa i (0'dan) için numara
`str(start + i)`, `w = uzunluk × 556 × font_size / 1000`, MediaBox değerleri `Decimal(str(değer))`, `y = alt +
margin`, `x` konuma göre; x ve y 3 basamağa ROUND_HALF_EVEN, sondaki sıfırlar atılır, `-0` yazılmaz. Katman
`PageObject.create_blank_page(width=sayfa.mediabox.width, height=sayfa.mediabox.height)`, kaynakları `/Font <<
/SPNum << Helvetica WinAnsiEncoding >> >>`, içerik akışı `q BT /SPNum <font_size> Tf <x> <y> Td (<numara>) Tj ET
Q`; sonra `sayfa.merge_page(katman, expand=False, over=True)` ve `writer.add_page(sayfa)`; çıktı
`writer.write(akış)` baytlarıdır. Beceri kodu kullanılmaz.
Gömülü her başarı vektörünün girdisi için beklenen sonucu JSON olarak stdout'a yazar:
{"<vektör kimliği>": {"pdf_base64": "..."}, ...} (anahtarlar sıralı, boşluksuz, sonda satır sonu).
Çalıştırma: python references/upstream-oracle.py   (pypdf 6.17.0 kurulu ortamda)
"""

import base64
import io
import json
import sys
from decimal import ROUND_HALF_EVEN, Decimal

import pypdf
from pypdf import PageObject
from pypdf.generic import DictionaryObject, NameObject, StreamObject

GIRDILER = {
@@GIRDILER@@
}


def oku(metin):
    assert type(metin) is str
    veri = base64.b64decode(metin, validate=True)
    assert base64.b64encode(veri).decode("ascii") == metin, "kanonik olmayan Base64"
    assert veri.startswith(b"%PDF-"), "PDF başlığı yok"
    okuyucu = pypdf.PdfReader(io.BytesIO(veri), strict=False)
    assert not okuyucu.is_encrypted, "şifreli"
    assert len(okuyucu.pages) > 0, "sayfa yok"
    return okuyucu


def sayi_yaz(d):
    metin = format(d.quantize(Decimal("0.001"), rounding=ROUND_HALF_EVEN), "f")
    if "." in metin:
        metin = metin.rstrip("0").rstrip(".")
    if metin == "-0":
        metin = "0"
    return metin


def tamsayi(deger, alt, ust):
    assert type(deger) is int and alt <= deger <= ust
    return deger


def calistir(girdi):
    assert set(girdi) == {"pdf_base64", "position", "start", "font_size", "margin"}
    okuyucu = oku(girdi["pdf_base64"])
    konum = girdi["position"]
    assert konum in ("bottom-left", "bottom-center", "bottom-right")
    baslangic = tamsayi(girdi["start"], 0, 999999)
    punto = tamsayi(girdi["font_size"], 6, 72)
    bosluk = tamsayi(girdi["margin"], 0, 200)
    yazici = pypdf.PdfWriter()
    for i, sayfa in enumerate(okuyucu.pages):
        numara = str(baslangic + i)
        w = Decimal(len(numara) * 556 * punto) / Decimal(1000)
        mb = sayfa.mediabox
        sol, alt, sag = Decimal(str(mb.left)), Decimal(str(mb.bottom)), Decimal(str(mb.right))
        y = alt + bosluk
        if konum == "bottom-left":
            x = sol + bosluk
        elif konum == "bottom-center":
            x = (sol + sag) / 2 - w / 2
        else:
            x = sag - bosluk - w
        katman = PageObject.create_blank_page(width=sayfa.mediabox.width, height=sayfa.mediabox.height)
        katman[NameObject("/Resources")] = DictionaryObject({NameObject("/Font"): DictionaryObject({
            NameObject("/SPNum"): DictionaryObject({
                NameObject("/Type"): NameObject("/Font"), NameObject("/Subtype"): NameObject("/Type1"),
                NameObject("/BaseFont"): NameObject("/Helvetica"),
                NameObject("/Encoding"): NameObject("/WinAnsiEncoding")})})})
        akis = StreamObject()
        akis.set_data(f"q BT /SPNum {punto} Tf {sayi_yaz(x)} {sayi_yaz(y)} Td ({numara}) Tj ET Q".encode("ascii"))
        katman[NameObject("/Contents")] = akis
        sayfa.merge_page(katman, expand=False, over=True)
        yazici.add_page(sayfa)
    cikti = io.BytesIO()
    yazici.write(cikti)
    return {"pdf_base64": base64.b64encode(cikti.getvalue()).decode("ascii")}


def main():
    assert pypdf.__version__ == "6.17.0", pypdf.__version__
    sonuc = {kimlik: calistir(GIRDILER[kimlik]) for kimlik in sorted(GIRDILER)}
    sys.stdout.write(json.dumps(sonuc, sort_keys=True, separators=(",", ":"), ensure_ascii=True) + "\n")


if __name__ == "__main__":
    main()
'''
ORACLE_BETIK = _oracle_betik()
ORACLE_ADIMLARI = ("Oracle: `base64.b64decode(validate=True)` ve kanoniklik, `PdfReader(BytesIO, strict=False)`, "
                   "`is_encrypted` yanlış ve `len(pages) > 0` denetimi, `position`, `start`, `font_size`, `margin` "
                   "denetimi; sonra `PdfWriter()`, belge sırasıyla her sayfa için numara, w, x, y hesabı (kesin "
                   "ondalık, `Decimal(str(mediabox.left|bottom|right))`), `create_blank_page(width=mediabox.width, "
                   "height=mediabox.height)`, `/Resources` ve `/Contents` (StreamObject `set_data`), "
                   "`sayfa.merge_page(katman, expand=False, over=True)`, `writer.add_page(sayfa)`, "
                   "`writer.write(BytesIO)`.")

# Beklenen PDF'ler (Base64): references/upstream-oracle.py'nin ayrı süreçteki (`/home/py312/bin/python -I`)
# çıktısından, beceri koşusundan önce kopyalandı. İçe aktarmada pypdf çağrılmaz.
BEKLENEN_PDF = {
    "ornek-bottom-center": (
        "JVBERi0xLjQKJeLjz9MKMSAwIG9iago8PAovUHJvZHVjZXIgKHB5cGRmKQo+PgplbmRvYmoKMiAwIG9iago8PAovVHlwZSAvUGFnZXMKL0Nv"
        "dW50IDMKL0tpZHMgWyA0IDAgUiA3IDAgUiA5IDAgUiBdCj4+CmVuZG9iagozIDAgb2JqCjw8Ci9UeXBlIC9DYXRhbG9nCi9QYWdlcyAyIDAg"
        "Ugo+PgplbmRvYmoKNCAwIG9iago8PAovVHlwZSAvUGFnZQovTWVkaWFCb3ggWyAwIDAgNjEyIDc5MiBdCi9SZXNvdXJjZXMgPDwKL0ZvbnQg"
        "PDwKL0YxIDUgMCBSCi9TUE51bSA8PAovVHlwZSAvRm9udAovU3VidHlwZSAvVHlwZTEKL0Jhc2VGb250IC9IZWx2ZXRpY2EKL0VuY29kaW5n"
        "IC9XaW5BbnNpRW5jb2RpbmcKPj4KPj4KL1Byb2NTZXQgWyBdCj4+Ci9Db250ZW50cyA2IDAgUgovQW5ub3RzIFsgXQovUGFyZW50IDIgMCBS"
        "Cj4+CmVuZG9iago1IDAgb2JqCjw8Ci9UeXBlIC9Gb250Ci9TdWJ0eXBlIC9UeXBlMQovQmFzZUZvbnQgL0hlbHZldGljYQovRW5jb2Rpbmcg"
        "L1dpbkFuc2lFbmNvZGluZwo+PgplbmRvYmoKNiAwIG9iago8PAovTGVuZ3RoIDEyMQo+PgpzdHJlYW0KcQpCVCAvRjEgMTIgVGYgNzIgNzIw"
        "IFRkIChCZWxnZSBBIHNheWZhIDEpIFRqIEVUClEKcQowLjAgMC4wIDYxMiA3OTIgcmUKVwpuCnEKQlQKL1NQTnVtIDEwIFRmCjMwMy4yMiAz"
        "NiBUZAooNykgVGoKRVQKUQpRCgplbmRzdHJlYW0KZW5kb2JqCjcgMCBvYmoKPDwKL1R5cGUgL1BhZ2UKL01lZGlhQm94IFsgMCAwIDYxMiA3"
        "OTIgXQovUmVzb3VyY2VzIDw8Ci9Gb250IDw8Ci9GMSA1IDAgUgovU1BOdW0gPDwKL1R5cGUgL0ZvbnQKL1N1YnR5cGUgL1R5cGUxCi9CYXNl"
        "Rm9udCAvSGVsdmV0aWNhCi9FbmNvZGluZyAvV2luQW5zaUVuY29kaW5nCj4+Cj4+Ci9Qcm9jU2V0IFsgXQo+PgovQ29udGVudHMgOCAwIFIK"
        "L0Fubm90cyBbIF0KL1BhcmVudCAyIDAgUgo+PgplbmRvYmoKOCAwIG9iago8PAovTGVuZ3RoIDEyMQo+PgpzdHJlYW0KcQpCVCAvRjEgMTIg"
        "VGYgNzIgNzIwIFRkIChCZWxnZSBBIHNheWZhIDIpIFRqIEVUClEKcQowLjAgMC4wIDYxMiA3OTIgcmUKVwpuCnEKQlQKL1NQTnVtIDEwIFRm"
        "CjMwMy4yMiAzNiBUZAooOCkgVGoKRVQKUQpRCgplbmRzdHJlYW0KZW5kb2JqCjkgMCBvYmoKPDwKL1R5cGUgL1BhZ2UKL01lZGlhQm94IFsg"
        "MCAwIDYxMiA3OTIgXQovUmVzb3VyY2VzIDw8Ci9Gb250IDw8Ci9GMSA1IDAgUgovU1BOdW0gPDwKL1R5cGUgL0ZvbnQKL1N1YnR5cGUgL1R5"
        "cGUxCi9CYXNlRm9udCAvSGVsdmV0aWNhCi9FbmNvZGluZyAvV2luQW5zaUVuY29kaW5nCj4+Cj4+Ci9Qcm9jU2V0IFsgXQo+PgovQ29udGVu"
        "dHMgMTAgMCBSCi9Bbm5vdHMgWyBdCi9QYXJlbnQgMiAwIFIKPj4KZW5kb2JqCjEwIDAgb2JqCjw8Ci9MZW5ndGggMTIxCj4+CnN0cmVhbQpx"
        "CkJUIC9GMSAxMiBUZiA3MiA3MjAgVGQgKEJlbGdlIEEgc2F5ZmEgMykgVGogRVQKUQpxCjAuMCAwLjAgNjEyIDc5MiByZQpXCm4KcQpCVAov"
        "U1BOdW0gMTAgVGYKMzAzLjIyIDM2IFRkCig5KSBUagpFVApRClEKCmVuZHN0cmVhbQplbmRvYmoKeHJlZgowIDExCjAwMDAwMDAwMDAgNjU1"
        "MzUgZiAKMDAwMDAwMDAxNSAwMDAwMCBuIAowMDAwMDAwMDU0IDAwMDAwIG4gCjAwMDAwMDAxMjUgMDAwMDAgbiAKMDAwMDAwMDE3NCAwMDAw"
        "MCBuIAowMDAwMDAwNDE2IDAwMDAwIG4gCjAwMDAwMDA1MTMgMDAwMDAgbiAKMDAwMDAwMDY4NSAwMDAwMCBuIAowMDAwMDAwOTI3IDAwMDAw"
        "IG4gCjAwMDAwMDEwOTkgMDAwMDAgbiAKMDAwMDAwMTM0MiAwMDAwMCBuIAp0cmFpbGVyCjw8Ci9TaXplIDExCi9Sb290IDMgMCBSCi9JbmZv"
        "IDEgMCBSCj4+CnN0YXJ0eHJlZgoxNTE1CiUlRU9GCg=="
    ),
    "bottom-left": (
        "JVBERi0xLjQKJeLjz9MKMSAwIG9iago8PAovUHJvZHVjZXIgKHB5cGRmKQo+PgplbmRvYmoKMiAwIG9iago8PAovVHlwZSAvUGFnZXMKL0Nv"
        "dW50IDMKL0tpZHMgWyA0IDAgUiA3IDAgUiA5IDAgUiBdCj4+CmVuZG9iagozIDAgb2JqCjw8Ci9UeXBlIC9DYXRhbG9nCi9QYWdlcyAyIDAg"
        "Ugo+PgplbmRvYmoKNCAwIG9iago8PAovVHlwZSAvUGFnZQovTWVkaWFCb3ggWyAwIDAgNjEyIDc5MiBdCi9SZXNvdXJjZXMgPDwKL0ZvbnQg"
        "PDwKL0YxIDUgMCBSCi9TUE51bSA8PAovVHlwZSAvRm9udAovU3VidHlwZSAvVHlwZTEKL0Jhc2VGb250IC9IZWx2ZXRpY2EKL0VuY29kaW5n"
        "IC9XaW5BbnNpRW5jb2RpbmcKPj4KPj4KL1Byb2NTZXQgWyBdCj4+Ci9Db250ZW50cyA2IDAgUgovQW5ub3RzIFsgXQovUGFyZW50IDIgMCBS"
        "Cj4+CmVuZG9iago1IDAgb2JqCjw8Ci9UeXBlIC9Gb250Ci9TdWJ0eXBlIC9UeXBlMQovQmFzZUZvbnQgL0hlbHZldGljYQovRW5jb2Rpbmcg"
        "L1dpbkFuc2lFbmNvZGluZwo+PgplbmRvYmoKNiAwIG9iago8PAovTGVuZ3RoIDExNwo+PgpzdHJlYW0KcQpCVCAvRjEgMTIgVGYgNzIgNzIw"
        "IFRkIChCZWxnZSBBIHNheWZhIDEpIFRqIEVUClEKcQowLjAgMC4wIDYxMiA3OTIgcmUKVwpuCnEKQlQKL1NQTnVtIDEyIFRmCjIwIDIwIFRk"
        "CigxKSBUagpFVApRClEKCmVuZHN0cmVhbQplbmRvYmoKNyAwIG9iago8PAovVHlwZSAvUGFnZQovTWVkaWFCb3ggWyAwIDAgNjEyIDc5MiBd"
        "Ci9SZXNvdXJjZXMgPDwKL0ZvbnQgPDwKL0YxIDUgMCBSCi9TUE51bSA8PAovVHlwZSAvRm9udAovU3VidHlwZSAvVHlwZTEKL0Jhc2VGb250"
        "IC9IZWx2ZXRpY2EKL0VuY29kaW5nIC9XaW5BbnNpRW5jb2RpbmcKPj4KPj4KL1Byb2NTZXQgWyBdCj4+Ci9Db250ZW50cyA4IDAgUgovQW5u"
        "b3RzIFsgXQovUGFyZW50IDIgMCBSCj4+CmVuZG9iago4IDAgb2JqCjw8Ci9MZW5ndGggMTE3Cj4+CnN0cmVhbQpxCkJUIC9GMSAxMiBUZiA3"
        "MiA3MjAgVGQgKEJlbGdlIEEgc2F5ZmEgMikgVGogRVQKUQpxCjAuMCAwLjAgNjEyIDc5MiByZQpXCm4KcQpCVAovU1BOdW0gMTIgVGYKMjAg"
        "MjAgVGQKKDIpIFRqCkVUClEKUQoKZW5kc3RyZWFtCmVuZG9iago5IDAgb2JqCjw8Ci9UeXBlIC9QYWdlCi9NZWRpYUJveCBbIDAgMCA2MTIg"
        "NzkyIF0KL1Jlc291cmNlcyA8PAovRm9udCA8PAovRjEgNSAwIFIKL1NQTnVtIDw8Ci9UeXBlIC9Gb250Ci9TdWJ0eXBlIC9UeXBlMQovQmFz"
        "ZUZvbnQgL0hlbHZldGljYQovRW5jb2RpbmcgL1dpbkFuc2lFbmNvZGluZwo+Pgo+PgovUHJvY1NldCBbIF0KPj4KL0NvbnRlbnRzIDEwIDAg"
        "UgovQW5ub3RzIFsgXQovUGFyZW50IDIgMCBSCj4+CmVuZG9iagoxMCAwIG9iago8PAovTGVuZ3RoIDExNwo+PgpzdHJlYW0KcQpCVCAvRjEg"
        "MTIgVGYgNzIgNzIwIFRkIChCZWxnZSBBIHNheWZhIDMpIFRqIEVUClEKcQowLjAgMC4wIDYxMiA3OTIgcmUKVwpuCnEKQlQKL1NQTnVtIDEy"
        "IFRmCjIwIDIwIFRkCigzKSBUagpFVApRClEKCmVuZHN0cmVhbQplbmRvYmoKeHJlZgowIDExCjAwMDAwMDAwMDAgNjU1MzUgZiAKMDAwMDAw"
        "MDAxNSAwMDAwMCBuIAowMDAwMDAwMDU0IDAwMDAwIG4gCjAwMDAwMDAxMjUgMDAwMDAgbiAKMDAwMDAwMDE3NCAwMDAwMCBuIAowMDAwMDAw"
        "NDE2IDAwMDAwIG4gCjAwMDAwMDA1MTMgMDAwMDAgbiAKMDAwMDAwMDY4MSAwMDAwMCBuIAowMDAwMDAwOTIzIDAwMDAwIG4gCjAwMDAwMDEw"
        "OTEgMDAwMDAgbiAKMDAwMDAwMTMzNCAwMDAwMCBuIAp0cmFpbGVyCjw8Ci9TaXplIDExCi9Sb290IDMgMCBSCi9JbmZvIDEgMCBSCj4+CnN0"
        "YXJ0eHJlZgoxNTAzCiUlRU9GCg=="
    ),
    "bottom-right": (
        "JVBERi0xLjQKJeLjz9MKMSAwIG9iago8PAovUHJvZHVjZXIgKHB5cGRmKQo+PgplbmRvYmoKMiAwIG9iago8PAovVHlwZSAvUGFnZXMKL0Nv"
        "dW50IDMKL0tpZHMgWyA0IDAgUiA3IDAgUiA5IDAgUiBdCj4+CmVuZG9iagozIDAgb2JqCjw8Ci9UeXBlIC9DYXRhbG9nCi9QYWdlcyAyIDAg"
        "Ugo+PgplbmRvYmoKNCAwIG9iago8PAovVHlwZSAvUGFnZQovTWVkaWFCb3ggWyAwIDAgNjEyIDc5MiBdCi9SZXNvdXJjZXMgPDwKL0ZvbnQg"
        "PDwKL0YxIDUgMCBSCi9TUE51bSA8PAovVHlwZSAvRm9udAovU3VidHlwZSAvVHlwZTEKL0Jhc2VGb250IC9IZWx2ZXRpY2EKL0VuY29kaW5n"
        "IC9XaW5BbnNpRW5jb2RpbmcKPj4KPj4KL1Byb2NTZXQgWyBdCj4+Ci9Db250ZW50cyA2IDAgUgovQW5ub3RzIFsgXQovUGFyZW50IDIgMCBS"
        "Cj4+CmVuZG9iago1IDAgb2JqCjw8Ci9UeXBlIC9Gb250Ci9TdWJ0eXBlIC9UeXBlMQovQmFzZUZvbnQgL0hlbHZldGljYQovRW5jb2Rpbmcg"
        "L1dpbkFuc2lFbmNvZGluZwo+PgplbmRvYmoKNiAwIG9iago8PAovTGVuZ3RoIDEyMgo+PgpzdHJlYW0KcQpCVCAvRjEgMTIgVGYgNzIgNzIw"
        "IFRkIChCZWxnZSBBIHNheWZhIDEpIFRqIEVUClEKcQowLjAgMC4wIDYxMiA3OTIgcmUKVwpuCnEKQlQKL1NQTnVtIDEyIFRmCjU4NS4zMjgg"
        "MjAgVGQKKDEpIFRqCkVUClEKUQoKZW5kc3RyZWFtCmVuZG9iago3IDAgb2JqCjw8Ci9UeXBlIC9QYWdlCi9NZWRpYUJveCBbIDAgMCA2MTIg"
        "NzkyIF0KL1Jlc291cmNlcyA8PAovRm9udCA8PAovRjEgNSAwIFIKL1NQTnVtIDw8Ci9UeXBlIC9Gb250Ci9TdWJ0eXBlIC9UeXBlMQovQmFz"
        "ZUZvbnQgL0hlbHZldGljYQovRW5jb2RpbmcgL1dpbkFuc2lFbmNvZGluZwo+Pgo+PgovUHJvY1NldCBbIF0KPj4KL0NvbnRlbnRzIDggMCBS"
        "Ci9Bbm5vdHMgWyBdCi9QYXJlbnQgMiAwIFIKPj4KZW5kb2JqCjggMCBvYmoKPDwKL0xlbmd0aCAxMjIKPj4Kc3RyZWFtCnEKQlQgL0YxIDEy"
        "IFRmIDcyIDcyMCBUZCAoQmVsZ2UgQSBzYXlmYSAyKSBUaiBFVApRCnEKMC4wIDAuMCA2MTIgNzkyIHJlClcKbgpxCkJUCi9TUE51bSAxMiBU"
        "Zgo1ODUuMzI4IDIwIFRkCigyKSBUagpFVApRClEKCmVuZHN0cmVhbQplbmRvYmoKOSAwIG9iago8PAovVHlwZSAvUGFnZQovTWVkaWFCb3gg"
        "WyAwIDAgNjEyIDc5MiBdCi9SZXNvdXJjZXMgPDwKL0ZvbnQgPDwKL0YxIDUgMCBSCi9TUE51bSA8PAovVHlwZSAvRm9udAovU3VidHlwZSAv"
        "VHlwZTEKL0Jhc2VGb250IC9IZWx2ZXRpY2EKL0VuY29kaW5nIC9XaW5BbnNpRW5jb2RpbmcKPj4KPj4KL1Byb2NTZXQgWyBdCj4+Ci9Db250"
        "ZW50cyAxMCAwIFIKL0Fubm90cyBbIF0KL1BhcmVudCAyIDAgUgo+PgplbmRvYmoKMTAgMCBvYmoKPDwKL0xlbmd0aCAxMjIKPj4Kc3RyZWFt"
        "CnEKQlQgL0YxIDEyIFRmIDcyIDcyMCBUZCAoQmVsZ2UgQSBzYXlmYSAzKSBUaiBFVApRCnEKMC4wIDAuMCA2MTIgNzkyIHJlClcKbgpxCkJU"
        "Ci9TUE51bSAxMiBUZgo1ODUuMzI4IDIwIFRkCigzKSBUagpFVApRClEKCmVuZHN0cmVhbQplbmRvYmoKeHJlZgowIDExCjAwMDAwMDAwMDAg"
        "NjU1MzUgZiAKMDAwMDAwMDAxNSAwMDAwMCBuIAowMDAwMDAwMDU0IDAwMDAwIG4gCjAwMDAwMDAxMjUgMDAwMDAgbiAKMDAwMDAwMDE3NCAw"
        "MDAwMCBuIAowMDAwMDAwNDE2IDAwMDAwIG4gCjAwMDAwMDA1MTMgMDAwMDAgbiAKMDAwMDAwMDY4NiAwMDAwMCBuIAowMDAwMDAwOTI4IDAw"
        "MDAwIG4gCjAwMDAwMDExMDEgMDAwMDAgbiAKMDAwMDAwMTM0NCAwMDAwMCBuIAp0cmFpbGVyCjw8Ci9TaXplIDExCi9Sb290IDMgMCBSCi9J"
        "bmZvIDEgMCBSCj4+CnN0YXJ0eHJlZgoxNTE4CiUlRU9GCg=="
    ),
    "start-0": (
        "JVBERi0xLjQKJeLjz9MKMSAwIG9iago8PAovUHJvZHVjZXIgKHB5cGRmKQo+PgplbmRvYmoKMiAwIG9iago8PAovVHlwZSAvUGFnZXMKL0Nv"
        "dW50IDEKL0tpZHMgWyA0IDAgUiBdCj4+CmVuZG9iagozIDAgb2JqCjw8Ci9UeXBlIC9DYXRhbG9nCi9QYWdlcyAyIDAgUgo+PgplbmRvYmoK"
        "NCAwIG9iago8PAovVHlwZSAvUGFnZQovTWVkaWFCb3ggWyAwIDAgNjEyIDc5MiBdCi9SZXNvdXJjZXMgPDwKL0ZvbnQgPDwKL0YxIDUgMCBS"
        "Ci9TUE51bSA8PAovVHlwZSAvRm9udAovU3VidHlwZSAvVHlwZTEKL0Jhc2VGb250IC9IZWx2ZXRpY2EKL0VuY29kaW5nIC9XaW5BbnNpRW5j"
        "b2RpbmcKPj4KPj4KL1Byb2NTZXQgWyBdCj4+Ci9Db250ZW50cyA2IDAgUgovQW5ub3RzIFsgXQovUGFyZW50IDIgMCBSCj4+CmVuZG9iago1"
        "IDAgb2JqCjw8Ci9UeXBlIC9Gb250Ci9TdWJ0eXBlIC9UeXBlMQovQmFzZUZvbnQgL0hlbHZldGljYQovRW5jb2RpbmcgL1dpbkFuc2lFbmNv"
        "ZGluZwo+PgplbmRvYmoKNiAwIG9iago8PAovTGVuZ3RoIDEyMwo+PgpzdHJlYW0KcQpCVCAvRjEgMTIgVGYgNzIgNzIwIFRkIChCZWxnZSBC"
        "IHRlayBzYXlmYSkgVGogRVQKUQpxCjAuMCAwLjAgNjEyIDc5MiByZQpXCm4KcQpCVAovU1BOdW0gMTAgVGYKMzAzLjIyIDM2IFRkCigwKSBU"
        "agpFVApRClEKCmVuZHN0cmVhbQplbmRvYmoKeHJlZgowIDcKMDAwMDAwMDAwMCA2NTUzNSBmIAowMDAwMDAwMDE1IDAwMDAwIG4gCjAwMDAw"
        "MDAwNTQgMDAwMDAgbiAKMDAwMDAwMDExMyAwMDAwMCBuIAowMDAwMDAwMTYyIDAwMDAwIG4gCjAwMDAwMDA0MDQgMDAwMDAgbiAKMDAwMDAw"
        "MDUwMSAwMDAwMCBuIAp0cmFpbGVyCjw8Ci9TaXplIDcKL1Jvb3QgMyAwIFIKL0luZm8gMSAwIFIKPj4Kc3RhcnR4cmVmCjY3NQolJUVPRgo="
    ),
    "start-999999": (
        "JVBERi0xLjQKJeLjz9MKMSAwIG9iago8PAovUHJvZHVjZXIgKHB5cGRmKQo+PgplbmRvYmoKMiAwIG9iago8PAovVHlwZSAvUGFnZXMKL0Nv"
        "dW50IDMKL0tpZHMgWyA0IDAgUiA3IDAgUiA5IDAgUiBdCj4+CmVuZG9iagozIDAgb2JqCjw8Ci9UeXBlIC9DYXRhbG9nCi9QYWdlcyAyIDAg"
        "Ugo+PgplbmRvYmoKNCAwIG9iago8PAovVHlwZSAvUGFnZQovTWVkaWFCb3ggWyAwIDAgNjEyIDc5MiBdCi9SZXNvdXJjZXMgPDwKL0ZvbnQg"
        "PDwKL0YxIDUgMCBSCi9TUE51bSA8PAovVHlwZSAvRm9udAovU3VidHlwZSAvVHlwZTEKL0Jhc2VGb250IC9IZWx2ZXRpY2EKL0VuY29kaW5n"
        "IC9XaW5BbnNpRW5jb2RpbmcKPj4KPj4KL1Byb2NTZXQgWyBdCj4+Ci9Db250ZW50cyA2IDAgUgovQW5ub3RzIFsgXQovUGFyZW50IDIgMCBS"
        "Cj4+CmVuZG9iago1IDAgb2JqCjw8Ci9UeXBlIC9Gb250Ci9TdWJ0eXBlIC9UeXBlMQovQmFzZUZvbnQgL0hlbHZldGljYQovRW5jb2Rpbmcg"
        "L1dpbkFuc2lFbmNvZGluZwo+PgplbmRvYmoKNiAwIG9iago8PAovTGVuZ3RoIDEyNgo+PgpzdHJlYW0KcQpCVCAvRjEgMTIgVGYgNzIgNzIw"
        "IFRkIChCZWxnZSBBIHNheWZhIDEpIFRqIEVUClEKcQowLjAgMC4wIDYxMiA3OTIgcmUKVwpuCnEKQlQKL1NQTnVtIDEwIFRmCjU0Mi42NCAz"
        "NiBUZAooOTk5OTk5KSBUagpFVApRClEKCmVuZHN0cmVhbQplbmRvYmoKNyAwIG9iago8PAovVHlwZSAvUGFnZQovTWVkaWFCb3ggWyAwIDAg"
        "NjEyIDc5MiBdCi9SZXNvdXJjZXMgPDwKL0ZvbnQgPDwKL0YxIDUgMCBSCi9TUE51bSA8PAovVHlwZSAvRm9udAovU3VidHlwZSAvVHlwZTEK"
        "L0Jhc2VGb250IC9IZWx2ZXRpY2EKL0VuY29kaW5nIC9XaW5BbnNpRW5jb2RpbmcKPj4KPj4KL1Byb2NTZXQgWyBdCj4+Ci9Db250ZW50cyA4"
        "IDAgUgovQW5ub3RzIFsgXQovUGFyZW50IDIgMCBSCj4+CmVuZG9iago4IDAgb2JqCjw8Ci9MZW5ndGggMTI3Cj4+CnN0cmVhbQpxCkJUIC9G"
        "MSAxMiBUZiA3MiA3MjAgVGQgKEJlbGdlIEEgc2F5ZmEgMikgVGogRVQKUQpxCjAuMCAwLjAgNjEyIDc5MiByZQpXCm4KcQpCVAovU1BOdW0g"
        "MTAgVGYKNTM3LjA4IDM2IFRkCigxMDAwMDAwKSBUagpFVApRClEKCmVuZHN0cmVhbQplbmRvYmoKOSAwIG9iago8PAovVHlwZSAvUGFnZQov"
        "TWVkaWFCb3ggWyAwIDAgNjEyIDc5MiBdCi9SZXNvdXJjZXMgPDwKL0ZvbnQgPDwKL0YxIDUgMCBSCi9TUE51bSA8PAovVHlwZSAvRm9udAov"
        "U3VidHlwZSAvVHlwZTEKL0Jhc2VGb250IC9IZWx2ZXRpY2EKL0VuY29kaW5nIC9XaW5BbnNpRW5jb2RpbmcKPj4KPj4KL1Byb2NTZXQgWyBd"
        "Cj4+Ci9Db250ZW50cyAxMCAwIFIKL0Fubm90cyBbIF0KL1BhcmVudCAyIDAgUgo+PgplbmRvYmoKMTAgMCBvYmoKPDwKL0xlbmd0aCAxMjcK"
        "Pj4Kc3RyZWFtCnEKQlQgL0YxIDEyIFRmIDcyIDcyMCBUZCAoQmVsZ2UgQSBzYXlmYSAzKSBUaiBFVApRCnEKMC4wIDAuMCA2MTIgNzkyIHJl"
        "ClcKbgpxCkJUCi9TUE51bSAxMCBUZgo1MzcuMDggMzYgVGQKKDEwMDAwMDEpIFRqCkVUClEKUQoKZW5kc3RyZWFtCmVuZG9iagp4cmVmCjAg"
        "MTEKMDAwMDAwMDAwMCA2NTUzNSBmIAowMDAwMDAwMDE1IDAwMDAwIG4gCjAwMDAwMDAwNTQgMDAwMDAgbiAKMDAwMDAwMDEyNSAwMDAwMCBu"
        "IAowMDAwMDAwMTc0IDAwMDAwIG4gCjAwMDAwMDA0MTYgMDAwMDAgbiAKMDAwMDAwMDUxMyAwMDAwMCBuIAowMDAwMDAwNjkwIDAwMDAwIG4g"
        "CjAwMDAwMDA5MzIgMDAwMDAgbiAKMDAwMDAwMTExMCAwMDAwMCBuIAowMDAwMDAxMzUzIDAwMDAwIG4gCnRyYWlsZXIKPDwKL1NpemUgMTEK"
        "L1Jvb3QgMyAwIFIKL0luZm8gMSAwIFIKPj4Kc3RhcnR4cmVmCjE1MzIKJSVFT0YK"
    ),
    "font-size-6": (
        "JVBERi0xLjQKJeLjz9MKMSAwIG9iago8PAovUHJvZHVjZXIgKHB5cGRmKQo+PgplbmRvYmoKMiAwIG9iago8PAovVHlwZSAvUGFnZXMKL0Nv"
        "dW50IDEKL0tpZHMgWyA0IDAgUiBdCj4+CmVuZG9iagozIDAgb2JqCjw8Ci9UeXBlIC9DYXRhbG9nCi9QYWdlcyAyIDAgUgo+PgplbmRvYmoK"
        "NCAwIG9iago8PAovVHlwZSAvUGFnZQovTWVkaWFCb3ggWyAwIDAgNjEyIDc5MiBdCi9SZXNvdXJjZXMgPDwKL0ZvbnQgPDwKL0YxIDUgMCBS"
        "Ci9TUE51bSA8PAovVHlwZSAvRm9udAovU3VidHlwZSAvVHlwZTEKL0Jhc2VGb250IC9IZWx2ZXRpY2EKL0VuY29kaW5nIC9XaW5BbnNpRW5j"
        "b2RpbmcKPj4KPj4KL1Byb2NTZXQgWyBdCj4+Ci9Db250ZW50cyA2IDAgUgovQW5ub3RzIFsgXQovUGFyZW50IDIgMCBSCj4+CmVuZG9iago1"
        "IDAgb2JqCjw8Ci9UeXBlIC9Gb250Ci9TdWJ0eXBlIC9UeXBlMQovQmFzZUZvbnQgL0hlbHZldGljYQovRW5jb2RpbmcgL1dpbkFuc2lFbmNv"
        "ZGluZwo+PgplbmRvYmoKNiAwIG9iago8PAovTGVuZ3RoIDEyMwo+PgpzdHJlYW0KcQpCVCAvRjEgMTIgVGYgNzIgNzIwIFRkIChCZWxnZSBC"
        "IHRlayBzYXlmYSkgVGogRVQKUQpxCjAuMCAwLjAgNjEyIDc5MiByZQpXCm4KcQpCVAovU1BOdW0gNiBUZgozMDQuMzMyIDM2IFRkCigxKSBU"
        "agpFVApRClEKCmVuZHN0cmVhbQplbmRvYmoKeHJlZgowIDcKMDAwMDAwMDAwMCA2NTUzNSBmIAowMDAwMDAwMDE1IDAwMDAwIG4gCjAwMDAw"
        "MDAwNTQgMDAwMDAgbiAKMDAwMDAwMDExMyAwMDAwMCBuIAowMDAwMDAwMTYyIDAwMDAwIG4gCjAwMDAwMDA0MDQgMDAwMDAgbiAKMDAwMDAw"
        "MDUwMSAwMDAwMCBuIAp0cmFpbGVyCjw8Ci9TaXplIDcKL1Jvb3QgMyAwIFIKL0luZm8gMSAwIFIKPj4Kc3RhcnR4cmVmCjY3NQolJUVPRgo="
    ),
    "font-size-72": (
        "JVBERi0xLjQKJeLjz9MKMSAwIG9iago8PAovUHJvZHVjZXIgKHB5cGRmKQo+PgplbmRvYmoKMiAwIG9iago8PAovVHlwZSAvUGFnZXMKL0Nv"
        "dW50IDEKL0tpZHMgWyA0IDAgUiBdCj4+CmVuZG9iagozIDAgb2JqCjw8Ci9UeXBlIC9DYXRhbG9nCi9QYWdlcyAyIDAgUgo+PgplbmRvYmoK"
        "NCAwIG9iago8PAovVHlwZSAvUGFnZQovTWVkaWFCb3ggWyAwIDAgNjEyIDc5MiBdCi9SZXNvdXJjZXMgPDwKL0ZvbnQgPDwKL0YxIDUgMCBS"
        "Ci9TUE51bSA8PAovVHlwZSAvRm9udAovU3VidHlwZSAvVHlwZTEKL0Jhc2VGb250IC9IZWx2ZXRpY2EKL0VuY29kaW5nIC9XaW5BbnNpRW5j"
        "b2RpbmcKPj4KPj4KL1Byb2NTZXQgWyBdCj4+Ci9Db250ZW50cyA2IDAgUgovQW5ub3RzIFsgXQovUGFyZW50IDIgMCBSCj4+CmVuZG9iago1"
        "IDAgb2JqCjw8Ci9UeXBlIC9Gb250Ci9TdWJ0eXBlIC9UeXBlMQovQmFzZUZvbnQgL0hlbHZldGljYQovRW5jb2RpbmcgL1dpbkFuc2lFbmNv"
        "ZGluZwo+PgplbmRvYmoKNiAwIG9iago8PAovTGVuZ3RoIDEyNAo+PgpzdHJlYW0KcQpCVCAvRjEgMTIgVGYgNzIgNzIwIFRkIChCZWxnZSBC"
        "IHRlayBzYXlmYSkgVGogRVQKUQpxCjAuMCAwLjAgNjEyIDc5MiByZQpXCm4KcQpCVAovU1BOdW0gNzIgVGYKNTM1Ljk2OCAzNiBUZAooMSkg"
        "VGoKRVQKUQpRCgplbmRzdHJlYW0KZW5kb2JqCnhyZWYKMCA3CjAwMDAwMDAwMDAgNjU1MzUgZiAKMDAwMDAwMDAxNSAwMDAwMCBuIAowMDAw"
        "MDAwMDU0IDAwMDAwIG4gCjAwMDAwMDAxMTMgMDAwMDAgbiAKMDAwMDAwMDE2MiAwMDAwMCBuIAowMDAwMDAwNDA0IDAwMDAwIG4gCjAwMDAw"
        "MDA1MDEgMDAwMDAgbiAKdHJhaWxlcgo8PAovU2l6ZSA3Ci9Sb290IDMgMCBSCi9JbmZvIDEgMCBSCj4+CnN0YXJ0eHJlZgo2NzYKJSVFT0YK"
    ),
    "margin-0": (
        "JVBERi0xLjQKJeLjz9MKMSAwIG9iago8PAovUHJvZHVjZXIgKHB5cGRmKQo+PgplbmRvYmoKMiAwIG9iago8PAovVHlwZSAvUGFnZXMKL0Nv"
        "dW50IDEKL0tpZHMgWyA0IDAgUiBdCj4+CmVuZG9iagozIDAgb2JqCjw8Ci9UeXBlIC9DYXRhbG9nCi9QYWdlcyAyIDAgUgo+PgplbmRvYmoK"
        "NCAwIG9iago8PAovVHlwZSAvUGFnZQovTWVkaWFCb3ggWyAwIDAgNjEyIDc5MiBdCi9SZXNvdXJjZXMgPDwKL0ZvbnQgPDwKL0YxIDUgMCBS"
        "Ci9TUE51bSA8PAovVHlwZSAvRm9udAovU3VidHlwZSAvVHlwZTEKL0Jhc2VGb250IC9IZWx2ZXRpY2EKL0VuY29kaW5nIC9XaW5BbnNpRW5j"
        "b2RpbmcKPj4KPj4KL1Byb2NTZXQgWyBdCj4+Ci9Db250ZW50cyA2IDAgUgovQW5ub3RzIFsgXQovUGFyZW50IDIgMCBSCj4+CmVuZG9iago1"
        "IDAgb2JqCjw8Ci9UeXBlIC9Gb250Ci9TdWJ0eXBlIC9UeXBlMQovQmFzZUZvbnQgL0hlbHZldGljYQovRW5jb2RpbmcgL1dpbkFuc2lFbmNv"
        "ZGluZwo+PgplbmRvYmoKNiAwIG9iago8PAovTGVuZ3RoIDExNwo+PgpzdHJlYW0KcQpCVCAvRjEgMTIgVGYgNzIgNzIwIFRkIChCZWxnZSBC"
        "IHRlayBzYXlmYSkgVGogRVQKUQpxCjAuMCAwLjAgNjEyIDc5MiByZQpXCm4KcQpCVAovU1BOdW0gMTAgVGYKMCAwIFRkCigxKSBUagpFVApR"
        "ClEKCmVuZHN0cmVhbQplbmRvYmoKeHJlZgowIDcKMDAwMDAwMDAwMCA2NTUzNSBmIAowMDAwMDAwMDE1IDAwMDAwIG4gCjAwMDAwMDAwNTQg"
        "MDAwMDAgbiAKMDAwMDAwMDExMyAwMDAwMCBuIAowMDAwMDAwMTYyIDAwMDAwIG4gCjAwMDAwMDA0MDQgMDAwMDAgbiAKMDAwMDAwMDUwMSAw"
        "MDAwMCBuIAp0cmFpbGVyCjw8Ci9TaXplIDcKL1Jvb3QgMyAwIFIKL0luZm8gMSAwIFIKPj4Kc3RhcnR4cmVmCjY2OQolJUVPRgo="
    ),
    "margin-200": (
        "JVBERi0xLjQKJeLjz9MKMSAwIG9iago8PAovUHJvZHVjZXIgKHB5cGRmKQo+PgplbmRvYmoKMiAwIG9iago8PAovVHlwZSAvUGFnZXMKL0Nv"
        "dW50IDEKL0tpZHMgWyA0IDAgUiBdCj4+CmVuZG9iagozIDAgb2JqCjw8Ci9UeXBlIC9DYXRhbG9nCi9QYWdlcyAyIDAgUgo+PgplbmRvYmoK"
        "NCAwIG9iago8PAovVHlwZSAvUGFnZQovTWVkaWFCb3ggWyAwIDAgNjEyIDc5MiBdCi9SZXNvdXJjZXMgPDwKL0ZvbnQgPDwKL0YxIDUgMCBS"
        "Ci9TUE51bSA8PAovVHlwZSAvRm9udAovU3VidHlwZSAvVHlwZTEKL0Jhc2VGb250IC9IZWx2ZXRpY2EKL0VuY29kaW5nIC9XaW5BbnNpRW5j"
        "b2RpbmcKPj4KPj4KL1Byb2NTZXQgWyBdCj4+Ci9Db250ZW50cyA2IDAgUgovQW5ub3RzIFsgXQovUGFyZW50IDIgMCBSCj4+CmVuZG9iago1"
        "IDAgb2JqCjw8Ci9UeXBlIC9Gb250Ci9TdWJ0eXBlIC9UeXBlMQovQmFzZUZvbnQgL0hlbHZldGljYQovRW5jb2RpbmcgL1dpbkFuc2lFbmNv"
        "ZGluZwo+PgplbmRvYmoKNiAwIG9iago8PAovTGVuZ3RoIDEyNAo+PgpzdHJlYW0KcQpCVCAvRjEgMTIgVGYgNzIgNzIwIFRkIChCZWxnZSBC"
        "IHRlayBzYXlmYSkgVGogRVQKUQpxCjAuMCAwLjAgNjEyIDc5MiByZQpXCm4KcQpCVAovU1BOdW0gMTAgVGYKNDA2LjQ0IDIwMCBUZAooMSkg"
        "VGoKRVQKUQpRCgplbmRzdHJlYW0KZW5kb2JqCnhyZWYKMCA3CjAwMDAwMDAwMDAgNjU1MzUgZiAKMDAwMDAwMDAxNSAwMDAwMCBuIAowMDAw"
        "MDAwMDU0IDAwMDAwIG4gCjAwMDAwMDAxMTMgMDAwMDAgbiAKMDAwMDAwMDE2MiAwMDAwMCBuIAowMDAwMDAwNDA0IDAwMDAwIG4gCjAwMDAw"
        "MDA1MDEgMDAwMDAgbiAKdHJhaWxlcgo8PAovU2l6ZSA3Ci9Sb290IDMgMCBSCi9JbmZvIDEgMCBSCj4+CnN0YXJ0eHJlZgo2NzYKJSVFT0YK"
    ),
    "nonzero-origin-center": (
        "JVBERi0xLjQKJeLjz9MKMSAwIG9iago8PAovUHJvZHVjZXIgKHB5cGRmKQo+PgplbmRvYmoKMiAwIG9iago8PAovVHlwZSAvUGFnZXMKL0Nv"
        "dW50IDIKL0tpZHMgWyA0IDAgUiA3IDAgUiBdCj4+CmVuZG9iagozIDAgb2JqCjw8Ci9UeXBlIC9DYXRhbG9nCi9QYWdlcyAyIDAgUgo+Pgpl"
        "bmRvYmoKNCAwIG9iago8PAovVHlwZSAvUGFnZQovTWVkaWFCb3ggWyA1MCAxMDAgNjYyIDg5MiBdCi9SZXNvdXJjZXMgPDwKL0ZvbnQgPDwK"
        "L0YxIDUgMCBSCi9TUE51bSA8PAovVHlwZSAvRm9udAovU3VidHlwZSAvVHlwZTEKL0Jhc2VGb250IC9IZWx2ZXRpY2EKL0VuY29kaW5nIC9X"
        "aW5BbnNpRW5jb2RpbmcKPj4KPj4KL1Byb2NTZXQgWyBdCj4+Ci9Db250ZW50cyA2IDAgUgovQW5ub3RzIFsgXQovUGFyZW50IDIgMCBSCj4+"
        "CmVuZG9iago1IDAgb2JqCjw8Ci9UeXBlIC9Gb250Ci9TdWJ0eXBlIC9UeXBlMQovQmFzZUZvbnQgL0hlbHZldGljYQovRW5jb2RpbmcgL1dp"
        "bkFuc2lFbmNvZGluZwo+PgplbmRvYmoKNiAwIG9iago8PAovTGVuZ3RoIDEyMgo+PgpzdHJlYW0KcQpCVCAvRjEgMTIgVGYgNjAgODAwIFRk"
        "IChLYXlpayBiYXNsYW5naWMpIFRqIEVUClEKcQowLjAgMC4wIDYxMiA3OTIgcmUKVwpuCnEKQlQKL1NQTnVtIDEwIFRmCjM1My4yMiAxMzYg"
        "VGQKKDEpIFRqCkVUClEKUQoKZW5kc3RyZWFtCmVuZG9iago3IDAgb2JqCjw8Ci9UeXBlIC9QYWdlCi9NZWRpYUJveCBbIC0xMDAgLTUwIDUw"
        "MCA3MDAgXQovUmVzb3VyY2VzIDw8Ci9Gb250IDw8Ci9GMSA1IDAgUgovU1BOdW0gPDwKL1R5cGUgL0ZvbnQKL1N1YnR5cGUgL1R5cGUxCi9C"
        "YXNlRm9udCAvSGVsdmV0aWNhCi9FbmNvZGluZyAvV2luQW5zaUVuY29kaW5nCj4+Cj4+Ci9Qcm9jU2V0IFsgXQo+PgovQ29udGVudHMgOCAw"
        "IFIKL0Fubm90cyBbIF0KL1BhcmVudCAyIDAgUgo+PgplbmRvYmoKOCAwIG9iago8PAovTGVuZ3RoIDEyMQo+PgpzdHJlYW0KcQpCVCAvRjEg"
        "MTIgVGYgMCAwIFRkIChOZWdhdGlmIGJhc2xhbmdpYykgVGogRVQKUQpxCjAuMCAwLjAgNjAwIDc1MCByZQpXCm4KcQpCVAovU1BOdW0gMTAg"
        "VGYKMTk3LjIyIC0xNCBUZAooMikgVGoKRVQKUQpRCgplbmRzdHJlYW0KZW5kb2JqCnhyZWYKMCA5CjAwMDAwMDAwMDAgNjU1MzUgZiAKMDAw"
        "MDAwMDAxNSAwMDAwMCBuIAowMDAwMDAwMDU0IDAwMDAwIG4gCjAwMDAwMDAxMTkgMDAwMDAgbiAKMDAwMDAwMDE2OCAwMDAwMCBuIAowMDAw"
        "MDAwNDEzIDAwMDAwIG4gCjAwMDAwMDA1MTAgMDAwMDAgbiAKMDAwMDAwMDY4MyAwMDAwMCBuIAowMDAwMDAwOTMwIDAwMDAwIG4gCnRyYWls"
        "ZXIKPDwKL1NpemUgOQovUm9vdCAzIDAgUgovSW5mbyAxIDAgUgo+PgpzdGFydHhyZWYKMTEwMgolJUVPRgo="
    ),
    "nonzero-origin-left": (
        "JVBERi0xLjQKJeLjz9MKMSAwIG9iago8PAovUHJvZHVjZXIgKHB5cGRmKQo+PgplbmRvYmoKMiAwIG9iago8PAovVHlwZSAvUGFnZXMKL0Nv"
        "dW50IDIKL0tpZHMgWyA0IDAgUiA3IDAgUiBdCj4+CmVuZG9iagozIDAgb2JqCjw8Ci9UeXBlIC9DYXRhbG9nCi9QYWdlcyAyIDAgUgo+Pgpl"
        "bmRvYmoKNCAwIG9iago8PAovVHlwZSAvUGFnZQovTWVkaWFCb3ggWyA1MCAxMDAgNjYyIDg5MiBdCi9SZXNvdXJjZXMgPDwKL0ZvbnQgPDwK"
        "L0YxIDUgMCBSCi9TUE51bSA8PAovVHlwZSAvRm9udAovU3VidHlwZSAvVHlwZTEKL0Jhc2VGb250IC9IZWx2ZXRpY2EKL0VuY29kaW5nIC9X"
        "aW5BbnNpRW5jb2RpbmcKPj4KPj4KL1Byb2NTZXQgWyBdCj4+Ci9Db250ZW50cyA2IDAgUgovQW5ub3RzIFsgXQovUGFyZW50IDIgMCBSCj4+"
        "CmVuZG9iago1IDAgb2JqCjw8Ci9UeXBlIC9Gb250Ci9TdWJ0eXBlIC9UeXBlMQovQmFzZUZvbnQgL0hlbHZldGljYQovRW5jb2RpbmcgL1dp"
        "bkFuc2lFbmNvZGluZwo+PgplbmRvYmoKNiAwIG9iago8PAovTGVuZ3RoIDExOAo+PgpzdHJlYW0KcQpCVCAvRjEgMTIgVGYgNjAgODAwIFRk"
        "IChLYXlpayBiYXNsYW5naWMpIFRqIEVUClEKcQowLjAgMC4wIDYxMiA3OTIgcmUKVwpuCnEKQlQKL1NQTnVtIDEwIFRmCjUwIDEwMCBUZAoo"
        "MSkgVGoKRVQKUQpRCgplbmRzdHJlYW0KZW5kb2JqCjcgMCBvYmoKPDwKL1R5cGUgL1BhZ2UKL01lZGlhQm94IFsgLTEwMCAtNTAgNTAwIDcw"
        "MCBdCi9SZXNvdXJjZXMgPDwKL0ZvbnQgPDwKL0YxIDUgMCBSCi9TUE51bSA8PAovVHlwZSAvRm9udAovU3VidHlwZSAvVHlwZTEKL0Jhc2VG"
        "b250IC9IZWx2ZXRpY2EKL0VuY29kaW5nIC9XaW5BbnNpRW5jb2RpbmcKPj4KPj4KL1Byb2NTZXQgWyBdCj4+Ci9Db250ZW50cyA4IDAgUgov"
        "QW5ub3RzIFsgXQovUGFyZW50IDIgMCBSCj4+CmVuZG9iago4IDAgb2JqCjw8Ci9MZW5ndGggMTE5Cj4+CnN0cmVhbQpxCkJUIC9GMSAxMiBU"
        "ZiAwIDAgVGQgKE5lZ2F0aWYgYmFzbGFuZ2ljKSBUaiBFVApRCnEKMC4wIDAuMCA2MDAgNzUwIHJlClcKbgpxCkJUCi9TUE51bSAxMCBUZgot"
        "MTAwIC01MCBUZAooMikgVGoKRVQKUQpRCgplbmRzdHJlYW0KZW5kb2JqCnhyZWYKMCA5CjAwMDAwMDAwMDAgNjU1MzUgZiAKMDAwMDAwMDAx"
        "NSAwMDAwMCBuIAowMDAwMDAwMDU0IDAwMDAwIG4gCjAwMDAwMDAxMTkgMDAwMDAgbiAKMDAwMDAwMDE2OCAwMDAwMCBuIAowMDAwMDAwNDEz"
        "IDAwMDAwIG4gCjAwMDAwMDA1MTAgMDAwMDAgbiAKMDAwMDAwMDY3OSAwMDAwMCBuIAowMDAwMDAwOTI2IDAwMDAwIG4gCnRyYWlsZXIKPDwK"
        "L1NpemUgOQovUm9vdCAzIDAgUgovSW5mbyAxIDAgUgo+PgpzdGFydHhyZWYKMTA5NgolJUVPRgo="
    ),
    "decimal-mediabox": (
        "JVBERi0xLjQKJeLjz9MKMSAwIG9iago8PAovUHJvZHVjZXIgKHB5cGRmKQo+PgplbmRvYmoKMiAwIG9iago8PAovVHlwZSAvUGFnZXMKL0Nv"
        "dW50IDMKL0tpZHMgWyA0IDAgUiA3IDAgUiA5IDAgUiBdCj4+CmVuZG9iagozIDAgb2JqCjw8Ci9UeXBlIC9DYXRhbG9nCi9QYWdlcyAyIDAg"
        "Ugo+PgplbmRvYmoKNCAwIG9iago8PAovVHlwZSAvUGFnZQovTWVkaWFCb3ggWyAwIDAgNTk1LjUgODQyIF0KL1Jlc291cmNlcyA8PAovRm9u"
        "dCA8PAovRjEgNSAwIFIKL1NQTnVtIDw8Ci9UeXBlIC9Gb250Ci9TdWJ0eXBlIC9UeXBlMQovQmFzZUZvbnQgL0hlbHZldGljYQovRW5jb2Rp"
        "bmcgL1dpbkFuc2lFbmNvZGluZwo+Pgo+PgovUHJvY1NldCBbIF0KPj4KL0NvbnRlbnRzIDYgMCBSCi9Bbm5vdHMgWyBdCi9QYXJlbnQgMiAw"
        "IFIKPj4KZW5kb2JqCjUgMCBvYmoKPDwKL1R5cGUgL0ZvbnQKL1N1YnR5cGUgL1R5cGUxCi9CYXNlRm9udCAvSGVsdmV0aWNhCi9FbmNvZGlu"
        "ZyAvV2luQW5zaUVuY29kaW5nCj4+CmVuZG9iago2IDAgb2JqCjw8Ci9MZW5ndGggMTE1Cj4+CnN0cmVhbQpxCkJUIC9GMSAxMiBUZiA3MiA3"
        "MjAgVGQgKEE0IHlhcmltKSBUaiBFVApRCnEKMC4wIDAuMCA1OTUuNSA4NDIgcmUKVwpuCnEKQlQKL1NQTnVtIDkgVGYKMjk1LjI0OCAwIFRk"
        "CigxKSBUagpFVApRClEKCmVuZHN0cmVhbQplbmRvYmoKNyAwIG9iago8PAovVHlwZSAvUGFnZQovTWVkaWFCb3ggWyAwIDAgNTk1LjI3MyA4"
        "NDIgXQovUmVzb3VyY2VzIDw8Ci9Gb250IDw8Ci9GMSA1IDAgUgovU1BOdW0gPDwKL1R5cGUgL0ZvbnQKL1N1YnR5cGUgL1R5cGUxCi9CYXNl"
        "Rm9udCAvSGVsdmV0aWNhCi9FbmNvZGluZyAvV2luQW5zaUVuY29kaW5nCj4+Cj4+Ci9Qcm9jU2V0IFsgXQo+PgovQ29udGVudHMgOCAwIFIK"
        "L0Fubm90cyBbIF0KL1BhcmVudCAyIDAgUgo+PgplbmRvYmoKOCAwIG9iago8PAovTGVuZ3RoIDExOQo+PgpzdHJlYW0KcQpCVCAvRjEgMTIg"
        "VGYgNzIgNzIwIFRkIChVYyBiYXNhbWFrKSBUaiBFVApRCnEKMC4wIDAuMCA1OTUuMjczIDg0MiByZQpXCm4KcQpCVAovU1BOdW0gOSBUZgoy"
        "OTUuMTM0IDAgVGQKKDIpIFRqCkVUClEKUQoKZW5kc3RyZWFtCmVuZG9iago5IDAgb2JqCjw8Ci9UeXBlIC9QYWdlCi9NZWRpYUJveCBbIDAu"
        "MjUgMC41IDYxMi4yNSA3OTIuNSBdCi9SZXNvdXJjZXMgPDwKL0ZvbnQgPDwKL0YxIDUgMCBSCi9TUE51bSA8PAovVHlwZSAvRm9udAovU3Vi"
        "dHlwZSAvVHlwZTEKL0Jhc2VGb250IC9IZWx2ZXRpY2EKL0VuY29kaW5nIC9XaW5BbnNpRW5jb2RpbmcKPj4KPj4KL1Byb2NTZXQgWyBdCj4+"
        "Ci9Db250ZW50cyAxMCAwIFIKL0Fubm90cyBbIF0KL1BhcmVudCAyIDAgUgo+PgplbmRvYmoKMTAgMCBvYmoKPDwKL0xlbmd0aCAxMTkKPj4K"
        "c3RyZWFtCnEKQlQgL0YxIDEyIFRmIDcyIDcyMCBUZCAoS2VzaXJsaSBrb3NlKSBUaiBFVApRCnEKMC4wIDAuMCA2MTIgNzkyIHJlClcKbgpx"
        "CkJUCi9TUE51bSA5IFRmCjMwMy43NDggMC41IFRkCigzKSBUagpFVApRClEKCmVuZHN0cmVhbQplbmRvYmoKeHJlZgowIDExCjAwMDAwMDAw"
        "MDAgNjU1MzUgZiAKMDAwMDAwMDAxNSAwMDAwMCBuIAowMDAwMDAwMDU0IDAwMDAwIG4gCjAwMDAwMDAxMjUgMDAwMDAgbiAKMDAwMDAwMDE3"
        "NCAwMDAwMCBuIAowMDAwMDAwNDE4IDAwMDAwIG4gCjAwMDAwMDA1MTUgMDAwMDAgbiAKMDAwMDAwMDY4MSAwMDAwMCBuIAowMDAwMDAwOTI3"
        "IDAwMDAwIG4gCjAwMDAwMDEwOTcgMDAwMDAgbiAKMDAwMDAwMTM1MCAwMDAwMCBuIAp0cmFpbGVyCjw8Ci9TaXplIDExCi9Sb290IDMgMCBS"
        "Ci9JbmZvIDEgMCBSCj4+CnN0YXJ0eHJlZgoxNTIxCiUlRU9GCg=="
    ),
    "number-format-integer": (
        "JVBERi0xLjQKJeLjz9MKMSAwIG9iago8PAovUHJvZHVjZXIgKHB5cGRmKQo+PgplbmRvYmoKMiAwIG9iago8PAovVHlwZSAvUGFnZXMKL0Nv"
        "dW50IDEKL0tpZHMgWyA0IDAgUiBdCj4+CmVuZG9iagozIDAgb2JqCjw8Ci9UeXBlIC9DYXRhbG9nCi9QYWdlcyAyIDAgUgo+PgplbmRvYmoK"
        "NCAwIG9iago8PAovVHlwZSAvUGFnZQovTWVkaWFCb3ggWyAwIDAgNjEyIDc5MiBdCi9SZXNvdXJjZXMgPDwKL0ZvbnQgPDwKL0YxIDUgMCBS"
        "Ci9TUE51bSA8PAovVHlwZSAvRm9udAovU3VidHlwZSAvVHlwZTEKL0Jhc2VGb250IC9IZWx2ZXRpY2EKL0VuY29kaW5nIC9XaW5BbnNpRW5j"
        "b2RpbmcKPj4KPj4KL1Byb2NTZXQgWyBdCj4+Ci9Db250ZW50cyA2IDAgUgovQW5ub3RzIFsgXQovUGFyZW50IDIgMCBSCj4+CmVuZG9iago1"
        "IDAgb2JqCjw8Ci9UeXBlIC9Gb250Ci9TdWJ0eXBlIC9UeXBlMQovQmFzZUZvbnQgL0hlbHZldGljYQovRW5jb2RpbmcgL1dpbkFuc2lFbmNv"
        "ZGluZwo+PgplbmRvYmoKNiAwIG9iago8PAovTGVuZ3RoIDExOQo+PgpzdHJlYW0KcQpCVCAvRjEgMTIgVGYgNzIgNzIwIFRkIChCZWxnZSBC"
        "IHRlayBzYXlmYSkgVGogRVQKUQpxCjAuMCAwLjAgNjEyIDc5MiByZQpXCm4KcQpCVAovU1BOdW0gMTAgVGYKNzIgNzIgVGQKKDEpIFRqCkVU"
        "ClEKUQoKZW5kc3RyZWFtCmVuZG9iagp4cmVmCjAgNwowMDAwMDAwMDAwIDY1NTM1IGYgCjAwMDAwMDAwMTUgMDAwMDAgbiAKMDAwMDAwMDA1"
        "NCAwMDAwMCBuIAowMDAwMDAwMTEzIDAwMDAwIG4gCjAwMDAwMDAxNjIgMDAwMDAgbiAKMDAwMDAwMDQwNCAwMDAwMCBuIAowMDAwMDAwNTAx"
        "IDAwMDAwIG4gCnRyYWlsZXIKPDwKL1NpemUgNwovUm9vdCAzIDAgUgovSW5mbyAxIDAgUgo+PgpzdGFydHhyZWYKNjcxCiUlRU9GCg=="
    ),
    "font-name-conflict": (
        "JVBERi0xLjQKJeLjz9MKMSAwIG9iago8PAovUHJvZHVjZXIgKHB5cGRmKQo+PgplbmRvYmoKMiAwIG9iago8PAovVHlwZSAvUGFnZXMKL0Nv"
        "dW50IDEKL0tpZHMgWyA0IDAgUiBdCj4+CmVuZG9iagozIDAgb2JqCjw8Ci9UeXBlIC9DYXRhbG9nCi9QYWdlcyAyIDAgUgo+PgplbmRvYmoK"
        "NCAwIG9iago8PAovVHlwZSAvUGFnZQovTWVkaWFCb3ggWyAwIDAgNjEyIDc5MiBdCi9SZXNvdXJjZXMgPDwKL0ZvbnQgPDwKL0YxIDUgMCBS"
        "Ci9TUE51bSA2IDAgUgovU1BOdW0tMCA8PAovVHlwZSAvRm9udAovU3VidHlwZSAvVHlwZTEKL0Jhc2VGb250IC9IZWx2ZXRpY2EKL0VuY29k"
        "aW5nIC9XaW5BbnNpRW5jb2RpbmcKPj4KPj4KL1Byb2NTZXQgWyBdCj4+Ci9Db250ZW50cyA3IDAgUgovQW5ub3RzIFsgXQovUGFyZW50IDIg"
        "MCBSCj4+CmVuZG9iago1IDAgb2JqCjw8Ci9UeXBlIC9Gb250Ci9TdWJ0eXBlIC9UeXBlMQovQmFzZUZvbnQgL0hlbHZldGljYQovRW5jb2Rp"
        "bmcgL1dpbkFuc2lFbmNvZGluZwo+PgplbmRvYmoKNiAwIG9iago8PAovVHlwZSAvRm9udAovU3VidHlwZSAvVHlwZTEKL0Jhc2VGb250IC9D"
        "b3VyaWVyCi9FbmNvZGluZyAvV2luQW5zaUVuY29kaW5nCj4+CmVuZG9iago3IDAgb2JqCjw8Ci9MZW5ndGggMTI0Cj4+CnN0cmVhbQpxCkJU"
        "IC9TUE51bSAxNCBUZiA3MiA3MjAgVGQgKENvdXJpZXIgU1BOdW0pIFRqIEVUClEKcQowLjAgMC4wIDYxMiA3OTIgcmUKVwpuCnEKQlQKL1NQ"
        "TnVtLTAgMTAgVGYKMzAzLjIyIDM2IFRkCigxKSBUagpFVApRClEKCmVuZHN0cmVhbQplbmRvYmoKeHJlZgowIDgKMDAwMDAwMDAwMCA2NTUz"
        "NSBmIAowMDAwMDAwMDE1IDAwMDAwIG4gCjAwMDAwMDAwNTQgMDAwMDAgbiAKMDAwMDAwMDExMyAwMDAwMCBuIAowMDAwMDAwMTYyIDAwMDAw"
        "IG4gCjAwMDAwMDA0MTkgMDAwMDAgbiAKMDAwMDAwMDUxNiAwMDAwMCBuIAowMDAwMDAwNjExIDAwMDAwIG4gCnRyYWlsZXIKPDwKL1NpemUg"
        "OAovUm9vdCAzIDAgUgovSW5mbyAxIDAgUgo+PgpzdGFydHhyZWYKNzg2CiUlRU9GCg=="
    ),
    "rotated-page": (
        "JVBERi0xLjQKJeLjz9MKMSAwIG9iago8PAovUHJvZHVjZXIgKHB5cGRmKQo+PgplbmRvYmoKMiAwIG9iago8PAovVHlwZSAvUGFnZXMKL0Nv"
        "dW50IDIKL0tpZHMgWyA0IDAgUiA3IDAgUiBdCj4+CmVuZG9iagozIDAgb2JqCjw8Ci9UeXBlIC9DYXRhbG9nCi9QYWdlcyAyIDAgUgo+Pgpl"
        "bmRvYmoKNCAwIG9iago8PAovVHlwZSAvUGFnZQovTWVkaWFCb3ggWyAwIDAgNjEyIDc5MiBdCi9Sb3RhdGUgOTAKL1Jlc291cmNlcyA8PAov"
        "Rm9udCA8PAovRjEgNSAwIFIKL1NQTnVtIDw8Ci9UeXBlIC9Gb250Ci9TdWJ0eXBlIC9UeXBlMQovQmFzZUZvbnQgL0hlbHZldGljYQovRW5j"
        "b2RpbmcgL1dpbkFuc2lFbmNvZGluZwo+Pgo+PgovUHJvY1NldCBbIF0KPj4KL0NvbnRlbnRzIDYgMCBSCi9Bbm5vdHMgWyBdCi9QYXJlbnQg"
        "MiAwIFIKPj4KZW5kb2JqCjUgMCBvYmoKPDwKL1R5cGUgL0ZvbnQKL1N1YnR5cGUgL1R5cGUxCi9CYXNlRm9udCAvSGVsdmV0aWNhCi9FbmNv"
        "ZGluZyAvV2luQW5zaUVuY29kaW5nCj4+CmVuZG9iago2IDAgb2JqCjw8Ci9MZW5ndGggMTE0Cj4+CnN0cmVhbQpxCkJUIC9GMSAxMiBUZiA3"
        "MiA3MjAgVGQgKERvbmR1IDkwKSBUaiBFVApRCnEKMC4wIDAuMCA2MTIgNzkyIHJlClcKbgpxCkJUCi9TUE51bSAxMCBUZgozMDMuMjIgMzYg"
        "VGQKKDEpIFRqCkVUClEKUQoKZW5kc3RyZWFtCmVuZG9iago3IDAgb2JqCjw8Ci9UeXBlIC9QYWdlCi9NZWRpYUJveCBbIDAgMCA2MTIgNzky"
        "IF0KL1JvdGF0ZSAyNzAKL1Jlc291cmNlcyA8PAovRm9udCA8PAovRjEgNSAwIFIKL1NQTnVtIDw8Ci9UeXBlIC9Gb250Ci9TdWJ0eXBlIC9U"
        "eXBlMQovQmFzZUZvbnQgL0hlbHZldGljYQovRW5jb2RpbmcgL1dpbkFuc2lFbmNvZGluZwo+Pgo+PgovUHJvY1NldCBbIF0KPj4KL0NvbnRl"
        "bnRzIDggMCBSCi9Bbm5vdHMgWyBdCi9QYXJlbnQgMiAwIFIKPj4KZW5kb2JqCjggMCBvYmoKPDwKL0xlbmd0aCAxMTUKPj4Kc3RyZWFtCnEK"
        "QlQgL0YxIDEyIFRmIDcyIDcyMCBUZCAoRG9uZHUgMjcwKSBUaiBFVApRCnEKMC4wIDAuMCA2MTIgNzkyIHJlClcKbgpxCkJUCi9TUE51bSAx"
        "MCBUZgozMDMuMjIgMzYgVGQKKDIpIFRqCkVUClEKUQoKZW5kc3RyZWFtCmVuZG9iagp4cmVmCjAgOQowMDAwMDAwMDAwIDY1NTM1IGYgCjAw"
        "MDAwMDAwMTUgMDAwMDAgbiAKMDAwMDAwMDA1NCAwMDAwMCBuIAowMDAwMDAwMTE5IDAwMDAwIG4gCjAwMDAwMDAxNjggMDAwMDAgbiAKMDAw"
        "MDAwMDQyMSAwMDAwMCBuIAowMDAwMDAwNTE4IDAwMDAwIG4gCjAwMDAwMDA2ODMgMDAwMDAgbiAKMDAwMDAwMDkzNyAwMDAwMCBuIAp0cmFp"
        "bGVyCjw8Ci9TaXplIDkKL1Jvb3QgMyAwIFIKL0luZm8gMSAwIFIKPj4Kc3RhcnR4cmVmCjExMDMKJSVFT0YK"
    ),
    "empty-page": (
        "JVBERi0xLjQKJeLjz9MKMSAwIG9iago8PAovUHJvZHVjZXIgKHB5cGRmKQo+PgplbmRvYmoKMiAwIG9iago8PAovVHlwZSAvUGFnZXMKL0Nv"
        "dW50IDIKL0tpZHMgWyA0IDAgUiA3IDAgUiBdCj4+CmVuZG9iagozIDAgb2JqCjw8Ci9UeXBlIC9DYXRhbG9nCi9QYWdlcyAyIDAgUgo+Pgpl"
        "bmRvYmoKNCAwIG9iago8PAovVHlwZSAvUGFnZQovTWVkaWFCb3ggWyAwIDAgNjEyIDc5MiBdCi9SZXNvdXJjZXMgPDwKL0ZvbnQgPDwKL0Yx"
        "IDUgMCBSCi9TUE51bSA8PAovVHlwZSAvRm9udAovU3VidHlwZSAvVHlwZTEKL0Jhc2VGb250IC9IZWx2ZXRpY2EKL0VuY29kaW5nIC9XaW5B"
        "bnNpRW5jb2RpbmcKPj4KPj4KL1Byb2NTZXQgWyBdCj4+Ci9Bbm5vdHMgWyBdCi9Db250ZW50cyA2IDAgUgovUGFyZW50IDIgMCBSCj4+CmVu"
        "ZG9iago1IDAgb2JqCjw8Ci9UeXBlIC9Gb250Ci9TdWJ0eXBlIC9UeXBlMQovQmFzZUZvbnQgL0hlbHZldGljYQovRW5jb2RpbmcgL1dpbkFu"
        "c2lFbmNvZGluZwo+PgplbmRvYmoKNiAwIG9iago8PAovTGVuZ3RoIDY2Cj4+CnN0cmVhbQpxCjAuMCAwLjAgNjEyIDc5MiByZQpXCm4KcQpC"
        "VAovU1BOdW0gMTAgVGYKMzYgMzYgVGQKKDEpIFRqCkVUClEKUQoKZW5kc3RyZWFtCmVuZG9iago3IDAgb2JqCjw8Ci9UeXBlIC9QYWdlCi9N"
        "ZWRpYUJveCBbIDAgMCA2MTIgNzkyIF0KL1Jlc291cmNlcyA8PAovRm9udCA8PAovRjEgNSAwIFIKL1NQTnVtIDw8Ci9UeXBlIC9Gb250Ci9T"
        "dWJ0eXBlIC9UeXBlMQovQmFzZUZvbnQgL0hlbHZldGljYQovRW5jb2RpbmcgL1dpbkFuc2lFbmNvZGluZwo+Pgo+PgovUHJvY1NldCBbIF0K"
        "Pj4KL0NvbnRlbnRzIDggMCBSCi9Bbm5vdHMgWyBdCi9QYXJlbnQgMiAwIFIKPj4KZW5kb2JqCjggMCBvYmoKPDwKL0xlbmd0aCAxMTQKPj4K"
        "c3RyZWFtCnEKQlQgL0YxIDEyIFRmIDcyIDcyMCBUZCAoSWtpbmNpIHNheWZhKSBUaiBFVApRCnEKMC4wIDAuMCA2MTIgNzkyIHJlClcKbgpx"
        "CkJUCi9TUE51bSAxMCBUZgozNiAzNiBUZAooMikgVGoKRVQKUQpRCgplbmRzdHJlYW0KZW5kb2JqCnhyZWYKMCA5CjAwMDAwMDAwMDAgNjU1"
        "MzUgZiAKMDAwMDAwMDAxNSAwMDAwMCBuIAowMDAwMDAwMDU0IDAwMDAwIG4gCjAwMDAwMDAxMTkgMDAwMDAgbiAKMDAwMDAwMDE2OCAwMDAw"
        "MCBuIAowMDAwMDAwNDEwIDAwMDAwIG4gCjAwMDAwMDA1MDcgMDAwMDAgbiAKMDAwMDAwMDYyMyAwMDAwMCBuIAowMDAwMDAwODY1IDAwMDAw"
        "IG4gCnRyYWlsZXIKPDwKL1NpemUgOQovUm9vdCAzIDAgUgovSW5mbyAxIDAgUgo+PgpzdGFydHhyZWYKMTAzMAolJUVPRgo="
    ),
}
# Tutarlılık denetimi (değerler oracle'ın): elle hesaplanan her `<x> <y> Td (<numara>) Tj` beklenen PDF'te, pypdf'in
# merge_page sırasında yeniden yazdığı içerik akışında, işleç başına bir satır olarak bulunur.
for _k, (_c, _cov, _girdi, _a, _belge_adi) in BASARI.items():
    _cikti = _b64_coz(BEKLENEN_PDF[_k])
    for _h in _hesap(_belge_adi, _girdi["position"], _girdi["start"], _girdi["font_size"], _girdi["margin"]):
        assert f" {_girdi['font_size']} Tf\n{_h['x']} {_h['y']} Td\n({_h['numara']}) Tj\n".encode("ascii") in _cikti, _k


def _md():
    satirlar = [
        "# Önceden belirlenmiş beklenen sonuçlar", "",
        "Doğrulama yöntemi: kaynak kıyası (usta kararı, 2026-12-19). Girdi PDF'leri test tanımında elle kuruldu "
        "(başlık `%PDF-1.4\\n%` E2 E3 CF D3 `\\n`, 1 katalog, 2 sayfalar, 3 Helvetica WinAnsiEncoding, sonra sayfalar "
        "ve içerik akışları; xref ofsetleri yazılırken sayıldı). Her başarı vektörünün beklenen PDF'i "
        "[references/upstream-oracle.py](upstream-oracle.py) betiğinin pypdf 6.17.0 (commit "
        "c76eed7bdd6c6a6f05dbcfea147bd41d6d21e598) ile ayrı süreçte (`python -I`) çalıştırılmasıyla, beceri "
        "koşusundan önce alındı. Betik sözleşmedeki adımları birebir izler; beceri koduna bakmaz.", "",
        ORACLE_ADIMLARI, "",
        "Konum hesabı aşağıda her sayfa için sözleşmedeki kuralla elle gösterilir: Helvetica rakam genişliği 556/1000 "
        "em, `w = uzunluk × 556 × font_size / 1000`; `y = alt + margin`; bottom-left `x = sol + margin`, "
        "bottom-center `x = (sol + sağ)/2 − w/2`, bottom-right `x = sağ − margin − w`; x ve y 3 basamağa "
        "`ROUND_HALF_EVEN`, sondaki sıfırlar atılır. Katmana konan içerik akışı her sayfa için yazılıdır; pypdf "
        "`merge_page` bu akışı işleçlerine ayırıp her işleci bir satıra yazar, katman içeriğini katmanın `[0 0 "
        "genişlik yükseklik]` kutusuna kırpar (`re W n`) ve `q`/`Q` ile yalıtır; aynı ad sayfada varsa `/SPNum` "
        "yeniden adlandırılır. Elle hesaplanan `x y Td` ve numara her beklenen PDF'te bulunur (tanım içinde "
        "denetlenir).", ""]
    for kimlik, (_c, _k, girdi, aciklama, belge) in BASARI.items():
        pdf = _b64_coz(girdi["pdf_base64"])
        cikti = _b64_coz(BEKLENEN_PDF[kimlik])
        satirlar += [f"## {kimlik}", "", f"Girdi: {aciklama}", "",
                     f"PDF {len(pdf)} bayt, SHA-256 `{hashlib.sha256(pdf).hexdigest()}`; girdi JSON'u "
                     f"{len(json.dumps(girdi, separators=(',', ':')))} bayt.", ""]
        hesap = _hesap(belge, girdi["position"], girdi["start"], girdi["font_size"], girdi["margin"])
        for no, (h, (sol, alt, sag)) in enumerate(zip(hesap, KUTU[belge]), start=1):
            satirlar.append(f"- Sayfa {no} (MediaBox sol {sol}, alt {alt}, sağ {sag}): {h['yol']}; akış "
                            f"`{h['akis']}`.")
        satirlar += ["", f"Beklenen PDF {len(cikti)} bayt, SHA-256 `{hashlib.sha256(cikti).hexdigest()}`.", ""]
    satirlar += [
        "## Geçersizler", "",
        "`position` `top-center`; `font_size` 5, 73 ya da 10.5; `start` -1, 1000000 ya da `true`; `margin` 201 ya da "
        "eksik; şifreli belge (RC4 40 bit, kullanıcı parolası boş); PDF olmayan metin; 0 sayfalı belge; kanonik "
        "olmayan Base64; fazla alan → INVALID_INPUT, çıkış 2.", ""]
    return "\n".join(satirlar)


BEKLENEN_MD = _md()


def _gec(kimlik, girdi, covers=None):
    return {"id": kimlik, "case": "invalid", "covers": covers or [], "oracle": "sozlesme", "input": girdi}


B_A = _b64(P_A)

VEKTORLER = [
    {"id": k, "case": c, "covers": cov, "oracle": f"upstream:{k}", "input": girdi,
     "expected": {"pdf_base64": BEKLENEN_PDF[k]}}
    for k, (c, cov, girdi, _a, _b) in BASARI.items()
] + [
    _gec("position-top-center", _g(P_A, "top-center", 1, 10, 36)),
    _gec("font-size-5", _g(P_A, BC, 1, 5, 36), ["font-size"]),
    _gec("font-size-73", _g(P_A, BC, 1, 73, 36), ["font-size"]),
    _gec("font-size-fractional", _g(P_A, BC, 1, 10.5, 36), ["font-size"]),
    _gec("start-negative", _g(P_A, BC, -1, 10, 36), ["start"]),
    _gec("start-1000000", _g(P_A, BC, 1000000, 10, 36), ["start"]),
    _gec("start-bool", _g(P_A, BC, True, 10, 36), ["start"]),
    _gec("margin-201", _g(P_A, BC, 1, 10, 201), ["margin"]),
    _gec("missing-margin", {"pdf_base64": B_A, "position": BC, "start": 1, "font_size": 10}),
    _gec("extra-field", {"pdf_base64": B_A, "position": BC, "start": 1, "font_size": 10, "margin": 36,
                         "font": "Courier"}),
    _gec("encrypted-empty-user-password", _g(P_SIFRELI_BOS, BC, 1, 10, 36), ["encrypted"]),
    _gec("not-pdf", _g(b"Merhaba\n", BC, 1, 10, 36)),
    _gec("zero-pages", _g(P_SIFIR, BC, 1, 10, 36)),
    _gec("base64-non-canonical", {"pdf_base64": _kanonik_degil(M_B64), "position": BC, "start": 1, "font_size": 10,
                                  "margin": 36}),
]
