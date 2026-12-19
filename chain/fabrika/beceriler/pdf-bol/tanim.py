"""KUDÜS: pdf-bol 0.1.0 test tanımı.

Doğrulama yöntemi kaynak kıyasıdır (usta kararı, 2026-12-19). Girdi PDF'leri PDF kütüphanesi kullanılmadan, ISO
32000-1'deki yapıya göre bayt bayt elle kurulur (`_pdf`, `_belge`, `_bin_sayfa`; şifreli girdi RC4 40 bit R2,
`_sifreli`). Başarı vektörlerinin beklenen PDF'leri, sözleşmedeki pypdf 6.17.0 çağrı tarifini doğrudan uygulayan
ayrı oracle betiğinin (`ORACLE_BETIK`, pakette references/upstream-oracle.py) ayrı süreçte (`python -I`)
çalıştırılmasıyla alındı ve aşağıya sabit olarak yazıldı. Bu dosya içe aktarılırken pypdf çağrılmaz; beceri kodu
kullanılmadı. Geçersiz vektörler sözleşmenin yazılı kurallarına dayanır.
"""

import hashlib
import json
import zlib

AD = "pdf-bol"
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
               "1–100 öğeli `ranges`, her öğe 1 ≤ ilk ≤ son ≤ sayfa sayısı olan iki tam sayı), belgeyi "
               "`PdfReader(akış, strict=False)` ile bir kez okur, her aralık için ayrı bir yeni `PdfWriter()` "
               "üzerine `reader.pages[ilk−1]` … `reader.pages[son−1]` sayfalarını sırayla `add_page` ile ekler ve "
               "her yazıcının `write` baytlarını `ranges` sırasıyla Base64 olarak döndürür; pypdf değiştirilmedi."),
    "files": [{"upstream_path": "LICENSE", "role": "license", "package_path": "licenses/pypdf-6.17.0-LICENSE"},
              {"upstream_path": "pypdf/_writer.py", "role": "code"},
              {"upstream_path": "pypdf/_page.py", "role": "code"},
              {"upstream_path": "pypdf/_reader.py", "role": "code"}],
}
ACIKLAMA = ("Split a Base64-encoded PDF into one new PDF per given page range (1 to 100 ranges, overlapping and in any "
            "order) with pypdf 6.17.0, adding each range's pages to its own PdfWriter.")
GOVDE = (
    "Bir PDF belgesini verilen sayfa aralıklarına göre birden çok PDF'e böler; her aralık bir çıktıdır (iLovePDF "
    "\"Split PDF\" işlevi). Çalışma zamanı bağımlılığı pypdf 6.17.0 (`pypdf-6.17.0-py3-none-any.whl`, SHA-256 "
    "`5bd827266a21553b74d910e350131a6227b72f2ab4209bf372814b8195fa11c5`, BSD-3-Clause); sarmalama kodu özgündür.\n\n"
    "Girdi: `{\"pdf_base64\": Base64, \"ranges\": [[ilk, son], ...]}`; iki alan zorunlu; başka alan yok.\n\n"
    "- `ranges`: 1–100 öğe; her öğe iki JSON tam sayısından oluşan dizi, 1 ≤ ilk ≤ son ≤ sayfa sayısı. Aralıklar "
    "örtüşebilir ve herhangi bir sırada olabilir.\n"
    "- Base64: RFC 4648 §4 standart alfabe, `=` dolgulu, boşluk ve satır sonu yok; kanonik olmalı.\n"
    "- Bayt dizisi `%PDF-` ile başlamalı; belge `pypdf.PdfReader(akış, strict=False)` ile açılır. Açılamayan, "
    "şifreli (`is_encrypted` doğru) ya da sayfası olmayan belge geçersizdir. Okuma ya da yazma sırasında pypdf'in "
    "fırlattığı her hata girdiyi geçersiz yapar.\n"
    "- Her aralık için ayrı bir yeni `pypdf.PdfWriter()` kurulur, `reader.pages[ilk−1]` … `reader.pages[son−1]` "
    "sırayla `writer.add_page(sayfa)` ile eklenir, başka hiçbir şey eklenmez; o aralığın çıktısı "
    "`writer.write(akış)` baytlarıdır.\n\n"
    "Çıktı: `{\"pdfs\": [Base64, ...]}`; sıra `ranges` sırası.\n\n"
    "Kurala uymayan girdi bütünüyle INVALID_INPUT olur; kısmi sonuç yoktur. Aynı girdi her işletim sisteminde bayt "
    "bayt aynı çıktıyı verir; pypdf sürümü (commit c76eed7bdd6c6a6f05dbcfea147bd41d6d21e598) künyede sabittir. "
    "Girdi sınırı 65.536 bayt olduğu için PDF en çok yaklaşık 48 KB olabilir.")
B64_DESEN = "^(?:[A-Za-z0-9+/]{4})*(?:[A-Za-z0-9+/]{2}==|[A-Za-z0-9+/]{3}=)?$"
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False, "required": ["pdf_base64", "ranges"],
    "description": "PDF belgesinin Base64 metni ve her biri bir çıktı PDF'i olacak 1'den başlayan [ilk, son] sayfa "
                   "aralıkları.",
    "properties": {
        "pdf_base64": {"type": "string", "pattern": B64_DESEN},
        "ranges": {"type": "array", "minItems": 1, "maxItems": 100,
                   "items": {"type": "array", "minItems": 2, "maxItems": 2,
                             "items": {"type": "integer", "minimum": 1}}},
    },
}
SONUC_SEMASI = {
    "type": "object", "additionalProperties": False, "required": ["pdfs"],
    "properties": {"pdfs": {"type": "array", "minItems": 1, "maxItems": 100,
                            "items": {"type": "string", "pattern": B64_DESEN},
                            "description": "Her aralık için pypdf PdfWriter.write baytlarının Base64 metni, "
                                           "`ranges` sırasıyla."}},
}
BOLUMLER = ["multiple-ranges", "single-range"]
SINIRLAR = ["input-size", "page-bounds", "pdf-header", "ranges-length"]
UCLAR = ["empty-page", "encrypted", "existing-rotate", "mixed-mediabox", "nested-page-tree", "object-stream",
         "overlapping-ranges", "page-without-type", "reverse-order", "single-page-range"]
KAPSAM = {
    "single-range": "Tek aralık: tek çıktı PDF'i (`[[1, 3]]` ya da belgenin bir parçası).",
    "multiple-ranges": "Birden çok ayrık aralık: her biri ayrı PDF, sıra `ranges` sırası.",
    "page-bounds": "İlk = 1 ve son = N (sayfa sayısı) geçerli; ilk = 0, son = N+1, ilk > son ve geçerli aralıklar "
                   "arasındaki tek bozuk aralık INVALID_INPUT.",
    "ranges-length": "`ranges` 1 ve 100 öğe geçerli; boş dizi ve 101 öğe INVALID_INPUT.",
    "input-size": "Girdi sınırına sığan büyük girdi: tek sayfa, girdi JSON'u 65.530 bayt (≤ 65.536).",
    "pdf-header": "İkili açıklama satırı olmayan `%PDF-1.7` başlığı geçerli; PDF olmayan bayt dizisi INVALID_INPUT.",
    "single-page-range": "İlk = son: tek sayfalık çıktı.",
    "overlapping-ranges": "Örtüşen aralıklar ve aynı aralık iki kez (`[[1, 2], [2, 3], [1, 2]]`): ortak sayfa her "
                          "çıktıda yer alır.",
    "reverse-order": "Aralıklar ters sırada (`[[3, 3], [1, 2]]`): çıktılar `ranges` sırasıyla, sayfa sırası her "
                     "aralıkta artan.",
    "empty-page": "`/Contents` anahtarı olmayan boş sayfa aralığa girer.",
    "encrypted": "RC4 40 bit (R2) `/Encrypt` sözlüklü belge, kullanıcı parolası boş olsa da INVALID_INPUT.",
    "existing-rotate": "Kaynak sayfaların kendi `/Rotate` değeri (90, 270, -90) korunur.",
    "mixed-mediabox": "Farklı MediaBox'lı sayfalar; her sayfanın MediaBox'ı kendisiyle gelir.",
    "nested-page-tree": "İç içe `/Pages` düğümünde sayfa numaraları ağaç sırasına göre (1 = `Birinci`).",
    "object-stream": "PDF 1.5 nesne akışı (`/ObjStm`, FlateDecode) ve çapraz başvuru akışı (`/XRef`) ile yazılmış "
                     "belge bölünür.",
    "page-without-type": "`/Type` anahtarı olmayan sayfa aralığa girerse pypdf `add_page` hata verir → "
                         "INVALID_INPUT; aralık dışında kalırsa tarif o sayfaya dokunmaz ve sonuç geçerlidir.",
}
ORNEK_GECERLI = "ornek-two-ranges"
ORNEK_GECERSIZ = "ranges-empty"
OGRETI = ("Beceri sayfaları kendisi kopyalamaz: belgeyi pypdf 6.17.0 `PdfReader(strict=False)` ile okur, her aralık "
          "için ayrı bir `PdfWriter` kurar, `reader.pages[ilk−1]` … `reader.pages[son−1]` sayfalarını `add_page` ile "
          "ekler; her çıktı o yazıcının `write` baytlarıdır. Kendi kuralları kapıdadır: kanonik Base64, `%PDF-`, "
          "şifresiz, en az bir sayfa, 1–100 aralık, her biri 1 ≤ ilk ≤ son ≤ N iki tam sayı; tek aralık bozuksa ya da "
          "pypdf herhangi bir aralıkta hata verirse bütün girdi geçersizdir.")
KAYNAK = (
    "Kaynak: Linear belgesi \"Beceri kataloğu — açık küçük LLM’ler, PDF siteleri ve arşiv uygulamaları "
    "(19 Ara 2026)\", işlev 2 (iLovePDF \"Split PDF\", pypdf 6.17.0, BSD-3-Clause; taslak paket adı pdf-bol). PDF "
    "biçimi ISO 32000-1:2008: §7.5 dosya yapısı (§7.5.7 nesne akışı, §7.5.8 çapraz başvuru akışı), §7.6.3 standart "
    "güvenlik işleyicisi (RC4), §7.7.3 sayfa ağacı ve devralınan öznitelikler.\n\n"
    "Kaynak kıyası: girdi PDF'leri test tanımında nesne nesne elle kuruldu; başarı vektörlerinin beklenenleri "
    "references/upstream-oracle.py ile (sözleşmedeki `PdfReader(strict=False)`, `is_encrypted`, `pages`, her aralık "
    "için yeni `PdfWriter()`, `add_page`, `write` adımları) pypdf 6.17.0 ile ayrı süreçte alındı; iki ayrı ortam "
    "(`PYTHONHASHSEED=1`, `TZ=Asia/Tokyo`) koşusunda bayt bayt aynı. Doğruluk düzeyi `sozlesme`: bağımsız kıyas yok.")
KAPSANMAYAN = (
    "Kapsanmayan: bozuk xref ile `strict=False` onarımı, yer imleri, formlar ve açıklamaların bölmedeki davranışı, "
    "65.536 baytı aşan girdi (`INPUT_TOO_LARGE`, sarmalayıcının işi) ve 524.288 baytlık çıktı sınırına dayanan "
    "girdi vektörle sınanmadı.")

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


def _bin_sayfa_ham(adet, kutu="0 0 612 792"):
    """PDF 1.5: 1 katalog ve 3 yazı tipi düz nesne; 2 (sayfalar) ve 4…(3+adet) (boş sayfalar) nesne akışı 4+adet
    içinde; çapraz başvuru akışı (W [1 2 2], filtresiz). Nesne akışının ham (açılmış) içeriği ve onu saran yapı
    ayrı döner; sıkıştırılmış baytlar sabit olarak verilir (zlib sürümünden bağımsız girdi)."""
    nesneler = [(2, (f"<< /Type /Pages /Kids [{' '.join(f'{4 + i} 0 R' for i in range(adet))}] /Count {adet} "
                     f"/MediaBox [{kutu}] /Resources << /Font << /F1 3 0 R >> >> >>").encode("ascii"))]
    nesneler += [(4 + i, b"<< /Type /Page /Parent 2 0 R >>") for i in range(adet)]
    basliklar, govdeler, konum = [], b"", 0
    for no, g in nesneler:
        basliklar.append(f"{no} {konum}")
        govdeler += g + b"\n"
        konum += len(g) + 1
    bas = (" ".join(basliklar) + "\n").encode("ascii")
    return bas + govdeler, len(bas), len(nesneler)


def _bin_sayfa(adet, sikistirilmis, ham_bilgi):
    ham, ilk, sayi = ham_bilgi
    akis_no = 4 + adet
    veri = b"%PDF-1.5\n%\xe2\xe3\xcf\xd3\n"
    ofset = {}
    ofset[1] = len(veri)
    veri += b"1 0 obj\n" + KATALOG + b"\nendobj\n"
    ofset[3] = len(veri)
    veri += b"3 0 obj\n" + HELV + b"\nendobj\n"
    ofset[akis_no] = len(veri)
    veri += (f"{akis_no} 0 obj\n".encode("ascii")
             + _akis(sikistirilmis, f" /Type /ObjStm /N {sayi} /First {ilk} /Filter /FlateDecode".encode("ascii"))
             + b"\nendobj\n")
    xref_no = akis_no + 1
    xref_ofset = len(veri)
    girisler = b""
    sira_akista = {2: 0}
    sira_akista.update({4 + i: 1 + i for i in range(adet)})
    for no in range(xref_no + 1):
        if no == 0:
            girisler += b"\x00\x00\x00\xff\xff"
        elif no in sira_akista:
            girisler += b"\x02" + akis_no.to_bytes(2, "big") + sira_akista[no].to_bytes(2, "big")
        elif no == xref_no:
            girisler += b"\x01" + xref_ofset.to_bytes(2, "big") + b"\x00\x00"
        else:
            girisler += b"\x01" + ofset[no].to_bytes(2, "big") + b"\x00\x00"
    veri += (f"{xref_no} 0 obj\n".encode("ascii")
             + _akis(girisler, f" /Type /XRef /Size {xref_no + 1} /W [1 2 2] /Root 1 0 R".encode("ascii"))
             + f"\nendobj\nstartxref\n{xref_ofset}\n%%EOF\n".encode("ascii"))
    return veri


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

# --- Girdi PDF'leri ---
L = "0 0 612 792"
P_A = _belge([(L, b"", _metin(f"Belge A sayfa {i}".encode("ascii"))) for i in (1, 2, 3)])
P_B = _belge([(L, b"", _metin(b"Belge B tek sayfa"))])
P_KARISIK = _belge([(L, b"", _metin(b"Letter")), ("0 0 300 300", b"", _metin(b"Kare", 20, 150)),
                    ("-100 -50 500 700", b"", _metin(b"Negatif baslangic", 0, 0)),
                    ("0 0 595.5 842", b"", _metin(b"Kesirli"))])
P_DONUK = _belge([(L, b" /Rotate 90", _metin(b"Dondu 90")), (L, b" /Rotate 270", _metin(b"Dondu 270")),
                  (L, b"", _metin(b"Donmedi")), (L, b" /Rotate -90", _metin(b"Dondu -90"))])
P_MIRAS = _belge([(L, b" /Rotate 90", _metin(b"Kendi 90")), (L, b"", _metin(b"Kokten 180"))], kok_ek=b" /Rotate 180")
P_BOS = _belge([(L, b"", None), (L, b"", _metin(b"Ikinci sayfa"))])
P_17 = _belge([(L, b"", _metin(b"Surum 1.7"))], baslik=b"%PDF-1.7\n")


def _agac():
    """Kök 2: Kids [5 0 R 4 0 R]; ara düğüm 5: Kids [7 0 R 6 0 R]. Belge sırası 7, 6, 4."""
    s = b" /Resources << /Font << /F1 3 0 R >> >>"
    n = {1: KATALOG, 2: b"<< /Type /Pages /Kids [5 0 R 4 0 R] /Count 3 /MediaBox [0 0 612 792] >>", 3: HELV,
         4: b"<< /Type /Page /Parent 2 0 R" + s + b" /Contents 8 0 R >>",
         5: b"<< /Type /Pages /Parent 2 0 R /Kids [7 0 R 6 0 R] /Count 2 >>",
         6: b"<< /Type /Page /Parent 5 0 R" + s + b" /Contents 9 0 R >>",
         7: b"<< /Type /Page /Parent 5 0 R" + s + b" /Contents 10 0 R >>",
         8: _akis(_metin(b"Ucuncu")), 9: _akis(_metin(b"Ikinci")), 10: _akis(_metin(b"Birinci"))}
    return _pdf(n)


P_AGAC = _agac()
# Nesne akışlarının FlateDecode baytları sabittir (sıkıştırıcının sürümünden bağımsız girdi); açılmış içerik
# `_bin_sayfa_ham` ile elle kurulur ve aşağıdaki denetimle eşlenir.
UC_Z_B64 = (
    "eNozUjBQMFEwNDRXMFUwNLFUMFMwtDDksrFR0A+pLEhV0A9ITE8tVtD3zkwpVog2ASoOAioEkWYgMlZB3zm/NK9EwVhB3zc1JTPRKb9CIdoAKGVm"
    "aKRgbmkEVBCUWpxfWpQMNAVkqls+UDWYYQjUBDLIzg6C0CwFkUWpQMVGUFUUywMA1SU74w=="
)
assert zlib.decompress(_b64_coz(UC_Z_B64)) == _bin_sayfa_ham(3)[0]
P_NESNE_AKISI = _bin_sayfa(3, _b64_coz(UC_Z_B64), _bin_sayfa_ham(3))
P_TIPSIZ = _pdf({1: KATALOG, 2: b"<< /Type /Pages /Kids [4 0 R] /Count 1 >>", 3: HELV,
                 4: b"<< /Parent 2 0 R /MediaBox [0 0 612 792] >>"})
P_SIFIR = _pdf({1: KATALOG, 2: b"<< /Type /Pages /Kids [] /Count 0 >>"})
P_KESIK = P_B[:P_B.index(b"2 0 obj")]
P_SIFRELI_BOS = _sifreli(b"", b"sahip", _metin(b"Gizli"))
P_SIFRELI = _sifreli(b"kullanici", b"sahip", _metin(b"Gizli"))


UZUN = b"abcdefghij " * 4409 + b"abcdefgh"
P_BUYUK = _belge([(L, b"", _metin(UZUN))])
assert len(UZUN) == 48507 and len(P_BUYUK) == 49120
P_TIPSIZ_2 = _pdf({1: KATALOG, 2: b"<< /Type /Pages /Kids [4 0 R 5 0 R] /Count 2 >>", 3: HELV,
                   4: b"<< /Type /Page /Parent 2 0 R /MediaBox [0 0 612 792] /Resources << /Font << /F1 3 0 R >> >> "
                      b"/Contents 6 0 R >>",
                   5: b"<< /Parent 2 0 R /MediaBox [0 0 612 792] >>",
                   6: _akis(_metin(b"Tipli birinci sayfa"))})
P_ON = _belge([(L, b"", _metin(f"Sayfa {i}".encode("ascii"))) for i in range(1, 11)])
YUZ = [[1 + i % 10, 1 + i % 10] for i in range(100)]


def _g(pdf, ranges):
    return {"pdf_base64": _b64(pdf), "ranges": ranges}


BASARI = {
    "ornek-two-ranges": ("typical", ["multiple-ranges", "single-page-range"], _g(P_A, [[1, 1], [2, 3]]),
                         "A (3 sayfa Letter, `Belge A sayfa 1..3`), `ranges` `[[1, 1], [2, 3]]`: 1 + 2 sayfa."),
    "single-range-all": ("typical", ["page-bounds", "ranges-length", "single-range"], _g(P_A, [[1, 3]]),
                         "A, tek aralık `[[1, 3]]` (ilk = 1, son = N = 3): bütün belge tek çıktıda."),
    "multiple-ranges-ten": ("typical", ["multiple-ranges"], _g(P_ON, [[1, 3], [4, 4], [5, 9], [10, 10]]),
                            "10 sayfalık belge (`Sayfa 1..10`), `[[1, 3], [4, 4], [5, 9], [10, 10]]`: 3 + 1 + 5 + 1."),
    "page-bounds-last": ("boundary", ["mixed-mediabox", "page-bounds", "single-page-range"], _g(P_KARISIK, [[4, 4]]),
                         "Karışık belge, `[[4, 4]]` (son = N = 4, MediaBox `[0 0 595.5 842]`)."),
    "ranges-length-100": ("boundary", ["ranges-length", "multiple-ranges"], _g(P_ON, YUZ),
                          "10 sayfalık belge, 100 aralık: i. aralık (0'dan) `[1 + i mod 10, 1 + i mod 10]`; her çıktı "
                          "tek sayfa."),
    "input-size-max": ("boundary", ["input-size", "single-range"], _g(P_BUYUK, [[1, 1]]),
                       "Tek sayfa, metin `abcdefghij ` × 4409 + `abcdefgh` (48.507 karakter); PDF 49.120 bayt; "
                       "`[[1, 1]]`; girdi JSON'u 65.530 bayt."),
    "pdf-header-1-7": ("boundary", ["pdf-header", "single-range"], _g(P_17, [[1, 1]]),
                       "Başlık `%PDF-1.7\\n` (ikili açıklama satırı yok), `[[1, 1]]`."),
    "overlapping-ranges": ("edge", ["overlapping-ranges"], _g(P_A, [[1, 2], [2, 3], [1, 2]]),
                           "A, `[[1, 2], [2, 3], [1, 2]]`: 2. sayfa üç çıktıda da var; `[1, 2]` iki kez (iki ayrı "
                           "yazıcı)."),
    "reverse-order": ("edge", ["reverse-order"], _g(P_A, [[3, 3], [1, 2]]),
                      "A, `[[3, 3], [1, 2]]`: birinci çıktı 3. sayfa, ikinci çıktı 1–2."),
    "existing-rotate": ("edge", ["existing-rotate", "multiple-ranges"], _g(P_DONUK, [[1, 2], [4, 4]]),
                        "Kendi `/Rotate` 90, 270, yok, -90 olan 4 sayfa; `[[1, 2], [4, 4]]`."),
    "empty-page": ("edge", ["empty-page"], _g(P_BOS, [[1, 1], [1, 2]]),
                   "Birinci sayfası `/Contents` olmayan iki sayfalık belge; `[[1, 1], [1, 2]]`."),
    "nested-page-tree": ("edge", ["nested-page-tree"], _g(P_AGAC, [[2, 3], [1, 1]]),
                         "İç içe ağaç; belge sırası `Birinci`, `Ikinci`, `Ucuncu`; `[[2, 3], [1, 1]]`."),
    "object-stream": ("edge", ["object-stream"], _g(P_NESNE_AKISI, [[1, 2], [3, 3]]),
                      "PDF 1.5, 3 boş sayfa `/ObjStm` içinde, `/XRef` akışı; `[[1, 2], [3, 3]]`."),
    "page-without-type-unselected": ("edge", ["page-without-type"], _g(P_TIPSIZ_2, [[1, 1]]),
                                     "İki sayfa, 2. sayfa nesnesinde `/Type` yok; `[[1, 1]]` yalnız 1. sayfayı "
                                     "ekler."),
}
assert len(json.dumps(BASARI["input-size-max"][2], separators=(",", ":"))) == 65530


def _oracle_betik():
    satirlar = []
    for k, (_c, _cov, girdi, _a) in BASARI.items():
        satirlar.append(f"    {json.dumps(k)}: json.loads('{json.dumps(girdi, sort_keys=True, separators=(',', ':'))}'),")
    return _ORACLE_SABLON.replace("@@GIRDILER@@\n", "\n".join(satirlar) + "\n")


_ORACLE_SABLON = r'''"""pdf-bol 0.1.0 kaynak kıyası (upstream oracle).

Sözleşmedeki pypdf çağrı tarifini doğrudan uygular: belge `pypdf.PdfReader(akış, strict=False)` ile okunur
(`is_encrypted` yanlış, en az bir sayfa); `ranges` dizisindeki her [ilk, son] için ayrı bir yeni `pypdf.PdfWriter()`
kurulur, `reader.pages[ilk - 1]` … `reader.pages[son - 1]` sırayla `writer.add_page(sayfa)` ile eklenir, o aralığın
çıktısı `writer.write(akış)` baytlarıdır. Beceri kodu kullanılmaz.
Gömülü her başarı vektörünün girdisi için beklenen sonucu JSON olarak stdout'a yazar:
{"<vektör kimliği>": {"pdfs": ["...", ...]}, ...} (anahtarlar sıralı, boşluksuz, sonda satır sonu).
Çalıştırma: python references/upstream-oracle.py   (pypdf 6.17.0 kurulu ortamda)
"""

import base64
import io
import json
import sys

import pypdf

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


def calistir(girdi):
    assert type(girdi) is dict and set(girdi) == {"pdf_base64", "ranges"}
    okuyucu = oku(girdi["pdf_base64"])
    araliklar = girdi["ranges"]
    assert type(araliklar) is list and 1 <= len(araliklar) <= 100
    sayi = len(okuyucu.pages)
    for aralik in araliklar:
        assert type(aralik) is list and len(aralik) == 2
        assert all(type(n) is int for n in aralik)
        assert 1 <= aralik[0] <= aralik[1] <= sayi
    cikti = []
    for ilk, son in araliklar:
        yazici = pypdf.PdfWriter()
        for n in range(ilk, son + 1):
            yazici.add_page(okuyucu.pages[n - 1])
        akis = io.BytesIO()
        yazici.write(akis)
        cikti.append(base64.b64encode(akis.getvalue()).decode("ascii"))
    return {"pdfs": cikti}


def main():
    assert pypdf.__version__ == "6.17.0", pypdf.__version__
    sonuc = {kimlik: calistir(GIRDILER[kimlik]) for kimlik in sorted(GIRDILER)}
    sys.stdout.write(json.dumps(sonuc, sort_keys=True, separators=(",", ":"), ensure_ascii=True) + "\n")


if __name__ == "__main__":
    main()
'''
ORACLE_BETIK = _oracle_betik()
ORACLE_ADIMLARI = ("Oracle: `base64.b64decode(validate=True)`, `PdfReader(BytesIO, strict=False)`, `is_encrypted` "
                   "yanlış ve `len(pages) > 0` denetimi, her aralığın iki tam sayı ve 1 ≤ ilk ≤ son ≤ N olduğu "
                   "denetimi; sonra `ranges` sırasıyla her [ilk, son] için yeni `PdfWriter()`, n = ilk … son için "
                   "`writer.add_page(reader.pages[n - 1])`, `writer.write(BytesIO)`.")

# Beklenen PDF'ler (Base64, `ranges` sırasıyla): references/upstream-oracle.py'nin ayrı süreçteki
# (`/home/py312/bin/python -I`) çıktısından, beceri koşusundan önce kopyalandı. İçe aktarmada pypdf çağrılmaz.
BEKLENEN_PDFLER = {
    "ornek-two-ranges": [
        (
            "JVBERi0xLjQKJeLjz9MKMSAwIG9iago8PAovUHJvZHVjZXIgKHB5cGRmKQo+PgplbmRvYmoKMiAwIG9iago8PAovVHlwZSAvUGFnZXMKL0Nv"
            "dW50IDEKL0tpZHMgWyA0IDAgUiBdCj4+CmVuZG9iagozIDAgb2JqCjw8Ci9UeXBlIC9DYXRhbG9nCi9QYWdlcyAyIDAgUgo+PgplbmRvYmoK"
            "NCAwIG9iago8PAovVHlwZSAvUGFnZQovTWVkaWFCb3ggWyAwIDAgNjEyIDc5MiBdCi9SZXNvdXJjZXMgPDwKL0ZvbnQgPDwKL0YxIDUgMCBS"
            "Cj4+Cj4+Ci9Db250ZW50cyA2IDAgUgovUGFyZW50IDIgMCBSCj4+CmVuZG9iago1IDAgb2JqCjw8Ci9UeXBlIC9Gb250Ci9TdWJ0eXBlIC9U"
            "eXBlMQovQmFzZUZvbnQgL0hlbHZldGljYQovRW5jb2RpbmcgL1dpbkFuc2lFbmNvZGluZwo+PgplbmRvYmoKNiAwIG9iago8PAovTGVuZ3Ro"
            "IDQ2Cj4+CnN0cmVhbQpCVCAvRjEgMTIgVGYgNzIgNzIwIFRkIChCZWxnZSBBIHNheWZhIDEpIFRqIEVUCmVuZHN0cmVhbQplbmRvYmoKeHJl"
            "ZgowIDcKMDAwMDAwMDAwMCA2NTUzNSBmIAowMDAwMDAwMDE1IDAwMDAwIG4gCjAwMDAwMDAwNTQgMDAwMDAgbiAKMDAwMDAwMDExMyAwMDAw"
            "MCBuIAowMDAwMDAwMTYyIDAwMDAwIG4gCjAwMDAwMDAyOTAgMDAwMDAgbiAKMDAwMDAwMDM4NyAwMDAwMCBuIAp0cmFpbGVyCjw8Ci9TaXpl"
            "IDcKL1Jvb3QgMyAwIFIKL0luZm8gMSAwIFIKPj4Kc3RhcnR4cmVmCjQ4MwolJUVPRgo="
        ),
        (
            "JVBERi0xLjQKJeLjz9MKMSAwIG9iago8PAovUHJvZHVjZXIgKHB5cGRmKQo+PgplbmRvYmoKMiAwIG9iago8PAovVHlwZSAvUGFnZXMKL0Nv"
            "dW50IDIKL0tpZHMgWyA0IDAgUiA3IDAgUiBdCj4+CmVuZG9iagozIDAgb2JqCjw8Ci9UeXBlIC9DYXRhbG9nCi9QYWdlcyAyIDAgUgo+Pgpl"
            "bmRvYmoKNCAwIG9iago8PAovVHlwZSAvUGFnZQovTWVkaWFCb3ggWyAwIDAgNjEyIDc5MiBdCi9SZXNvdXJjZXMgPDwKL0ZvbnQgPDwKL0Yx"
            "IDUgMCBSCj4+Cj4+Ci9Db250ZW50cyA2IDAgUgovUGFyZW50IDIgMCBSCj4+CmVuZG9iago1IDAgb2JqCjw8Ci9UeXBlIC9Gb250Ci9TdWJ0"
            "eXBlIC9UeXBlMQovQmFzZUZvbnQgL0hlbHZldGljYQovRW5jb2RpbmcgL1dpbkFuc2lFbmNvZGluZwo+PgplbmRvYmoKNiAwIG9iago8PAov"
            "TGVuZ3RoIDQ2Cj4+CnN0cmVhbQpCVCAvRjEgMTIgVGYgNzIgNzIwIFRkIChCZWxnZSBBIHNheWZhIDIpIFRqIEVUCmVuZHN0cmVhbQplbmRv"
            "YmoKNyAwIG9iago8PAovVHlwZSAvUGFnZQovTWVkaWFCb3ggWyAwIDAgNjEyIDc5MiBdCi9SZXNvdXJjZXMgPDwKL0ZvbnQgPDwKL0YxIDUg"
            "MCBSCj4+Cj4+Ci9Db250ZW50cyA4IDAgUgovUGFyZW50IDIgMCBSCj4+CmVuZG9iago4IDAgb2JqCjw8Ci9MZW5ndGggNDYKPj4Kc3RyZWFt"
            "CkJUIC9GMSAxMiBUZiA3MiA3MjAgVGQgKEJlbGdlIEEgc2F5ZmEgMykgVGogRVQKZW5kc3RyZWFtCmVuZG9iagp4cmVmCjAgOQowMDAwMDAw"
            "MDAwIDY1NTM1IGYgCjAwMDAwMDAwMTUgMDAwMDAgbiAKMDAwMDAwMDA1NCAwMDAwMCBuIAowMDAwMDAwMTE5IDAwMDAwIG4gCjAwMDAwMDAx"
            "NjggMDAwMDAgbiAKMDAwMDAwMDI5NiAwMDAwMCBuIAowMDAwMDAwMzkzIDAwMDAwIG4gCjAwMDAwMDA0ODkgMDAwMDAgbiAKMDAwMDAwMDYx"
            "NyAwMDAwMCBuIAp0cmFpbGVyCjw8Ci9TaXplIDkKL1Jvb3QgMyAwIFIKL0luZm8gMSAwIFIKPj4Kc3RhcnR4cmVmCjcxMwolJUVPRgo="
        ),
    ],
    "single-range-all": [
        (
            "JVBERi0xLjQKJeLjz9MKMSAwIG9iago8PAovUHJvZHVjZXIgKHB5cGRmKQo+PgplbmRvYmoKMiAwIG9iago8PAovVHlwZSAvUGFnZXMKL0Nv"
            "dW50IDMKL0tpZHMgWyA0IDAgUiA3IDAgUiA5IDAgUiBdCj4+CmVuZG9iagozIDAgb2JqCjw8Ci9UeXBlIC9DYXRhbG9nCi9QYWdlcyAyIDAg"
            "Ugo+PgplbmRvYmoKNCAwIG9iago8PAovVHlwZSAvUGFnZQovTWVkaWFCb3ggWyAwIDAgNjEyIDc5MiBdCi9SZXNvdXJjZXMgPDwKL0ZvbnQg"
            "PDwKL0YxIDUgMCBSCj4+Cj4+Ci9Db250ZW50cyA2IDAgUgovUGFyZW50IDIgMCBSCj4+CmVuZG9iago1IDAgb2JqCjw8Ci9UeXBlIC9Gb250"
            "Ci9TdWJ0eXBlIC9UeXBlMQovQmFzZUZvbnQgL0hlbHZldGljYQovRW5jb2RpbmcgL1dpbkFuc2lFbmNvZGluZwo+PgplbmRvYmoKNiAwIG9i"
            "ago8PAovTGVuZ3RoIDQ2Cj4+CnN0cmVhbQpCVCAvRjEgMTIgVGYgNzIgNzIwIFRkIChCZWxnZSBBIHNheWZhIDEpIFRqIEVUCmVuZHN0cmVh"
            "bQplbmRvYmoKNyAwIG9iago8PAovVHlwZSAvUGFnZQovTWVkaWFCb3ggWyAwIDAgNjEyIDc5MiBdCi9SZXNvdXJjZXMgPDwKL0ZvbnQgPDwK"
            "L0YxIDUgMCBSCj4+Cj4+Ci9Db250ZW50cyA4IDAgUgovUGFyZW50IDIgMCBSCj4+CmVuZG9iago4IDAgb2JqCjw8Ci9MZW5ndGggNDYKPj4K"
            "c3RyZWFtCkJUIC9GMSAxMiBUZiA3MiA3MjAgVGQgKEJlbGdlIEEgc2F5ZmEgMikgVGogRVQKZW5kc3RyZWFtCmVuZG9iago5IDAgb2JqCjw8"
            "Ci9UeXBlIC9QYWdlCi9NZWRpYUJveCBbIDAgMCA2MTIgNzkyIF0KL1Jlc291cmNlcyA8PAovRm9udCA8PAovRjEgNSAwIFIKPj4KPj4KL0Nv"
            "bnRlbnRzIDEwIDAgUgovUGFyZW50IDIgMCBSCj4+CmVuZG9iagoxMCAwIG9iago8PAovTGVuZ3RoIDQ2Cj4+CnN0cmVhbQpCVCAvRjEgMTIg"
            "VGYgNzIgNzIwIFRkIChCZWxnZSBBIHNheWZhIDMpIFRqIEVUCmVuZHN0cmVhbQplbmRvYmoKeHJlZgowIDExCjAwMDAwMDAwMDAgNjU1MzUg"
            "ZiAKMDAwMDAwMDAxNSAwMDAwMCBuIAowMDAwMDAwMDU0IDAwMDAwIG4gCjAwMDAwMDAxMjUgMDAwMDAgbiAKMDAwMDAwMDE3NCAwMDAwMCBu"
            "IAowMDAwMDAwMzAyIDAwMDAwIG4gCjAwMDAwMDAzOTkgMDAwMDAgbiAKMDAwMDAwMDQ5NSAwMDAwMCBuIAowMDAwMDAwNjIzIDAwMDAwIG4g"
            "CjAwMDAwMDA3MTkgMDAwMDAgbiAKMDAwMDAwMDg0OCAwMDAwMCBuIAp0cmFpbGVyCjw8Ci9TaXplIDExCi9Sb290IDMgMCBSCi9JbmZvIDEg"
            "MCBSCj4+CnN0YXJ0eHJlZgo5NDUKJSVFT0YK"
        ),
    ],
    "multiple-ranges-ten": [
        (
            "JVBERi0xLjQKJeLjz9MKMSAwIG9iago8PAovUHJvZHVjZXIgKHB5cGRmKQo+PgplbmRvYmoKMiAwIG9iago8PAovVHlwZSAvUGFnZXMKL0Nv"
            "dW50IDMKL0tpZHMgWyA0IDAgUiA3IDAgUiA5IDAgUiBdCj4+CmVuZG9iagozIDAgb2JqCjw8Ci9UeXBlIC9DYXRhbG9nCi9QYWdlcyAyIDAg"
            "Ugo+PgplbmRvYmoKNCAwIG9iago8PAovVHlwZSAvUGFnZQovTWVkaWFCb3ggWyAwIDAgNjEyIDc5MiBdCi9SZXNvdXJjZXMgPDwKL0ZvbnQg"
            "PDwKL0YxIDUgMCBSCj4+Cj4+Ci9Db250ZW50cyA2IDAgUgovUGFyZW50IDIgMCBSCj4+CmVuZG9iago1IDAgb2JqCjw8Ci9UeXBlIC9Gb250"
            "Ci9TdWJ0eXBlIC9UeXBlMQovQmFzZUZvbnQgL0hlbHZldGljYQovRW5jb2RpbmcgL1dpbkFuc2lFbmNvZGluZwo+PgplbmRvYmoKNiAwIG9i"
            "ago8PAovTGVuZ3RoIDM4Cj4+CnN0cmVhbQpCVCAvRjEgMTIgVGYgNzIgNzIwIFRkIChTYXlmYSAxKSBUaiBFVAplbmRzdHJlYW0KZW5kb2Jq"
            "CjcgMCBvYmoKPDwKL1R5cGUgL1BhZ2UKL01lZGlhQm94IFsgMCAwIDYxMiA3OTIgXQovUmVzb3VyY2VzIDw8Ci9Gb250IDw8Ci9GMSA1IDAg"
            "Ugo+Pgo+PgovQ29udGVudHMgOCAwIFIKL1BhcmVudCAyIDAgUgo+PgplbmRvYmoKOCAwIG9iago8PAovTGVuZ3RoIDM4Cj4+CnN0cmVhbQpC"
            "VCAvRjEgMTIgVGYgNzIgNzIwIFRkIChTYXlmYSAyKSBUaiBFVAplbmRzdHJlYW0KZW5kb2JqCjkgMCBvYmoKPDwKL1R5cGUgL1BhZ2UKL01l"
            "ZGlhQm94IFsgMCAwIDYxMiA3OTIgXQovUmVzb3VyY2VzIDw8Ci9Gb250IDw8Ci9GMSA1IDAgUgo+Pgo+PgovQ29udGVudHMgMTAgMCBSCi9Q"
            "YXJlbnQgMiAwIFIKPj4KZW5kb2JqCjEwIDAgb2JqCjw8Ci9MZW5ndGggMzgKPj4Kc3RyZWFtCkJUIC9GMSAxMiBUZiA3MiA3MjAgVGQgKFNh"
            "eWZhIDMpIFRqIEVUCmVuZHN0cmVhbQplbmRvYmoKeHJlZgowIDExCjAwMDAwMDAwMDAgNjU1MzUgZiAKMDAwMDAwMDAxNSAwMDAwMCBuIAow"
            "MDAwMDAwMDU0IDAwMDAwIG4gCjAwMDAwMDAxMjUgMDAwMDAgbiAKMDAwMDAwMDE3NCAwMDAwMCBuIAowMDAwMDAwMzAyIDAwMDAwIG4gCjAw"
            "MDAwMDAzOTkgMDAwMDAgbiAKMDAwMDAwMDQ4NyAwMDAwMCBuIAowMDAwMDAwNjE1IDAwMDAwIG4gCjAwMDAwMDA3MDMgMDAwMDAgbiAKMDAw"
            "MDAwMDgzMiAwMDAwMCBuIAp0cmFpbGVyCjw8Ci9TaXplIDExCi9Sb290IDMgMCBSCi9JbmZvIDEgMCBSCj4+CnN0YXJ0eHJlZgo5MjEKJSVF"
            "T0YK"
        ),
        (
            "JVBERi0xLjQKJeLjz9MKMSAwIG9iago8PAovUHJvZHVjZXIgKHB5cGRmKQo+PgplbmRvYmoKMiAwIG9iago8PAovVHlwZSAvUGFnZXMKL0Nv"
            "dW50IDEKL0tpZHMgWyA0IDAgUiBdCj4+CmVuZG9iagozIDAgb2JqCjw8Ci9UeXBlIC9DYXRhbG9nCi9QYWdlcyAyIDAgUgo+PgplbmRvYmoK"
            "NCAwIG9iago8PAovVHlwZSAvUGFnZQovTWVkaWFCb3ggWyAwIDAgNjEyIDc5MiBdCi9SZXNvdXJjZXMgPDwKL0ZvbnQgPDwKL0YxIDUgMCBS"
            "Cj4+Cj4+Ci9Db250ZW50cyA2IDAgUgovUGFyZW50IDIgMCBSCj4+CmVuZG9iago1IDAgb2JqCjw8Ci9UeXBlIC9Gb250Ci9TdWJ0eXBlIC9U"
            "eXBlMQovQmFzZUZvbnQgL0hlbHZldGljYQovRW5jb2RpbmcgL1dpbkFuc2lFbmNvZGluZwo+PgplbmRvYmoKNiAwIG9iago8PAovTGVuZ3Ro"
            "IDM4Cj4+CnN0cmVhbQpCVCAvRjEgMTIgVGYgNzIgNzIwIFRkIChTYXlmYSA0KSBUaiBFVAplbmRzdHJlYW0KZW5kb2JqCnhyZWYKMCA3CjAw"
            "MDAwMDAwMDAgNjU1MzUgZiAKMDAwMDAwMDAxNSAwMDAwMCBuIAowMDAwMDAwMDU0IDAwMDAwIG4gCjAwMDAwMDAxMTMgMDAwMDAgbiAKMDAw"
            "MDAwMDE2MiAwMDAwMCBuIAowMDAwMDAwMjkwIDAwMDAwIG4gCjAwMDAwMDAzODcgMDAwMDAgbiAKdHJhaWxlcgo8PAovU2l6ZSA3Ci9Sb290"
            "IDMgMCBSCi9JbmZvIDEgMCBSCj4+CnN0YXJ0eHJlZgo0NzUKJSVFT0YK"
        ),
        (
            "JVBERi0xLjQKJeLjz9MKMSAwIG9iago8PAovUHJvZHVjZXIgKHB5cGRmKQo+PgplbmRvYmoKMiAwIG9iago8PAovVHlwZSAvUGFnZXMKL0Nv"
            "dW50IDUKL0tpZHMgWyA0IDAgUiA3IDAgUiA5IDAgUiAxMSAwIFIgMTMgMCBSIF0KPj4KZW5kb2JqCjMgMCBvYmoKPDwKL1R5cGUgL0NhdGFs"
            "b2cKL1BhZ2VzIDIgMCBSCj4+CmVuZG9iago0IDAgb2JqCjw8Ci9UeXBlIC9QYWdlCi9NZWRpYUJveCBbIDAgMCA2MTIgNzkyIF0KL1Jlc291"
            "cmNlcyA8PAovRm9udCA8PAovRjEgNSAwIFIKPj4KPj4KL0NvbnRlbnRzIDYgMCBSCi9QYXJlbnQgMiAwIFIKPj4KZW5kb2JqCjUgMCBvYmoK"
            "PDwKL1R5cGUgL0ZvbnQKL1N1YnR5cGUgL1R5cGUxCi9CYXNlRm9udCAvSGVsdmV0aWNhCi9FbmNvZGluZyAvV2luQW5zaUVuY29kaW5nCj4+"
            "CmVuZG9iago2IDAgb2JqCjw8Ci9MZW5ndGggMzgKPj4Kc3RyZWFtCkJUIC9GMSAxMiBUZiA3MiA3MjAgVGQgKFNheWZhIDUpIFRqIEVUCmVu"
            "ZHN0cmVhbQplbmRvYmoKNyAwIG9iago8PAovVHlwZSAvUGFnZQovTWVkaWFCb3ggWyAwIDAgNjEyIDc5MiBdCi9SZXNvdXJjZXMgPDwKL0Zv"
            "bnQgPDwKL0YxIDUgMCBSCj4+Cj4+Ci9Db250ZW50cyA4IDAgUgovUGFyZW50IDIgMCBSCj4+CmVuZG9iago4IDAgb2JqCjw8Ci9MZW5ndGgg"
            "MzgKPj4Kc3RyZWFtCkJUIC9GMSAxMiBUZiA3MiA3MjAgVGQgKFNheWZhIDYpIFRqIEVUCmVuZHN0cmVhbQplbmRvYmoKOSAwIG9iago8PAov"
            "VHlwZSAvUGFnZQovTWVkaWFCb3ggWyAwIDAgNjEyIDc5MiBdCi9SZXNvdXJjZXMgPDwKL0ZvbnQgPDwKL0YxIDUgMCBSCj4+Cj4+Ci9Db250"
            "ZW50cyAxMCAwIFIKL1BhcmVudCAyIDAgUgo+PgplbmRvYmoKMTAgMCBvYmoKPDwKL0xlbmd0aCAzOAo+PgpzdHJlYW0KQlQgL0YxIDEyIFRm"
            "IDcyIDcyMCBUZCAoU2F5ZmEgNykgVGogRVQKZW5kc3RyZWFtCmVuZG9iagoxMSAwIG9iago8PAovVHlwZSAvUGFnZQovTWVkaWFCb3ggWyAw"
            "IDAgNjEyIDc5MiBdCi9SZXNvdXJjZXMgPDwKL0ZvbnQgPDwKL0YxIDUgMCBSCj4+Cj4+Ci9Db250ZW50cyAxMiAwIFIKL1BhcmVudCAyIDAg"
            "Ugo+PgplbmRvYmoKMTIgMCBvYmoKPDwKL0xlbmd0aCAzOAo+PgpzdHJlYW0KQlQgL0YxIDEyIFRmIDcyIDcyMCBUZCAoU2F5ZmEgOCkgVGog"
            "RVQKZW5kc3RyZWFtCmVuZG9iagoxMyAwIG9iago8PAovVHlwZSAvUGFnZQovTWVkaWFCb3ggWyAwIDAgNjEyIDc5MiBdCi9SZXNvdXJjZXMg"
            "PDwKL0ZvbnQgPDwKL0YxIDUgMCBSCj4+Cj4+Ci9Db250ZW50cyAxNCAwIFIKL1BhcmVudCAyIDAgUgo+PgplbmRvYmoKMTQgMCBvYmoKPDwK"
            "L0xlbmd0aCAzOAo+PgpzdHJlYW0KQlQgL0YxIDEyIFRmIDcyIDcyMCBUZCAoU2F5ZmEgOSkgVGogRVQKZW5kc3RyZWFtCmVuZG9iagp4cmVm"
            "CjAgMTUKMDAwMDAwMDAwMCA2NTUzNSBmIAowMDAwMDAwMDE1IDAwMDAwIG4gCjAwMDAwMDAwNTQgMDAwMDAgbiAKMDAwMDAwMDEzOSAwMDAw"
            "MCBuIAowMDAwMDAwMTg4IDAwMDAwIG4gCjAwMDAwMDAzMTYgMDAwMDAgbiAKMDAwMDAwMDQxMyAwMDAwMCBuIAowMDAwMDAwNTAxIDAwMDAw"
            "IG4gCjAwMDAwMDA2MjkgMDAwMDAgbiAKMDAwMDAwMDcxNyAwMDAwMCBuIAowMDAwMDAwODQ2IDAwMDAwIG4gCjAwMDAwMDA5MzUgMDAwMDAg"
            "biAKMDAwMDAwMTA2NSAwMDAwMCBuIAowMDAwMDAxMTU0IDAwMDAwIG4gCjAwMDAwMDEyODQgMDAwMDAgbiAKdHJhaWxlcgo8PAovU2l6ZSAx"
            "NQovUm9vdCAzIDAgUgovSW5mbyAxIDAgUgo+PgpzdGFydHhyZWYKMTM3MwolJUVPRgo="
        ),
        (
            "JVBERi0xLjQKJeLjz9MKMSAwIG9iago8PAovUHJvZHVjZXIgKHB5cGRmKQo+PgplbmRvYmoKMiAwIG9iago8PAovVHlwZSAvUGFnZXMKL0Nv"
            "dW50IDEKL0tpZHMgWyA0IDAgUiBdCj4+CmVuZG9iagozIDAgb2JqCjw8Ci9UeXBlIC9DYXRhbG9nCi9QYWdlcyAyIDAgUgo+PgplbmRvYmoK"
            "NCAwIG9iago8PAovVHlwZSAvUGFnZQovTWVkaWFCb3ggWyAwIDAgNjEyIDc5MiBdCi9SZXNvdXJjZXMgPDwKL0ZvbnQgPDwKL0YxIDUgMCBS"
            "Cj4+Cj4+Ci9Db250ZW50cyA2IDAgUgovUGFyZW50IDIgMCBSCj4+CmVuZG9iago1IDAgb2JqCjw8Ci9UeXBlIC9Gb250Ci9TdWJ0eXBlIC9U"
            "eXBlMQovQmFzZUZvbnQgL0hlbHZldGljYQovRW5jb2RpbmcgL1dpbkFuc2lFbmNvZGluZwo+PgplbmRvYmoKNiAwIG9iago8PAovTGVuZ3Ro"
            "IDM5Cj4+CnN0cmVhbQpCVCAvRjEgMTIgVGYgNzIgNzIwIFRkIChTYXlmYSAxMCkgVGogRVQKZW5kc3RyZWFtCmVuZG9iagp4cmVmCjAgNwow"
            "MDAwMDAwMDAwIDY1NTM1IGYgCjAwMDAwMDAwMTUgMDAwMDAgbiAKMDAwMDAwMDA1NCAwMDAwMCBuIAowMDAwMDAwMTEzIDAwMDAwIG4gCjAw"
            "MDAwMDAxNjIgMDAwMDAgbiAKMDAwMDAwMDI5MCAwMDAwMCBuIAowMDAwMDAwMzg3IDAwMDAwIG4gCnRyYWlsZXIKPDwKL1NpemUgNwovUm9v"
            "dCAzIDAgUgovSW5mbyAxIDAgUgo+PgpzdGFydHhyZWYKNDc2CiUlRU9GCg=="
        ),
    ],
    "page-bounds-last": [
        (
            "JVBERi0xLjQKJeLjz9MKMSAwIG9iago8PAovUHJvZHVjZXIgKHB5cGRmKQo+PgplbmRvYmoKMiAwIG9iago8PAovVHlwZSAvUGFnZXMKL0Nv"
            "dW50IDEKL0tpZHMgWyA0IDAgUiBdCj4+CmVuZG9iagozIDAgb2JqCjw8Ci9UeXBlIC9DYXRhbG9nCi9QYWdlcyAyIDAgUgo+PgplbmRvYmoK"
            "NCAwIG9iago8PAovVHlwZSAvUGFnZQovTWVkaWFCb3ggWyAwIDAgNTk1LjUgODQyIF0KL1Jlc291cmNlcyA8PAovRm9udCA8PAovRjEgNSAw"
            "IFIKPj4KPj4KL0NvbnRlbnRzIDYgMCBSCi9QYXJlbnQgMiAwIFIKPj4KZW5kb2JqCjUgMCBvYmoKPDwKL1R5cGUgL0ZvbnQKL1N1YnR5cGUg"
            "L1R5cGUxCi9CYXNlRm9udCAvSGVsdmV0aWNhCi9FbmNvZGluZyAvV2luQW5zaUVuY29kaW5nCj4+CmVuZG9iago2IDAgb2JqCjw8Ci9MZW5n"
            "dGggMzgKPj4Kc3RyZWFtCkJUIC9GMSAxMiBUZiA3MiA3MjAgVGQgKEtlc2lybGkpIFRqIEVUCmVuZHN0cmVhbQplbmRvYmoKeHJlZgowIDcK"
            "MDAwMDAwMDAwMCA2NTUzNSBmIAowMDAwMDAwMDE1IDAwMDAwIG4gCjAwMDAwMDAwNTQgMDAwMDAgbiAKMDAwMDAwMDExMyAwMDAwMCBuIAow"
            "MDAwMDAwMTYyIDAwMDAwIG4gCjAwMDAwMDAyOTIgMDAwMDAgbiAKMDAwMDAwMDM4OSAwMDAwMCBuIAp0cmFpbGVyCjw8Ci9TaXplIDcKL1Jv"
            "b3QgMyAwIFIKL0luZm8gMSAwIFIKPj4Kc3RhcnR4cmVmCjQ3NwolJUVPRgo="
        ),
    ],
    "ranges-length-100": [
        (
            "JVBERi0xLjQKJeLjz9MKMSAwIG9iago8PAovUHJvZHVjZXIgKHB5cGRmKQo+PgplbmRvYmoKMiAwIG9iago8PAovVHlwZSAvUGFnZXMKL0Nv"
            "dW50IDEKL0tpZHMgWyA0IDAgUiBdCj4+CmVuZG9iagozIDAgb2JqCjw8Ci9UeXBlIC9DYXRhbG9nCi9QYWdlcyAyIDAgUgo+PgplbmRvYmoK"
            "NCAwIG9iago8PAovVHlwZSAvUGFnZQovTWVkaWFCb3ggWyAwIDAgNjEyIDc5MiBdCi9SZXNvdXJjZXMgPDwKL0ZvbnQgPDwKL0YxIDUgMCBS"
            "Cj4+Cj4+Ci9Db250ZW50cyA2IDAgUgovUGFyZW50IDIgMCBSCj4+CmVuZG9iago1IDAgb2JqCjw8Ci9UeXBlIC9Gb250Ci9TdWJ0eXBlIC9U"
            "eXBlMQovQmFzZUZvbnQgL0hlbHZldGljYQovRW5jb2RpbmcgL1dpbkFuc2lFbmNvZGluZwo+PgplbmRvYmoKNiAwIG9iago8PAovTGVuZ3Ro"
            "IDM4Cj4+CnN0cmVhbQpCVCAvRjEgMTIgVGYgNzIgNzIwIFRkIChTYXlmYSAxKSBUaiBFVAplbmRzdHJlYW0KZW5kb2JqCnhyZWYKMCA3CjAw"
            "MDAwMDAwMDAgNjU1MzUgZiAKMDAwMDAwMDAxNSAwMDAwMCBuIAowMDAwMDAwMDU0IDAwMDAwIG4gCjAwMDAwMDAxMTMgMDAwMDAgbiAKMDAw"
            "MDAwMDE2MiAwMDAwMCBuIAowMDAwMDAwMjkwIDAwMDAwIG4gCjAwMDAwMDAzODcgMDAwMDAgbiAKdHJhaWxlcgo8PAovU2l6ZSA3Ci9Sb290"
            "IDMgMCBSCi9JbmZvIDEgMCBSCj4+CnN0YXJ0eHJlZgo0NzUKJSVFT0YK"
        ),
        (
            "JVBERi0xLjQKJeLjz9MKMSAwIG9iago8PAovUHJvZHVjZXIgKHB5cGRmKQo+PgplbmRvYmoKMiAwIG9iago8PAovVHlwZSAvUGFnZXMKL0Nv"
            "dW50IDEKL0tpZHMgWyA0IDAgUiBdCj4+CmVuZG9iagozIDAgb2JqCjw8Ci9UeXBlIC9DYXRhbG9nCi9QYWdlcyAyIDAgUgo+PgplbmRvYmoK"
            "NCAwIG9iago8PAovVHlwZSAvUGFnZQovTWVkaWFCb3ggWyAwIDAgNjEyIDc5MiBdCi9SZXNvdXJjZXMgPDwKL0ZvbnQgPDwKL0YxIDUgMCBS"
            "Cj4+Cj4+Ci9Db250ZW50cyA2IDAgUgovUGFyZW50IDIgMCBSCj4+CmVuZG9iago1IDAgb2JqCjw8Ci9UeXBlIC9Gb250Ci9TdWJ0eXBlIC9U"
            "eXBlMQovQmFzZUZvbnQgL0hlbHZldGljYQovRW5jb2RpbmcgL1dpbkFuc2lFbmNvZGluZwo+PgplbmRvYmoKNiAwIG9iago8PAovTGVuZ3Ro"
            "IDM4Cj4+CnN0cmVhbQpCVCAvRjEgMTIgVGYgNzIgNzIwIFRkIChTYXlmYSAyKSBUaiBFVAplbmRzdHJlYW0KZW5kb2JqCnhyZWYKMCA3CjAw"
            "MDAwMDAwMDAgNjU1MzUgZiAKMDAwMDAwMDAxNSAwMDAwMCBuIAowMDAwMDAwMDU0IDAwMDAwIG4gCjAwMDAwMDAxMTMgMDAwMDAgbiAKMDAw"
            "MDAwMDE2MiAwMDAwMCBuIAowMDAwMDAwMjkwIDAwMDAwIG4gCjAwMDAwMDAzODcgMDAwMDAgbiAKdHJhaWxlcgo8PAovU2l6ZSA3Ci9Sb290"
            "IDMgMCBSCi9JbmZvIDEgMCBSCj4+CnN0YXJ0eHJlZgo0NzUKJSVFT0YK"
        ),
        (
            "JVBERi0xLjQKJeLjz9MKMSAwIG9iago8PAovUHJvZHVjZXIgKHB5cGRmKQo+PgplbmRvYmoKMiAwIG9iago8PAovVHlwZSAvUGFnZXMKL0Nv"
            "dW50IDEKL0tpZHMgWyA0IDAgUiBdCj4+CmVuZG9iagozIDAgb2JqCjw8Ci9UeXBlIC9DYXRhbG9nCi9QYWdlcyAyIDAgUgo+PgplbmRvYmoK"
            "NCAwIG9iago8PAovVHlwZSAvUGFnZQovTWVkaWFCb3ggWyAwIDAgNjEyIDc5MiBdCi9SZXNvdXJjZXMgPDwKL0ZvbnQgPDwKL0YxIDUgMCBS"
            "Cj4+Cj4+Ci9Db250ZW50cyA2IDAgUgovUGFyZW50IDIgMCBSCj4+CmVuZG9iago1IDAgb2JqCjw8Ci9UeXBlIC9Gb250Ci9TdWJ0eXBlIC9U"
            "eXBlMQovQmFzZUZvbnQgL0hlbHZldGljYQovRW5jb2RpbmcgL1dpbkFuc2lFbmNvZGluZwo+PgplbmRvYmoKNiAwIG9iago8PAovTGVuZ3Ro"
            "IDM4Cj4+CnN0cmVhbQpCVCAvRjEgMTIgVGYgNzIgNzIwIFRkIChTYXlmYSAzKSBUaiBFVAplbmRzdHJlYW0KZW5kb2JqCnhyZWYKMCA3CjAw"
            "MDAwMDAwMDAgNjU1MzUgZiAKMDAwMDAwMDAxNSAwMDAwMCBuIAowMDAwMDAwMDU0IDAwMDAwIG4gCjAwMDAwMDAxMTMgMDAwMDAgbiAKMDAw"
            "MDAwMDE2MiAwMDAwMCBuIAowMDAwMDAwMjkwIDAwMDAwIG4gCjAwMDAwMDAzODcgMDAwMDAgbiAKdHJhaWxlcgo8PAovU2l6ZSA3Ci9Sb290"
            "IDMgMCBSCi9JbmZvIDEgMCBSCj4+CnN0YXJ0eHJlZgo0NzUKJSVFT0YK"
        ),
        (
            "JVBERi0xLjQKJeLjz9MKMSAwIG9iago8PAovUHJvZHVjZXIgKHB5cGRmKQo+PgplbmRvYmoKMiAwIG9iago8PAovVHlwZSAvUGFnZXMKL0Nv"
            "dW50IDEKL0tpZHMgWyA0IDAgUiBdCj4+CmVuZG9iagozIDAgb2JqCjw8Ci9UeXBlIC9DYXRhbG9nCi9QYWdlcyAyIDAgUgo+PgplbmRvYmoK"
            "NCAwIG9iago8PAovVHlwZSAvUGFnZQovTWVkaWFCb3ggWyAwIDAgNjEyIDc5MiBdCi9SZXNvdXJjZXMgPDwKL0ZvbnQgPDwKL0YxIDUgMCBS"
            "Cj4+Cj4+Ci9Db250ZW50cyA2IDAgUgovUGFyZW50IDIgMCBSCj4+CmVuZG9iago1IDAgb2JqCjw8Ci9UeXBlIC9Gb250Ci9TdWJ0eXBlIC9U"
            "eXBlMQovQmFzZUZvbnQgL0hlbHZldGljYQovRW5jb2RpbmcgL1dpbkFuc2lFbmNvZGluZwo+PgplbmRvYmoKNiAwIG9iago8PAovTGVuZ3Ro"
            "IDM4Cj4+CnN0cmVhbQpCVCAvRjEgMTIgVGYgNzIgNzIwIFRkIChTYXlmYSA0KSBUaiBFVAplbmRzdHJlYW0KZW5kb2JqCnhyZWYKMCA3CjAw"
            "MDAwMDAwMDAgNjU1MzUgZiAKMDAwMDAwMDAxNSAwMDAwMCBuIAowMDAwMDAwMDU0IDAwMDAwIG4gCjAwMDAwMDAxMTMgMDAwMDAgbiAKMDAw"
            "MDAwMDE2MiAwMDAwMCBuIAowMDAwMDAwMjkwIDAwMDAwIG4gCjAwMDAwMDAzODcgMDAwMDAgbiAKdHJhaWxlcgo8PAovU2l6ZSA3Ci9Sb290"
            "IDMgMCBSCi9JbmZvIDEgMCBSCj4+CnN0YXJ0eHJlZgo0NzUKJSVFT0YK"
        ),
        (
            "JVBERi0xLjQKJeLjz9MKMSAwIG9iago8PAovUHJvZHVjZXIgKHB5cGRmKQo+PgplbmRvYmoKMiAwIG9iago8PAovVHlwZSAvUGFnZXMKL0Nv"
            "dW50IDEKL0tpZHMgWyA0IDAgUiBdCj4+CmVuZG9iagozIDAgb2JqCjw8Ci9UeXBlIC9DYXRhbG9nCi9QYWdlcyAyIDAgUgo+PgplbmRvYmoK"
            "NCAwIG9iago8PAovVHlwZSAvUGFnZQovTWVkaWFCb3ggWyAwIDAgNjEyIDc5MiBdCi9SZXNvdXJjZXMgPDwKL0ZvbnQgPDwKL0YxIDUgMCBS"
            "Cj4+Cj4+Ci9Db250ZW50cyA2IDAgUgovUGFyZW50IDIgMCBSCj4+CmVuZG9iago1IDAgb2JqCjw8Ci9UeXBlIC9Gb250Ci9TdWJ0eXBlIC9U"
            "eXBlMQovQmFzZUZvbnQgL0hlbHZldGljYQovRW5jb2RpbmcgL1dpbkFuc2lFbmNvZGluZwo+PgplbmRvYmoKNiAwIG9iago8PAovTGVuZ3Ro"
            "IDM4Cj4+CnN0cmVhbQpCVCAvRjEgMTIgVGYgNzIgNzIwIFRkIChTYXlmYSA1KSBUaiBFVAplbmRzdHJlYW0KZW5kb2JqCnhyZWYKMCA3CjAw"
            "MDAwMDAwMDAgNjU1MzUgZiAKMDAwMDAwMDAxNSAwMDAwMCBuIAowMDAwMDAwMDU0IDAwMDAwIG4gCjAwMDAwMDAxMTMgMDAwMDAgbiAKMDAw"
            "MDAwMDE2MiAwMDAwMCBuIAowMDAwMDAwMjkwIDAwMDAwIG4gCjAwMDAwMDAzODcgMDAwMDAgbiAKdHJhaWxlcgo8PAovU2l6ZSA3Ci9Sb290"
            "IDMgMCBSCi9JbmZvIDEgMCBSCj4+CnN0YXJ0eHJlZgo0NzUKJSVFT0YK"
        ),
        (
            "JVBERi0xLjQKJeLjz9MKMSAwIG9iago8PAovUHJvZHVjZXIgKHB5cGRmKQo+PgplbmRvYmoKMiAwIG9iago8PAovVHlwZSAvUGFnZXMKL0Nv"
            "dW50IDEKL0tpZHMgWyA0IDAgUiBdCj4+CmVuZG9iagozIDAgb2JqCjw8Ci9UeXBlIC9DYXRhbG9nCi9QYWdlcyAyIDAgUgo+PgplbmRvYmoK"
            "NCAwIG9iago8PAovVHlwZSAvUGFnZQovTWVkaWFCb3ggWyAwIDAgNjEyIDc5MiBdCi9SZXNvdXJjZXMgPDwKL0ZvbnQgPDwKL0YxIDUgMCBS"
            "Cj4+Cj4+Ci9Db250ZW50cyA2IDAgUgovUGFyZW50IDIgMCBSCj4+CmVuZG9iago1IDAgb2JqCjw8Ci9UeXBlIC9Gb250Ci9TdWJ0eXBlIC9U"
            "eXBlMQovQmFzZUZvbnQgL0hlbHZldGljYQovRW5jb2RpbmcgL1dpbkFuc2lFbmNvZGluZwo+PgplbmRvYmoKNiAwIG9iago8PAovTGVuZ3Ro"
            "IDM4Cj4+CnN0cmVhbQpCVCAvRjEgMTIgVGYgNzIgNzIwIFRkIChTYXlmYSA2KSBUaiBFVAplbmRzdHJlYW0KZW5kb2JqCnhyZWYKMCA3CjAw"
            "MDAwMDAwMDAgNjU1MzUgZiAKMDAwMDAwMDAxNSAwMDAwMCBuIAowMDAwMDAwMDU0IDAwMDAwIG4gCjAwMDAwMDAxMTMgMDAwMDAgbiAKMDAw"
            "MDAwMDE2MiAwMDAwMCBuIAowMDAwMDAwMjkwIDAwMDAwIG4gCjAwMDAwMDAzODcgMDAwMDAgbiAKdHJhaWxlcgo8PAovU2l6ZSA3Ci9Sb290"
            "IDMgMCBSCi9JbmZvIDEgMCBSCj4+CnN0YXJ0eHJlZgo0NzUKJSVFT0YK"
        ),
        (
            "JVBERi0xLjQKJeLjz9MKMSAwIG9iago8PAovUHJvZHVjZXIgKHB5cGRmKQo+PgplbmRvYmoKMiAwIG9iago8PAovVHlwZSAvUGFnZXMKL0Nv"
            "dW50IDEKL0tpZHMgWyA0IDAgUiBdCj4+CmVuZG9iagozIDAgb2JqCjw8Ci9UeXBlIC9DYXRhbG9nCi9QYWdlcyAyIDAgUgo+PgplbmRvYmoK"
            "NCAwIG9iago8PAovVHlwZSAvUGFnZQovTWVkaWFCb3ggWyAwIDAgNjEyIDc5MiBdCi9SZXNvdXJjZXMgPDwKL0ZvbnQgPDwKL0YxIDUgMCBS"
            "Cj4+Cj4+Ci9Db250ZW50cyA2IDAgUgovUGFyZW50IDIgMCBSCj4+CmVuZG9iago1IDAgb2JqCjw8Ci9UeXBlIC9Gb250Ci9TdWJ0eXBlIC9U"
            "eXBlMQovQmFzZUZvbnQgL0hlbHZldGljYQovRW5jb2RpbmcgL1dpbkFuc2lFbmNvZGluZwo+PgplbmRvYmoKNiAwIG9iago8PAovTGVuZ3Ro"
            "IDM4Cj4+CnN0cmVhbQpCVCAvRjEgMTIgVGYgNzIgNzIwIFRkIChTYXlmYSA3KSBUaiBFVAplbmRzdHJlYW0KZW5kb2JqCnhyZWYKMCA3CjAw"
            "MDAwMDAwMDAgNjU1MzUgZiAKMDAwMDAwMDAxNSAwMDAwMCBuIAowMDAwMDAwMDU0IDAwMDAwIG4gCjAwMDAwMDAxMTMgMDAwMDAgbiAKMDAw"
            "MDAwMDE2MiAwMDAwMCBuIAowMDAwMDAwMjkwIDAwMDAwIG4gCjAwMDAwMDAzODcgMDAwMDAgbiAKdHJhaWxlcgo8PAovU2l6ZSA3Ci9Sb290"
            "IDMgMCBSCi9JbmZvIDEgMCBSCj4+CnN0YXJ0eHJlZgo0NzUKJSVFT0YK"
        ),
        (
            "JVBERi0xLjQKJeLjz9MKMSAwIG9iago8PAovUHJvZHVjZXIgKHB5cGRmKQo+PgplbmRvYmoKMiAwIG9iago8PAovVHlwZSAvUGFnZXMKL0Nv"
            "dW50IDEKL0tpZHMgWyA0IDAgUiBdCj4+CmVuZG9iagozIDAgb2JqCjw8Ci9UeXBlIC9DYXRhbG9nCi9QYWdlcyAyIDAgUgo+PgplbmRvYmoK"
            "NCAwIG9iago8PAovVHlwZSAvUGFnZQovTWVkaWFCb3ggWyAwIDAgNjEyIDc5MiBdCi9SZXNvdXJjZXMgPDwKL0ZvbnQgPDwKL0YxIDUgMCBS"
            "Cj4+Cj4+Ci9Db250ZW50cyA2IDAgUgovUGFyZW50IDIgMCBSCj4+CmVuZG9iago1IDAgb2JqCjw8Ci9UeXBlIC9Gb250Ci9TdWJ0eXBlIC9U"
            "eXBlMQovQmFzZUZvbnQgL0hlbHZldGljYQovRW5jb2RpbmcgL1dpbkFuc2lFbmNvZGluZwo+PgplbmRvYmoKNiAwIG9iago8PAovTGVuZ3Ro"
            "IDM4Cj4+CnN0cmVhbQpCVCAvRjEgMTIgVGYgNzIgNzIwIFRkIChTYXlmYSA4KSBUaiBFVAplbmRzdHJlYW0KZW5kb2JqCnhyZWYKMCA3CjAw"
            "MDAwMDAwMDAgNjU1MzUgZiAKMDAwMDAwMDAxNSAwMDAwMCBuIAowMDAwMDAwMDU0IDAwMDAwIG4gCjAwMDAwMDAxMTMgMDAwMDAgbiAKMDAw"
            "MDAwMDE2MiAwMDAwMCBuIAowMDAwMDAwMjkwIDAwMDAwIG4gCjAwMDAwMDAzODcgMDAwMDAgbiAKdHJhaWxlcgo8PAovU2l6ZSA3Ci9Sb290"
            "IDMgMCBSCi9JbmZvIDEgMCBSCj4+CnN0YXJ0eHJlZgo0NzUKJSVFT0YK"
        ),
        (
            "JVBERi0xLjQKJeLjz9MKMSAwIG9iago8PAovUHJvZHVjZXIgKHB5cGRmKQo+PgplbmRvYmoKMiAwIG9iago8PAovVHlwZSAvUGFnZXMKL0Nv"
            "dW50IDEKL0tpZHMgWyA0IDAgUiBdCj4+CmVuZG9iagozIDAgb2JqCjw8Ci9UeXBlIC9DYXRhbG9nCi9QYWdlcyAyIDAgUgo+PgplbmRvYmoK"
            "NCAwIG9iago8PAovVHlwZSAvUGFnZQovTWVkaWFCb3ggWyAwIDAgNjEyIDc5MiBdCi9SZXNvdXJjZXMgPDwKL0ZvbnQgPDwKL0YxIDUgMCBS"
            "Cj4+Cj4+Ci9Db250ZW50cyA2IDAgUgovUGFyZW50IDIgMCBSCj4+CmVuZG9iago1IDAgb2JqCjw8Ci9UeXBlIC9Gb250Ci9TdWJ0eXBlIC9U"
            "eXBlMQovQmFzZUZvbnQgL0hlbHZldGljYQovRW5jb2RpbmcgL1dpbkFuc2lFbmNvZGluZwo+PgplbmRvYmoKNiAwIG9iago8PAovTGVuZ3Ro"
            "IDM4Cj4+CnN0cmVhbQpCVCAvRjEgMTIgVGYgNzIgNzIwIFRkIChTYXlmYSA5KSBUaiBFVAplbmRzdHJlYW0KZW5kb2JqCnhyZWYKMCA3CjAw"
            "MDAwMDAwMDAgNjU1MzUgZiAKMDAwMDAwMDAxNSAwMDAwMCBuIAowMDAwMDAwMDU0IDAwMDAwIG4gCjAwMDAwMDAxMTMgMDAwMDAgbiAKMDAw"
            "MDAwMDE2MiAwMDAwMCBuIAowMDAwMDAwMjkwIDAwMDAwIG4gCjAwMDAwMDAzODcgMDAwMDAgbiAKdHJhaWxlcgo8PAovU2l6ZSA3Ci9Sb290"
            "IDMgMCBSCi9JbmZvIDEgMCBSCj4+CnN0YXJ0eHJlZgo0NzUKJSVFT0YK"
        ),
        (
            "JVBERi0xLjQKJeLjz9MKMSAwIG9iago8PAovUHJvZHVjZXIgKHB5cGRmKQo+PgplbmRvYmoKMiAwIG9iago8PAovVHlwZSAvUGFnZXMKL0Nv"
            "dW50IDEKL0tpZHMgWyA0IDAgUiBdCj4+CmVuZG9iagozIDAgb2JqCjw8Ci9UeXBlIC9DYXRhbG9nCi9QYWdlcyAyIDAgUgo+PgplbmRvYmoK"
            "NCAwIG9iago8PAovVHlwZSAvUGFnZQovTWVkaWFCb3ggWyAwIDAgNjEyIDc5MiBdCi9SZXNvdXJjZXMgPDwKL0ZvbnQgPDwKL0YxIDUgMCBS"
            "Cj4+Cj4+Ci9Db250ZW50cyA2IDAgUgovUGFyZW50IDIgMCBSCj4+CmVuZG9iago1IDAgb2JqCjw8Ci9UeXBlIC9Gb250Ci9TdWJ0eXBlIC9U"
            "eXBlMQovQmFzZUZvbnQgL0hlbHZldGljYQovRW5jb2RpbmcgL1dpbkFuc2lFbmNvZGluZwo+PgplbmRvYmoKNiAwIG9iago8PAovTGVuZ3Ro"
            "IDM5Cj4+CnN0cmVhbQpCVCAvRjEgMTIgVGYgNzIgNzIwIFRkIChTYXlmYSAxMCkgVGogRVQKZW5kc3RyZWFtCmVuZG9iagp4cmVmCjAgNwow"
            "MDAwMDAwMDAwIDY1NTM1IGYgCjAwMDAwMDAwMTUgMDAwMDAgbiAKMDAwMDAwMDA1NCAwMDAwMCBuIAowMDAwMDAwMTEzIDAwMDAwIG4gCjAw"
            "MDAwMDAxNjIgMDAwMDAgbiAKMDAwMDAwMDI5MCAwMDAwMCBuIAowMDAwMDAwMzg3IDAwMDAwIG4gCnRyYWlsZXIKPDwKL1NpemUgNwovUm9v"
            "dCAzIDAgUgovSW5mbyAxIDAgUgo+PgpzdGFydHhyZWYKNDc2CiUlRU9GCg=="
        ),
        (
            "JVBERi0xLjQKJeLjz9MKMSAwIG9iago8PAovUHJvZHVjZXIgKHB5cGRmKQo+PgplbmRvYmoKMiAwIG9iago8PAovVHlwZSAvUGFnZXMKL0Nv"
            "dW50IDEKL0tpZHMgWyA0IDAgUiBdCj4+CmVuZG9iagozIDAgb2JqCjw8Ci9UeXBlIC9DYXRhbG9nCi9QYWdlcyAyIDAgUgo+PgplbmRvYmoK"
            "NCAwIG9iago8PAovVHlwZSAvUGFnZQovTWVkaWFCb3ggWyAwIDAgNjEyIDc5MiBdCi9SZXNvdXJjZXMgPDwKL0ZvbnQgPDwKL0YxIDUgMCBS"
            "Cj4+Cj4+Ci9Db250ZW50cyA2IDAgUgovUGFyZW50IDIgMCBSCj4+CmVuZG9iago1IDAgb2JqCjw8Ci9UeXBlIC9Gb250Ci9TdWJ0eXBlIC9U"
            "eXBlMQovQmFzZUZvbnQgL0hlbHZldGljYQovRW5jb2RpbmcgL1dpbkFuc2lFbmNvZGluZwo+PgplbmRvYmoKNiAwIG9iago8PAovTGVuZ3Ro"
            "IDM4Cj4+CnN0cmVhbQpCVCAvRjEgMTIgVGYgNzIgNzIwIFRkIChTYXlmYSAxKSBUaiBFVAplbmRzdHJlYW0KZW5kb2JqCnhyZWYKMCA3CjAw"
            "MDAwMDAwMDAgNjU1MzUgZiAKMDAwMDAwMDAxNSAwMDAwMCBuIAowMDAwMDAwMDU0IDAwMDAwIG4gCjAwMDAwMDAxMTMgMDAwMDAgbiAKMDAw"
            "MDAwMDE2MiAwMDAwMCBuIAowMDAwMDAwMjkwIDAwMDAwIG4gCjAwMDAwMDAzODcgMDAwMDAgbiAKdHJhaWxlcgo8PAovU2l6ZSA3Ci9Sb290"
            "IDMgMCBSCi9JbmZvIDEgMCBSCj4+CnN0YXJ0eHJlZgo0NzUKJSVFT0YK"
        ),
        (
            "JVBERi0xLjQKJeLjz9MKMSAwIG9iago8PAovUHJvZHVjZXIgKHB5cGRmKQo+PgplbmRvYmoKMiAwIG9iago8PAovVHlwZSAvUGFnZXMKL0Nv"
            "dW50IDEKL0tpZHMgWyA0IDAgUiBdCj4+CmVuZG9iagozIDAgb2JqCjw8Ci9UeXBlIC9DYXRhbG9nCi9QYWdlcyAyIDAgUgo+PgplbmRvYmoK"
            "NCAwIG9iago8PAovVHlwZSAvUGFnZQovTWVkaWFCb3ggWyAwIDAgNjEyIDc5MiBdCi9SZXNvdXJjZXMgPDwKL0ZvbnQgPDwKL0YxIDUgMCBS"
            "Cj4+Cj4+Ci9Db250ZW50cyA2IDAgUgovUGFyZW50IDIgMCBSCj4+CmVuZG9iago1IDAgb2JqCjw8Ci9UeXBlIC9Gb250Ci9TdWJ0eXBlIC9U"
            "eXBlMQovQmFzZUZvbnQgL0hlbHZldGljYQovRW5jb2RpbmcgL1dpbkFuc2lFbmNvZGluZwo+PgplbmRvYmoKNiAwIG9iago8PAovTGVuZ3Ro"
            "IDM4Cj4+CnN0cmVhbQpCVCAvRjEgMTIgVGYgNzIgNzIwIFRkIChTYXlmYSAyKSBUaiBFVAplbmRzdHJlYW0KZW5kb2JqCnhyZWYKMCA3CjAw"
            "MDAwMDAwMDAgNjU1MzUgZiAKMDAwMDAwMDAxNSAwMDAwMCBuIAowMDAwMDAwMDU0IDAwMDAwIG4gCjAwMDAwMDAxMTMgMDAwMDAgbiAKMDAw"
            "MDAwMDE2MiAwMDAwMCBuIAowMDAwMDAwMjkwIDAwMDAwIG4gCjAwMDAwMDAzODcgMDAwMDAgbiAKdHJhaWxlcgo8PAovU2l6ZSA3Ci9Sb290"
            "IDMgMCBSCi9JbmZvIDEgMCBSCj4+CnN0YXJ0eHJlZgo0NzUKJSVFT0YK"
        ),
        (
            "JVBERi0xLjQKJeLjz9MKMSAwIG9iago8PAovUHJvZHVjZXIgKHB5cGRmKQo+PgplbmRvYmoKMiAwIG9iago8PAovVHlwZSAvUGFnZXMKL0Nv"
            "dW50IDEKL0tpZHMgWyA0IDAgUiBdCj4+CmVuZG9iagozIDAgb2JqCjw8Ci9UeXBlIC9DYXRhbG9nCi9QYWdlcyAyIDAgUgo+PgplbmRvYmoK"
            "NCAwIG9iago8PAovVHlwZSAvUGFnZQovTWVkaWFCb3ggWyAwIDAgNjEyIDc5MiBdCi9SZXNvdXJjZXMgPDwKL0ZvbnQgPDwKL0YxIDUgMCBS"
            "Cj4+Cj4+Ci9Db250ZW50cyA2IDAgUgovUGFyZW50IDIgMCBSCj4+CmVuZG9iago1IDAgb2JqCjw8Ci9UeXBlIC9Gb250Ci9TdWJ0eXBlIC9U"
            "eXBlMQovQmFzZUZvbnQgL0hlbHZldGljYQovRW5jb2RpbmcgL1dpbkFuc2lFbmNvZGluZwo+PgplbmRvYmoKNiAwIG9iago8PAovTGVuZ3Ro"
            "IDM4Cj4+CnN0cmVhbQpCVCAvRjEgMTIgVGYgNzIgNzIwIFRkIChTYXlmYSAzKSBUaiBFVAplbmRzdHJlYW0KZW5kb2JqCnhyZWYKMCA3CjAw"
            "MDAwMDAwMDAgNjU1MzUgZiAKMDAwMDAwMDAxNSAwMDAwMCBuIAowMDAwMDAwMDU0IDAwMDAwIG4gCjAwMDAwMDAxMTMgMDAwMDAgbiAKMDAw"
            "MDAwMDE2MiAwMDAwMCBuIAowMDAwMDAwMjkwIDAwMDAwIG4gCjAwMDAwMDAzODcgMDAwMDAgbiAKdHJhaWxlcgo8PAovU2l6ZSA3Ci9Sb290"
            "IDMgMCBSCi9JbmZvIDEgMCBSCj4+CnN0YXJ0eHJlZgo0NzUKJSVFT0YK"
        ),
        (
            "JVBERi0xLjQKJeLjz9MKMSAwIG9iago8PAovUHJvZHVjZXIgKHB5cGRmKQo+PgplbmRvYmoKMiAwIG9iago8PAovVHlwZSAvUGFnZXMKL0Nv"
            "dW50IDEKL0tpZHMgWyA0IDAgUiBdCj4+CmVuZG9iagozIDAgb2JqCjw8Ci9UeXBlIC9DYXRhbG9nCi9QYWdlcyAyIDAgUgo+PgplbmRvYmoK"
            "NCAwIG9iago8PAovVHlwZSAvUGFnZQovTWVkaWFCb3ggWyAwIDAgNjEyIDc5MiBdCi9SZXNvdXJjZXMgPDwKL0ZvbnQgPDwKL0YxIDUgMCBS"
            "Cj4+Cj4+Ci9Db250ZW50cyA2IDAgUgovUGFyZW50IDIgMCBSCj4+CmVuZG9iago1IDAgb2JqCjw8Ci9UeXBlIC9Gb250Ci9TdWJ0eXBlIC9U"
            "eXBlMQovQmFzZUZvbnQgL0hlbHZldGljYQovRW5jb2RpbmcgL1dpbkFuc2lFbmNvZGluZwo+PgplbmRvYmoKNiAwIG9iago8PAovTGVuZ3Ro"
            "IDM4Cj4+CnN0cmVhbQpCVCAvRjEgMTIgVGYgNzIgNzIwIFRkIChTYXlmYSA0KSBUaiBFVAplbmRzdHJlYW0KZW5kb2JqCnhyZWYKMCA3CjAw"
            "MDAwMDAwMDAgNjU1MzUgZiAKMDAwMDAwMDAxNSAwMDAwMCBuIAowMDAwMDAwMDU0IDAwMDAwIG4gCjAwMDAwMDAxMTMgMDAwMDAgbiAKMDAw"
            "MDAwMDE2MiAwMDAwMCBuIAowMDAwMDAwMjkwIDAwMDAwIG4gCjAwMDAwMDAzODcgMDAwMDAgbiAKdHJhaWxlcgo8PAovU2l6ZSA3Ci9Sb290"
            "IDMgMCBSCi9JbmZvIDEgMCBSCj4+CnN0YXJ0eHJlZgo0NzUKJSVFT0YK"
        ),
        (
            "JVBERi0xLjQKJeLjz9MKMSAwIG9iago8PAovUHJvZHVjZXIgKHB5cGRmKQo+PgplbmRvYmoKMiAwIG9iago8PAovVHlwZSAvUGFnZXMKL0Nv"
            "dW50IDEKL0tpZHMgWyA0IDAgUiBdCj4+CmVuZG9iagozIDAgb2JqCjw8Ci9UeXBlIC9DYXRhbG9nCi9QYWdlcyAyIDAgUgo+PgplbmRvYmoK"
            "NCAwIG9iago8PAovVHlwZSAvUGFnZQovTWVkaWFCb3ggWyAwIDAgNjEyIDc5MiBdCi9SZXNvdXJjZXMgPDwKL0ZvbnQgPDwKL0YxIDUgMCBS"
            "Cj4+Cj4+Ci9Db250ZW50cyA2IDAgUgovUGFyZW50IDIgMCBSCj4+CmVuZG9iago1IDAgb2JqCjw8Ci9UeXBlIC9Gb250Ci9TdWJ0eXBlIC9U"
            "eXBlMQovQmFzZUZvbnQgL0hlbHZldGljYQovRW5jb2RpbmcgL1dpbkFuc2lFbmNvZGluZwo+PgplbmRvYmoKNiAwIG9iago8PAovTGVuZ3Ro"
            "IDM4Cj4+CnN0cmVhbQpCVCAvRjEgMTIgVGYgNzIgNzIwIFRkIChTYXlmYSA1KSBUaiBFVAplbmRzdHJlYW0KZW5kb2JqCnhyZWYKMCA3CjAw"
            "MDAwMDAwMDAgNjU1MzUgZiAKMDAwMDAwMDAxNSAwMDAwMCBuIAowMDAwMDAwMDU0IDAwMDAwIG4gCjAwMDAwMDAxMTMgMDAwMDAgbiAKMDAw"
            "MDAwMDE2MiAwMDAwMCBuIAowMDAwMDAwMjkwIDAwMDAwIG4gCjAwMDAwMDAzODcgMDAwMDAgbiAKdHJhaWxlcgo8PAovU2l6ZSA3Ci9Sb290"
            "IDMgMCBSCi9JbmZvIDEgMCBSCj4+CnN0YXJ0eHJlZgo0NzUKJSVFT0YK"
        ),
        (
            "JVBERi0xLjQKJeLjz9MKMSAwIG9iago8PAovUHJvZHVjZXIgKHB5cGRmKQo+PgplbmRvYmoKMiAwIG9iago8PAovVHlwZSAvUGFnZXMKL0Nv"
            "dW50IDEKL0tpZHMgWyA0IDAgUiBdCj4+CmVuZG9iagozIDAgb2JqCjw8Ci9UeXBlIC9DYXRhbG9nCi9QYWdlcyAyIDAgUgo+PgplbmRvYmoK"
            "NCAwIG9iago8PAovVHlwZSAvUGFnZQovTWVkaWFCb3ggWyAwIDAgNjEyIDc5MiBdCi9SZXNvdXJjZXMgPDwKL0ZvbnQgPDwKL0YxIDUgMCBS"
            "Cj4+Cj4+Ci9Db250ZW50cyA2IDAgUgovUGFyZW50IDIgMCBSCj4+CmVuZG9iago1IDAgb2JqCjw8Ci9UeXBlIC9Gb250Ci9TdWJ0eXBlIC9U"
            "eXBlMQovQmFzZUZvbnQgL0hlbHZldGljYQovRW5jb2RpbmcgL1dpbkFuc2lFbmNvZGluZwo+PgplbmRvYmoKNiAwIG9iago8PAovTGVuZ3Ro"
            "IDM4Cj4+CnN0cmVhbQpCVCAvRjEgMTIgVGYgNzIgNzIwIFRkIChTYXlmYSA2KSBUaiBFVAplbmRzdHJlYW0KZW5kb2JqCnhyZWYKMCA3CjAw"
            "MDAwMDAwMDAgNjU1MzUgZiAKMDAwMDAwMDAxNSAwMDAwMCBuIAowMDAwMDAwMDU0IDAwMDAwIG4gCjAwMDAwMDAxMTMgMDAwMDAgbiAKMDAw"
            "MDAwMDE2MiAwMDAwMCBuIAowMDAwMDAwMjkwIDAwMDAwIG4gCjAwMDAwMDAzODcgMDAwMDAgbiAKdHJhaWxlcgo8PAovU2l6ZSA3Ci9Sb290"
            "IDMgMCBSCi9JbmZvIDEgMCBSCj4+CnN0YXJ0eHJlZgo0NzUKJSVFT0YK"
        ),
        (
            "JVBERi0xLjQKJeLjz9MKMSAwIG9iago8PAovUHJvZHVjZXIgKHB5cGRmKQo+PgplbmRvYmoKMiAwIG9iago8PAovVHlwZSAvUGFnZXMKL0Nv"
            "dW50IDEKL0tpZHMgWyA0IDAgUiBdCj4+CmVuZG9iagozIDAgb2JqCjw8Ci9UeXBlIC9DYXRhbG9nCi9QYWdlcyAyIDAgUgo+PgplbmRvYmoK"
            "NCAwIG9iago8PAovVHlwZSAvUGFnZQovTWVkaWFCb3ggWyAwIDAgNjEyIDc5MiBdCi9SZXNvdXJjZXMgPDwKL0ZvbnQgPDwKL0YxIDUgMCBS"
            "Cj4+Cj4+Ci9Db250ZW50cyA2IDAgUgovUGFyZW50IDIgMCBSCj4+CmVuZG9iago1IDAgb2JqCjw8Ci9UeXBlIC9Gb250Ci9TdWJ0eXBlIC9U"
            "eXBlMQovQmFzZUZvbnQgL0hlbHZldGljYQovRW5jb2RpbmcgL1dpbkFuc2lFbmNvZGluZwo+PgplbmRvYmoKNiAwIG9iago8PAovTGVuZ3Ro"
            "IDM4Cj4+CnN0cmVhbQpCVCAvRjEgMTIgVGYgNzIgNzIwIFRkIChTYXlmYSA3KSBUaiBFVAplbmRzdHJlYW0KZW5kb2JqCnhyZWYKMCA3CjAw"
            "MDAwMDAwMDAgNjU1MzUgZiAKMDAwMDAwMDAxNSAwMDAwMCBuIAowMDAwMDAwMDU0IDAwMDAwIG4gCjAwMDAwMDAxMTMgMDAwMDAgbiAKMDAw"
            "MDAwMDE2MiAwMDAwMCBuIAowMDAwMDAwMjkwIDAwMDAwIG4gCjAwMDAwMDAzODcgMDAwMDAgbiAKdHJhaWxlcgo8PAovU2l6ZSA3Ci9Sb290"
            "IDMgMCBSCi9JbmZvIDEgMCBSCj4+CnN0YXJ0eHJlZgo0NzUKJSVFT0YK"
        ),
        (
            "JVBERi0xLjQKJeLjz9MKMSAwIG9iago8PAovUHJvZHVjZXIgKHB5cGRmKQo+PgplbmRvYmoKMiAwIG9iago8PAovVHlwZSAvUGFnZXMKL0Nv"
            "dW50IDEKL0tpZHMgWyA0IDAgUiBdCj4+CmVuZG9iagozIDAgb2JqCjw8Ci9UeXBlIC9DYXRhbG9nCi9QYWdlcyAyIDAgUgo+PgplbmRvYmoK"
            "NCAwIG9iago8PAovVHlwZSAvUGFnZQovTWVkaWFCb3ggWyAwIDAgNjEyIDc5MiBdCi9SZXNvdXJjZXMgPDwKL0ZvbnQgPDwKL0YxIDUgMCBS"
            "Cj4+Cj4+Ci9Db250ZW50cyA2IDAgUgovUGFyZW50IDIgMCBSCj4+CmVuZG9iago1IDAgb2JqCjw8Ci9UeXBlIC9Gb250Ci9TdWJ0eXBlIC9U"
            "eXBlMQovQmFzZUZvbnQgL0hlbHZldGljYQovRW5jb2RpbmcgL1dpbkFuc2lFbmNvZGluZwo+PgplbmRvYmoKNiAwIG9iago8PAovTGVuZ3Ro"
            "IDM4Cj4+CnN0cmVhbQpCVCAvRjEgMTIgVGYgNzIgNzIwIFRkIChTYXlmYSA4KSBUaiBFVAplbmRzdHJlYW0KZW5kb2JqCnhyZWYKMCA3CjAw"
            "MDAwMDAwMDAgNjU1MzUgZiAKMDAwMDAwMDAxNSAwMDAwMCBuIAowMDAwMDAwMDU0IDAwMDAwIG4gCjAwMDAwMDAxMTMgMDAwMDAgbiAKMDAw"
            "MDAwMDE2MiAwMDAwMCBuIAowMDAwMDAwMjkwIDAwMDAwIG4gCjAwMDAwMDAzODcgMDAwMDAgbiAKdHJhaWxlcgo8PAovU2l6ZSA3Ci9Sb290"
            "IDMgMCBSCi9JbmZvIDEgMCBSCj4+CnN0YXJ0eHJlZgo0NzUKJSVFT0YK"
        ),
        (
            "JVBERi0xLjQKJeLjz9MKMSAwIG9iago8PAovUHJvZHVjZXIgKHB5cGRmKQo+PgplbmRvYmoKMiAwIG9iago8PAovVHlwZSAvUGFnZXMKL0Nv"
            "dW50IDEKL0tpZHMgWyA0IDAgUiBdCj4+CmVuZG9iagozIDAgb2JqCjw8Ci9UeXBlIC9DYXRhbG9nCi9QYWdlcyAyIDAgUgo+PgplbmRvYmoK"
            "NCAwIG9iago8PAovVHlwZSAvUGFnZQovTWVkaWFCb3ggWyAwIDAgNjEyIDc5MiBdCi9SZXNvdXJjZXMgPDwKL0ZvbnQgPDwKL0YxIDUgMCBS"
            "Cj4+Cj4+Ci9Db250ZW50cyA2IDAgUgovUGFyZW50IDIgMCBSCj4+CmVuZG9iago1IDAgb2JqCjw8Ci9UeXBlIC9Gb250Ci9TdWJ0eXBlIC9U"
            "eXBlMQovQmFzZUZvbnQgL0hlbHZldGljYQovRW5jb2RpbmcgL1dpbkFuc2lFbmNvZGluZwo+PgplbmRvYmoKNiAwIG9iago8PAovTGVuZ3Ro"
            "IDM4Cj4+CnN0cmVhbQpCVCAvRjEgMTIgVGYgNzIgNzIwIFRkIChTYXlmYSA5KSBUaiBFVAplbmRzdHJlYW0KZW5kb2JqCnhyZWYKMCA3CjAw"
            "MDAwMDAwMDAgNjU1MzUgZiAKMDAwMDAwMDAxNSAwMDAwMCBuIAowMDAwMDAwMDU0IDAwMDAwIG4gCjAwMDAwMDAxMTMgMDAwMDAgbiAKMDAw"
            "MDAwMDE2MiAwMDAwMCBuIAowMDAwMDAwMjkwIDAwMDAwIG4gCjAwMDAwMDAzODcgMDAwMDAgbiAKdHJhaWxlcgo8PAovU2l6ZSA3Ci9Sb290"
            "IDMgMCBSCi9JbmZvIDEgMCBSCj4+CnN0YXJ0eHJlZgo0NzUKJSVFT0YK"
        ),
        (
            "JVBERi0xLjQKJeLjz9MKMSAwIG9iago8PAovUHJvZHVjZXIgKHB5cGRmKQo+PgplbmRvYmoKMiAwIG9iago8PAovVHlwZSAvUGFnZXMKL0Nv"
            "dW50IDEKL0tpZHMgWyA0IDAgUiBdCj4+CmVuZG9iagozIDAgb2JqCjw8Ci9UeXBlIC9DYXRhbG9nCi9QYWdlcyAyIDAgUgo+PgplbmRvYmoK"
            "NCAwIG9iago8PAovVHlwZSAvUGFnZQovTWVkaWFCb3ggWyAwIDAgNjEyIDc5MiBdCi9SZXNvdXJjZXMgPDwKL0ZvbnQgPDwKL0YxIDUgMCBS"
            "Cj4+Cj4+Ci9Db250ZW50cyA2IDAgUgovUGFyZW50IDIgMCBSCj4+CmVuZG9iago1IDAgb2JqCjw8Ci9UeXBlIC9Gb250Ci9TdWJ0eXBlIC9U"
            "eXBlMQovQmFzZUZvbnQgL0hlbHZldGljYQovRW5jb2RpbmcgL1dpbkFuc2lFbmNvZGluZwo+PgplbmRvYmoKNiAwIG9iago8PAovTGVuZ3Ro"
            "IDM5Cj4+CnN0cmVhbQpCVCAvRjEgMTIgVGYgNzIgNzIwIFRkIChTYXlmYSAxMCkgVGogRVQKZW5kc3RyZWFtCmVuZG9iagp4cmVmCjAgNwow"
            "MDAwMDAwMDAwIDY1NTM1IGYgCjAwMDAwMDAwMTUgMDAwMDAgbiAKMDAwMDAwMDA1NCAwMDAwMCBuIAowMDAwMDAwMTEzIDAwMDAwIG4gCjAw"
            "MDAwMDAxNjIgMDAwMDAgbiAKMDAwMDAwMDI5MCAwMDAwMCBuIAowMDAwMDAwMzg3IDAwMDAwIG4gCnRyYWlsZXIKPDwKL1NpemUgNwovUm9v"
            "dCAzIDAgUgovSW5mbyAxIDAgUgo+PgpzdGFydHhyZWYKNDc2CiUlRU9GCg=="
        ),
        (
            "JVBERi0xLjQKJeLjz9MKMSAwIG9iago8PAovUHJvZHVjZXIgKHB5cGRmKQo+PgplbmRvYmoKMiAwIG9iago8PAovVHlwZSAvUGFnZXMKL0Nv"
            "dW50IDEKL0tpZHMgWyA0IDAgUiBdCj4+CmVuZG9iagozIDAgb2JqCjw8Ci9UeXBlIC9DYXRhbG9nCi9QYWdlcyAyIDAgUgo+PgplbmRvYmoK"
            "NCAwIG9iago8PAovVHlwZSAvUGFnZQovTWVkaWFCb3ggWyAwIDAgNjEyIDc5MiBdCi9SZXNvdXJjZXMgPDwKL0ZvbnQgPDwKL0YxIDUgMCBS"
            "Cj4+Cj4+Ci9Db250ZW50cyA2IDAgUgovUGFyZW50IDIgMCBSCj4+CmVuZG9iago1IDAgb2JqCjw8Ci9UeXBlIC9Gb250Ci9TdWJ0eXBlIC9U"
            "eXBlMQovQmFzZUZvbnQgL0hlbHZldGljYQovRW5jb2RpbmcgL1dpbkFuc2lFbmNvZGluZwo+PgplbmRvYmoKNiAwIG9iago8PAovTGVuZ3Ro"
            "IDM4Cj4+CnN0cmVhbQpCVCAvRjEgMTIgVGYgNzIgNzIwIFRkIChTYXlmYSAxKSBUaiBFVAplbmRzdHJlYW0KZW5kb2JqCnhyZWYKMCA3CjAw"
            "MDAwMDAwMDAgNjU1MzUgZiAKMDAwMDAwMDAxNSAwMDAwMCBuIAowMDAwMDAwMDU0IDAwMDAwIG4gCjAwMDAwMDAxMTMgMDAwMDAgbiAKMDAw"
            "MDAwMDE2MiAwMDAwMCBuIAowMDAwMDAwMjkwIDAwMDAwIG4gCjAwMDAwMDAzODcgMDAwMDAgbiAKdHJhaWxlcgo8PAovU2l6ZSA3Ci9Sb290"
            "IDMgMCBSCi9JbmZvIDEgMCBSCj4+CnN0YXJ0eHJlZgo0NzUKJSVFT0YK"
        ),
        (
            "JVBERi0xLjQKJeLjz9MKMSAwIG9iago8PAovUHJvZHVjZXIgKHB5cGRmKQo+PgplbmRvYmoKMiAwIG9iago8PAovVHlwZSAvUGFnZXMKL0Nv"
            "dW50IDEKL0tpZHMgWyA0IDAgUiBdCj4+CmVuZG9iagozIDAgb2JqCjw8Ci9UeXBlIC9DYXRhbG9nCi9QYWdlcyAyIDAgUgo+PgplbmRvYmoK"
            "NCAwIG9iago8PAovVHlwZSAvUGFnZQovTWVkaWFCb3ggWyAwIDAgNjEyIDc5MiBdCi9SZXNvdXJjZXMgPDwKL0ZvbnQgPDwKL0YxIDUgMCBS"
            "Cj4+Cj4+Ci9Db250ZW50cyA2IDAgUgovUGFyZW50IDIgMCBSCj4+CmVuZG9iago1IDAgb2JqCjw8Ci9UeXBlIC9Gb250Ci9TdWJ0eXBlIC9U"
            "eXBlMQovQmFzZUZvbnQgL0hlbHZldGljYQovRW5jb2RpbmcgL1dpbkFuc2lFbmNvZGluZwo+PgplbmRvYmoKNiAwIG9iago8PAovTGVuZ3Ro"
            "IDM4Cj4+CnN0cmVhbQpCVCAvRjEgMTIgVGYgNzIgNzIwIFRkIChTYXlmYSAyKSBUaiBFVAplbmRzdHJlYW0KZW5kb2JqCnhyZWYKMCA3CjAw"
            "MDAwMDAwMDAgNjU1MzUgZiAKMDAwMDAwMDAxNSAwMDAwMCBuIAowMDAwMDAwMDU0IDAwMDAwIG4gCjAwMDAwMDAxMTMgMDAwMDAgbiAKMDAw"
            "MDAwMDE2MiAwMDAwMCBuIAowMDAwMDAwMjkwIDAwMDAwIG4gCjAwMDAwMDAzODcgMDAwMDAgbiAKdHJhaWxlcgo8PAovU2l6ZSA3Ci9Sb290"
            "IDMgMCBSCi9JbmZvIDEgMCBSCj4+CnN0YXJ0eHJlZgo0NzUKJSVFT0YK"
        ),
        (
            "JVBERi0xLjQKJeLjz9MKMSAwIG9iago8PAovUHJvZHVjZXIgKHB5cGRmKQo+PgplbmRvYmoKMiAwIG9iago8PAovVHlwZSAvUGFnZXMKL0Nv"
            "dW50IDEKL0tpZHMgWyA0IDAgUiBdCj4+CmVuZG9iagozIDAgb2JqCjw8Ci9UeXBlIC9DYXRhbG9nCi9QYWdlcyAyIDAgUgo+PgplbmRvYmoK"
            "NCAwIG9iago8PAovVHlwZSAvUGFnZQovTWVkaWFCb3ggWyAwIDAgNjEyIDc5MiBdCi9SZXNvdXJjZXMgPDwKL0ZvbnQgPDwKL0YxIDUgMCBS"
            "Cj4+Cj4+Ci9Db250ZW50cyA2IDAgUgovUGFyZW50IDIgMCBSCj4+CmVuZG9iago1IDAgb2JqCjw8Ci9UeXBlIC9Gb250Ci9TdWJ0eXBlIC9U"
            "eXBlMQovQmFzZUZvbnQgL0hlbHZldGljYQovRW5jb2RpbmcgL1dpbkFuc2lFbmNvZGluZwo+PgplbmRvYmoKNiAwIG9iago8PAovTGVuZ3Ro"
            "IDM4Cj4+CnN0cmVhbQpCVCAvRjEgMTIgVGYgNzIgNzIwIFRkIChTYXlmYSAzKSBUaiBFVAplbmRzdHJlYW0KZW5kb2JqCnhyZWYKMCA3CjAw"
            "MDAwMDAwMDAgNjU1MzUgZiAKMDAwMDAwMDAxNSAwMDAwMCBuIAowMDAwMDAwMDU0IDAwMDAwIG4gCjAwMDAwMDAxMTMgMDAwMDAgbiAKMDAw"
            "MDAwMDE2MiAwMDAwMCBuIAowMDAwMDAwMjkwIDAwMDAwIG4gCjAwMDAwMDAzODcgMDAwMDAgbiAKdHJhaWxlcgo8PAovU2l6ZSA3Ci9Sb290"
            "IDMgMCBSCi9JbmZvIDEgMCBSCj4+CnN0YXJ0eHJlZgo0NzUKJSVFT0YK"
        ),
        (
            "JVBERi0xLjQKJeLjz9MKMSAwIG9iago8PAovUHJvZHVjZXIgKHB5cGRmKQo+PgplbmRvYmoKMiAwIG9iago8PAovVHlwZSAvUGFnZXMKL0Nv"
            "dW50IDEKL0tpZHMgWyA0IDAgUiBdCj4+CmVuZG9iagozIDAgb2JqCjw8Ci9UeXBlIC9DYXRhbG9nCi9QYWdlcyAyIDAgUgo+PgplbmRvYmoK"
            "NCAwIG9iago8PAovVHlwZSAvUGFnZQovTWVkaWFCb3ggWyAwIDAgNjEyIDc5MiBdCi9SZXNvdXJjZXMgPDwKL0ZvbnQgPDwKL0YxIDUgMCBS"
            "Cj4+Cj4+Ci9Db250ZW50cyA2IDAgUgovUGFyZW50IDIgMCBSCj4+CmVuZG9iago1IDAgb2JqCjw8Ci9UeXBlIC9Gb250Ci9TdWJ0eXBlIC9U"
            "eXBlMQovQmFzZUZvbnQgL0hlbHZldGljYQovRW5jb2RpbmcgL1dpbkFuc2lFbmNvZGluZwo+PgplbmRvYmoKNiAwIG9iago8PAovTGVuZ3Ro"
            "IDM4Cj4+CnN0cmVhbQpCVCAvRjEgMTIgVGYgNzIgNzIwIFRkIChTYXlmYSA0KSBUaiBFVAplbmRzdHJlYW0KZW5kb2JqCnhyZWYKMCA3CjAw"
            "MDAwMDAwMDAgNjU1MzUgZiAKMDAwMDAwMDAxNSAwMDAwMCBuIAowMDAwMDAwMDU0IDAwMDAwIG4gCjAwMDAwMDAxMTMgMDAwMDAgbiAKMDAw"
            "MDAwMDE2MiAwMDAwMCBuIAowMDAwMDAwMjkwIDAwMDAwIG4gCjAwMDAwMDAzODcgMDAwMDAgbiAKdHJhaWxlcgo8PAovU2l6ZSA3Ci9Sb290"
            "IDMgMCBSCi9JbmZvIDEgMCBSCj4+CnN0YXJ0eHJlZgo0NzUKJSVFT0YK"
        ),
        (
            "JVBERi0xLjQKJeLjz9MKMSAwIG9iago8PAovUHJvZHVjZXIgKHB5cGRmKQo+PgplbmRvYmoKMiAwIG9iago8PAovVHlwZSAvUGFnZXMKL0Nv"
            "dW50IDEKL0tpZHMgWyA0IDAgUiBdCj4+CmVuZG9iagozIDAgb2JqCjw8Ci9UeXBlIC9DYXRhbG9nCi9QYWdlcyAyIDAgUgo+PgplbmRvYmoK"
            "NCAwIG9iago8PAovVHlwZSAvUGFnZQovTWVkaWFCb3ggWyAwIDAgNjEyIDc5MiBdCi9SZXNvdXJjZXMgPDwKL0ZvbnQgPDwKL0YxIDUgMCBS"
            "Cj4+Cj4+Ci9Db250ZW50cyA2IDAgUgovUGFyZW50IDIgMCBSCj4+CmVuZG9iago1IDAgb2JqCjw8Ci9UeXBlIC9Gb250Ci9TdWJ0eXBlIC9U"
            "eXBlMQovQmFzZUZvbnQgL0hlbHZldGljYQovRW5jb2RpbmcgL1dpbkFuc2lFbmNvZGluZwo+PgplbmRvYmoKNiAwIG9iago8PAovTGVuZ3Ro"
            "IDM4Cj4+CnN0cmVhbQpCVCAvRjEgMTIgVGYgNzIgNzIwIFRkIChTYXlmYSA1KSBUaiBFVAplbmRzdHJlYW0KZW5kb2JqCnhyZWYKMCA3CjAw"
            "MDAwMDAwMDAgNjU1MzUgZiAKMDAwMDAwMDAxNSAwMDAwMCBuIAowMDAwMDAwMDU0IDAwMDAwIG4gCjAwMDAwMDAxMTMgMDAwMDAgbiAKMDAw"
            "MDAwMDE2MiAwMDAwMCBuIAowMDAwMDAwMjkwIDAwMDAwIG4gCjAwMDAwMDAzODcgMDAwMDAgbiAKdHJhaWxlcgo8PAovU2l6ZSA3Ci9Sb290"
            "IDMgMCBSCi9JbmZvIDEgMCBSCj4+CnN0YXJ0eHJlZgo0NzUKJSVFT0YK"
        ),
        (
            "JVBERi0xLjQKJeLjz9MKMSAwIG9iago8PAovUHJvZHVjZXIgKHB5cGRmKQo+PgplbmRvYmoKMiAwIG9iago8PAovVHlwZSAvUGFnZXMKL0Nv"
            "dW50IDEKL0tpZHMgWyA0IDAgUiBdCj4+CmVuZG9iagozIDAgb2JqCjw8Ci9UeXBlIC9DYXRhbG9nCi9QYWdlcyAyIDAgUgo+PgplbmRvYmoK"
            "NCAwIG9iago8PAovVHlwZSAvUGFnZQovTWVkaWFCb3ggWyAwIDAgNjEyIDc5MiBdCi9SZXNvdXJjZXMgPDwKL0ZvbnQgPDwKL0YxIDUgMCBS"
            "Cj4+Cj4+Ci9Db250ZW50cyA2IDAgUgovUGFyZW50IDIgMCBSCj4+CmVuZG9iago1IDAgb2JqCjw8Ci9UeXBlIC9Gb250Ci9TdWJ0eXBlIC9U"
            "eXBlMQovQmFzZUZvbnQgL0hlbHZldGljYQovRW5jb2RpbmcgL1dpbkFuc2lFbmNvZGluZwo+PgplbmRvYmoKNiAwIG9iago8PAovTGVuZ3Ro"
            "IDM4Cj4+CnN0cmVhbQpCVCAvRjEgMTIgVGYgNzIgNzIwIFRkIChTYXlmYSA2KSBUaiBFVAplbmRzdHJlYW0KZW5kb2JqCnhyZWYKMCA3CjAw"
            "MDAwMDAwMDAgNjU1MzUgZiAKMDAwMDAwMDAxNSAwMDAwMCBuIAowMDAwMDAwMDU0IDAwMDAwIG4gCjAwMDAwMDAxMTMgMDAwMDAgbiAKMDAw"
            "MDAwMDE2MiAwMDAwMCBuIAowMDAwMDAwMjkwIDAwMDAwIG4gCjAwMDAwMDAzODcgMDAwMDAgbiAKdHJhaWxlcgo8PAovU2l6ZSA3Ci9Sb290"
            "IDMgMCBSCi9JbmZvIDEgMCBSCj4+CnN0YXJ0eHJlZgo0NzUKJSVFT0YK"
        ),
        (
            "JVBERi0xLjQKJeLjz9MKMSAwIG9iago8PAovUHJvZHVjZXIgKHB5cGRmKQo+PgplbmRvYmoKMiAwIG9iago8PAovVHlwZSAvUGFnZXMKL0Nv"
            "dW50IDEKL0tpZHMgWyA0IDAgUiBdCj4+CmVuZG9iagozIDAgb2JqCjw8Ci9UeXBlIC9DYXRhbG9nCi9QYWdlcyAyIDAgUgo+PgplbmRvYmoK"
            "NCAwIG9iago8PAovVHlwZSAvUGFnZQovTWVkaWFCb3ggWyAwIDAgNjEyIDc5MiBdCi9SZXNvdXJjZXMgPDwKL0ZvbnQgPDwKL0YxIDUgMCBS"
            "Cj4+Cj4+Ci9Db250ZW50cyA2IDAgUgovUGFyZW50IDIgMCBSCj4+CmVuZG9iago1IDAgb2JqCjw8Ci9UeXBlIC9Gb250Ci9TdWJ0eXBlIC9U"
            "eXBlMQovQmFzZUZvbnQgL0hlbHZldGljYQovRW5jb2RpbmcgL1dpbkFuc2lFbmNvZGluZwo+PgplbmRvYmoKNiAwIG9iago8PAovTGVuZ3Ro"
            "IDM4Cj4+CnN0cmVhbQpCVCAvRjEgMTIgVGYgNzIgNzIwIFRkIChTYXlmYSA3KSBUaiBFVAplbmRzdHJlYW0KZW5kb2JqCnhyZWYKMCA3CjAw"
            "MDAwMDAwMDAgNjU1MzUgZiAKMDAwMDAwMDAxNSAwMDAwMCBuIAowMDAwMDAwMDU0IDAwMDAwIG4gCjAwMDAwMDAxMTMgMDAwMDAgbiAKMDAw"
            "MDAwMDE2MiAwMDAwMCBuIAowMDAwMDAwMjkwIDAwMDAwIG4gCjAwMDAwMDAzODcgMDAwMDAgbiAKdHJhaWxlcgo8PAovU2l6ZSA3Ci9Sb290"
            "IDMgMCBSCi9JbmZvIDEgMCBSCj4+CnN0YXJ0eHJlZgo0NzUKJSVFT0YK"
        ),
        (
            "JVBERi0xLjQKJeLjz9MKMSAwIG9iago8PAovUHJvZHVjZXIgKHB5cGRmKQo+PgplbmRvYmoKMiAwIG9iago8PAovVHlwZSAvUGFnZXMKL0Nv"
            "dW50IDEKL0tpZHMgWyA0IDAgUiBdCj4+CmVuZG9iagozIDAgb2JqCjw8Ci9UeXBlIC9DYXRhbG9nCi9QYWdlcyAyIDAgUgo+PgplbmRvYmoK"
            "NCAwIG9iago8PAovVHlwZSAvUGFnZQovTWVkaWFCb3ggWyAwIDAgNjEyIDc5MiBdCi9SZXNvdXJjZXMgPDwKL0ZvbnQgPDwKL0YxIDUgMCBS"
            "Cj4+Cj4+Ci9Db250ZW50cyA2IDAgUgovUGFyZW50IDIgMCBSCj4+CmVuZG9iago1IDAgb2JqCjw8Ci9UeXBlIC9Gb250Ci9TdWJ0eXBlIC9U"
            "eXBlMQovQmFzZUZvbnQgL0hlbHZldGljYQovRW5jb2RpbmcgL1dpbkFuc2lFbmNvZGluZwo+PgplbmRvYmoKNiAwIG9iago8PAovTGVuZ3Ro"
            "IDM4Cj4+CnN0cmVhbQpCVCAvRjEgMTIgVGYgNzIgNzIwIFRkIChTYXlmYSA4KSBUaiBFVAplbmRzdHJlYW0KZW5kb2JqCnhyZWYKMCA3CjAw"
            "MDAwMDAwMDAgNjU1MzUgZiAKMDAwMDAwMDAxNSAwMDAwMCBuIAowMDAwMDAwMDU0IDAwMDAwIG4gCjAwMDAwMDAxMTMgMDAwMDAgbiAKMDAw"
            "MDAwMDE2MiAwMDAwMCBuIAowMDAwMDAwMjkwIDAwMDAwIG4gCjAwMDAwMDAzODcgMDAwMDAgbiAKdHJhaWxlcgo8PAovU2l6ZSA3Ci9Sb290"
            "IDMgMCBSCi9JbmZvIDEgMCBSCj4+CnN0YXJ0eHJlZgo0NzUKJSVFT0YK"
        ),
        (
            "JVBERi0xLjQKJeLjz9MKMSAwIG9iago8PAovUHJvZHVjZXIgKHB5cGRmKQo+PgplbmRvYmoKMiAwIG9iago8PAovVHlwZSAvUGFnZXMKL0Nv"
            "dW50IDEKL0tpZHMgWyA0IDAgUiBdCj4+CmVuZG9iagozIDAgb2JqCjw8Ci9UeXBlIC9DYXRhbG9nCi9QYWdlcyAyIDAgUgo+PgplbmRvYmoK"
            "NCAwIG9iago8PAovVHlwZSAvUGFnZQovTWVkaWFCb3ggWyAwIDAgNjEyIDc5MiBdCi9SZXNvdXJjZXMgPDwKL0ZvbnQgPDwKL0YxIDUgMCBS"
            "Cj4+Cj4+Ci9Db250ZW50cyA2IDAgUgovUGFyZW50IDIgMCBSCj4+CmVuZG9iago1IDAgb2JqCjw8Ci9UeXBlIC9Gb250Ci9TdWJ0eXBlIC9U"
            "eXBlMQovQmFzZUZvbnQgL0hlbHZldGljYQovRW5jb2RpbmcgL1dpbkFuc2lFbmNvZGluZwo+PgplbmRvYmoKNiAwIG9iago8PAovTGVuZ3Ro"
            "IDM4Cj4+CnN0cmVhbQpCVCAvRjEgMTIgVGYgNzIgNzIwIFRkIChTYXlmYSA5KSBUaiBFVAplbmRzdHJlYW0KZW5kb2JqCnhyZWYKMCA3CjAw"
            "MDAwMDAwMDAgNjU1MzUgZiAKMDAwMDAwMDAxNSAwMDAwMCBuIAowMDAwMDAwMDU0IDAwMDAwIG4gCjAwMDAwMDAxMTMgMDAwMDAgbiAKMDAw"
            "MDAwMDE2MiAwMDAwMCBuIAowMDAwMDAwMjkwIDAwMDAwIG4gCjAwMDAwMDAzODcgMDAwMDAgbiAKdHJhaWxlcgo8PAovU2l6ZSA3Ci9Sb290"
            "IDMgMCBSCi9JbmZvIDEgMCBSCj4+CnN0YXJ0eHJlZgo0NzUKJSVFT0YK"
        ),
        (
            "JVBERi0xLjQKJeLjz9MKMSAwIG9iago8PAovUHJvZHVjZXIgKHB5cGRmKQo+PgplbmRvYmoKMiAwIG9iago8PAovVHlwZSAvUGFnZXMKL0Nv"
            "dW50IDEKL0tpZHMgWyA0IDAgUiBdCj4+CmVuZG9iagozIDAgb2JqCjw8Ci9UeXBlIC9DYXRhbG9nCi9QYWdlcyAyIDAgUgo+PgplbmRvYmoK"
            "NCAwIG9iago8PAovVHlwZSAvUGFnZQovTWVkaWFCb3ggWyAwIDAgNjEyIDc5MiBdCi9SZXNvdXJjZXMgPDwKL0ZvbnQgPDwKL0YxIDUgMCBS"
            "Cj4+Cj4+Ci9Db250ZW50cyA2IDAgUgovUGFyZW50IDIgMCBSCj4+CmVuZG9iago1IDAgb2JqCjw8Ci9UeXBlIC9Gb250Ci9TdWJ0eXBlIC9U"
            "eXBlMQovQmFzZUZvbnQgL0hlbHZldGljYQovRW5jb2RpbmcgL1dpbkFuc2lFbmNvZGluZwo+PgplbmRvYmoKNiAwIG9iago8PAovTGVuZ3Ro"
            "IDM5Cj4+CnN0cmVhbQpCVCAvRjEgMTIgVGYgNzIgNzIwIFRkIChTYXlmYSAxMCkgVGogRVQKZW5kc3RyZWFtCmVuZG9iagp4cmVmCjAgNwow"
            "MDAwMDAwMDAwIDY1NTM1IGYgCjAwMDAwMDAwMTUgMDAwMDAgbiAKMDAwMDAwMDA1NCAwMDAwMCBuIAowMDAwMDAwMTEzIDAwMDAwIG4gCjAw"
            "MDAwMDAxNjIgMDAwMDAgbiAKMDAwMDAwMDI5MCAwMDAwMCBuIAowMDAwMDAwMzg3IDAwMDAwIG4gCnRyYWlsZXIKPDwKL1NpemUgNwovUm9v"
            "dCAzIDAgUgovSW5mbyAxIDAgUgo+PgpzdGFydHhyZWYKNDc2CiUlRU9GCg=="
        ),
        (
            "JVBERi0xLjQKJeLjz9MKMSAwIG9iago8PAovUHJvZHVjZXIgKHB5cGRmKQo+PgplbmRvYmoKMiAwIG9iago8PAovVHlwZSAvUGFnZXMKL0Nv"
            "dW50IDEKL0tpZHMgWyA0IDAgUiBdCj4+CmVuZG9iagozIDAgb2JqCjw8Ci9UeXBlIC9DYXRhbG9nCi9QYWdlcyAyIDAgUgo+PgplbmRvYmoK"
            "NCAwIG9iago8PAovVHlwZSAvUGFnZQovTWVkaWFCb3ggWyAwIDAgNjEyIDc5MiBdCi9SZXNvdXJjZXMgPDwKL0ZvbnQgPDwKL0YxIDUgMCBS"
            "Cj4+Cj4+Ci9Db250ZW50cyA2IDAgUgovUGFyZW50IDIgMCBSCj4+CmVuZG9iago1IDAgb2JqCjw8Ci9UeXBlIC9Gb250Ci9TdWJ0eXBlIC9U"
            "eXBlMQovQmFzZUZvbnQgL0hlbHZldGljYQovRW5jb2RpbmcgL1dpbkFuc2lFbmNvZGluZwo+PgplbmRvYmoKNiAwIG9iago8PAovTGVuZ3Ro"
            "IDM4Cj4+CnN0cmVhbQpCVCAvRjEgMTIgVGYgNzIgNzIwIFRkIChTYXlmYSAxKSBUaiBFVAplbmRzdHJlYW0KZW5kb2JqCnhyZWYKMCA3CjAw"
            "MDAwMDAwMDAgNjU1MzUgZiAKMDAwMDAwMDAxNSAwMDAwMCBuIAowMDAwMDAwMDU0IDAwMDAwIG4gCjAwMDAwMDAxMTMgMDAwMDAgbiAKMDAw"
            "MDAwMDE2MiAwMDAwMCBuIAowMDAwMDAwMjkwIDAwMDAwIG4gCjAwMDAwMDAzODcgMDAwMDAgbiAKdHJhaWxlcgo8PAovU2l6ZSA3Ci9Sb290"
            "IDMgMCBSCi9JbmZvIDEgMCBSCj4+CnN0YXJ0eHJlZgo0NzUKJSVFT0YK"
        ),
        (
            "JVBERi0xLjQKJeLjz9MKMSAwIG9iago8PAovUHJvZHVjZXIgKHB5cGRmKQo+PgplbmRvYmoKMiAwIG9iago8PAovVHlwZSAvUGFnZXMKL0Nv"
            "dW50IDEKL0tpZHMgWyA0IDAgUiBdCj4+CmVuZG9iagozIDAgb2JqCjw8Ci9UeXBlIC9DYXRhbG9nCi9QYWdlcyAyIDAgUgo+PgplbmRvYmoK"
            "NCAwIG9iago8PAovVHlwZSAvUGFnZQovTWVkaWFCb3ggWyAwIDAgNjEyIDc5MiBdCi9SZXNvdXJjZXMgPDwKL0ZvbnQgPDwKL0YxIDUgMCBS"
            "Cj4+Cj4+Ci9Db250ZW50cyA2IDAgUgovUGFyZW50IDIgMCBSCj4+CmVuZG9iago1IDAgb2JqCjw8Ci9UeXBlIC9Gb250Ci9TdWJ0eXBlIC9U"
            "eXBlMQovQmFzZUZvbnQgL0hlbHZldGljYQovRW5jb2RpbmcgL1dpbkFuc2lFbmNvZGluZwo+PgplbmRvYmoKNiAwIG9iago8PAovTGVuZ3Ro"
            "IDM4Cj4+CnN0cmVhbQpCVCAvRjEgMTIgVGYgNzIgNzIwIFRkIChTYXlmYSAyKSBUaiBFVAplbmRzdHJlYW0KZW5kb2JqCnhyZWYKMCA3CjAw"
            "MDAwMDAwMDAgNjU1MzUgZiAKMDAwMDAwMDAxNSAwMDAwMCBuIAowMDAwMDAwMDU0IDAwMDAwIG4gCjAwMDAwMDAxMTMgMDAwMDAgbiAKMDAw"
            "MDAwMDE2MiAwMDAwMCBuIAowMDAwMDAwMjkwIDAwMDAwIG4gCjAwMDAwMDAzODcgMDAwMDAgbiAKdHJhaWxlcgo8PAovU2l6ZSA3Ci9Sb290"
            "IDMgMCBSCi9JbmZvIDEgMCBSCj4+CnN0YXJ0eHJlZgo0NzUKJSVFT0YK"
        ),
        (
            "JVBERi0xLjQKJeLjz9MKMSAwIG9iago8PAovUHJvZHVjZXIgKHB5cGRmKQo+PgplbmRvYmoKMiAwIG9iago8PAovVHlwZSAvUGFnZXMKL0Nv"
            "dW50IDEKL0tpZHMgWyA0IDAgUiBdCj4+CmVuZG9iagozIDAgb2JqCjw8Ci9UeXBlIC9DYXRhbG9nCi9QYWdlcyAyIDAgUgo+PgplbmRvYmoK"
            "NCAwIG9iago8PAovVHlwZSAvUGFnZQovTWVkaWFCb3ggWyAwIDAgNjEyIDc5MiBdCi9SZXNvdXJjZXMgPDwKL0ZvbnQgPDwKL0YxIDUgMCBS"
            "Cj4+Cj4+Ci9Db250ZW50cyA2IDAgUgovUGFyZW50IDIgMCBSCj4+CmVuZG9iago1IDAgb2JqCjw8Ci9UeXBlIC9Gb250Ci9TdWJ0eXBlIC9U"
            "eXBlMQovQmFzZUZvbnQgL0hlbHZldGljYQovRW5jb2RpbmcgL1dpbkFuc2lFbmNvZGluZwo+PgplbmRvYmoKNiAwIG9iago8PAovTGVuZ3Ro"
            "IDM4Cj4+CnN0cmVhbQpCVCAvRjEgMTIgVGYgNzIgNzIwIFRkIChTYXlmYSAzKSBUaiBFVAplbmRzdHJlYW0KZW5kb2JqCnhyZWYKMCA3CjAw"
            "MDAwMDAwMDAgNjU1MzUgZiAKMDAwMDAwMDAxNSAwMDAwMCBuIAowMDAwMDAwMDU0IDAwMDAwIG4gCjAwMDAwMDAxMTMgMDAwMDAgbiAKMDAw"
            "MDAwMDE2MiAwMDAwMCBuIAowMDAwMDAwMjkwIDAwMDAwIG4gCjAwMDAwMDAzODcgMDAwMDAgbiAKdHJhaWxlcgo8PAovU2l6ZSA3Ci9Sb290"
            "IDMgMCBSCi9JbmZvIDEgMCBSCj4+CnN0YXJ0eHJlZgo0NzUKJSVFT0YK"
        ),
        (
            "JVBERi0xLjQKJeLjz9MKMSAwIG9iago8PAovUHJvZHVjZXIgKHB5cGRmKQo+PgplbmRvYmoKMiAwIG9iago8PAovVHlwZSAvUGFnZXMKL0Nv"
            "dW50IDEKL0tpZHMgWyA0IDAgUiBdCj4+CmVuZG9iagozIDAgb2JqCjw8Ci9UeXBlIC9DYXRhbG9nCi9QYWdlcyAyIDAgUgo+PgplbmRvYmoK"
            "NCAwIG9iago8PAovVHlwZSAvUGFnZQovTWVkaWFCb3ggWyAwIDAgNjEyIDc5MiBdCi9SZXNvdXJjZXMgPDwKL0ZvbnQgPDwKL0YxIDUgMCBS"
            "Cj4+Cj4+Ci9Db250ZW50cyA2IDAgUgovUGFyZW50IDIgMCBSCj4+CmVuZG9iago1IDAgb2JqCjw8Ci9UeXBlIC9Gb250Ci9TdWJ0eXBlIC9U"
            "eXBlMQovQmFzZUZvbnQgL0hlbHZldGljYQovRW5jb2RpbmcgL1dpbkFuc2lFbmNvZGluZwo+PgplbmRvYmoKNiAwIG9iago8PAovTGVuZ3Ro"
            "IDM4Cj4+CnN0cmVhbQpCVCAvRjEgMTIgVGYgNzIgNzIwIFRkIChTYXlmYSA0KSBUaiBFVAplbmRzdHJlYW0KZW5kb2JqCnhyZWYKMCA3CjAw"
            "MDAwMDAwMDAgNjU1MzUgZiAKMDAwMDAwMDAxNSAwMDAwMCBuIAowMDAwMDAwMDU0IDAwMDAwIG4gCjAwMDAwMDAxMTMgMDAwMDAgbiAKMDAw"
            "MDAwMDE2MiAwMDAwMCBuIAowMDAwMDAwMjkwIDAwMDAwIG4gCjAwMDAwMDAzODcgMDAwMDAgbiAKdHJhaWxlcgo8PAovU2l6ZSA3Ci9Sb290"
            "IDMgMCBSCi9JbmZvIDEgMCBSCj4+CnN0YXJ0eHJlZgo0NzUKJSVFT0YK"
        ),
        (
            "JVBERi0xLjQKJeLjz9MKMSAwIG9iago8PAovUHJvZHVjZXIgKHB5cGRmKQo+PgplbmRvYmoKMiAwIG9iago8PAovVHlwZSAvUGFnZXMKL0Nv"
            "dW50IDEKL0tpZHMgWyA0IDAgUiBdCj4+CmVuZG9iagozIDAgb2JqCjw8Ci9UeXBlIC9DYXRhbG9nCi9QYWdlcyAyIDAgUgo+PgplbmRvYmoK"
            "NCAwIG9iago8PAovVHlwZSAvUGFnZQovTWVkaWFCb3ggWyAwIDAgNjEyIDc5MiBdCi9SZXNvdXJjZXMgPDwKL0ZvbnQgPDwKL0YxIDUgMCBS"
            "Cj4+Cj4+Ci9Db250ZW50cyA2IDAgUgovUGFyZW50IDIgMCBSCj4+CmVuZG9iago1IDAgb2JqCjw8Ci9UeXBlIC9Gb250Ci9TdWJ0eXBlIC9U"
            "eXBlMQovQmFzZUZvbnQgL0hlbHZldGljYQovRW5jb2RpbmcgL1dpbkFuc2lFbmNvZGluZwo+PgplbmRvYmoKNiAwIG9iago8PAovTGVuZ3Ro"
            "IDM4Cj4+CnN0cmVhbQpCVCAvRjEgMTIgVGYgNzIgNzIwIFRkIChTYXlmYSA1KSBUaiBFVAplbmRzdHJlYW0KZW5kb2JqCnhyZWYKMCA3CjAw"
            "MDAwMDAwMDAgNjU1MzUgZiAKMDAwMDAwMDAxNSAwMDAwMCBuIAowMDAwMDAwMDU0IDAwMDAwIG4gCjAwMDAwMDAxMTMgMDAwMDAgbiAKMDAw"
            "MDAwMDE2MiAwMDAwMCBuIAowMDAwMDAwMjkwIDAwMDAwIG4gCjAwMDAwMDAzODcgMDAwMDAgbiAKdHJhaWxlcgo8PAovU2l6ZSA3Ci9Sb290"
            "IDMgMCBSCi9JbmZvIDEgMCBSCj4+CnN0YXJ0eHJlZgo0NzUKJSVFT0YK"
        ),
        (
            "JVBERi0xLjQKJeLjz9MKMSAwIG9iago8PAovUHJvZHVjZXIgKHB5cGRmKQo+PgplbmRvYmoKMiAwIG9iago8PAovVHlwZSAvUGFnZXMKL0Nv"
            "dW50IDEKL0tpZHMgWyA0IDAgUiBdCj4+CmVuZG9iagozIDAgb2JqCjw8Ci9UeXBlIC9DYXRhbG9nCi9QYWdlcyAyIDAgUgo+PgplbmRvYmoK"
            "NCAwIG9iago8PAovVHlwZSAvUGFnZQovTWVkaWFCb3ggWyAwIDAgNjEyIDc5MiBdCi9SZXNvdXJjZXMgPDwKL0ZvbnQgPDwKL0YxIDUgMCBS"
            "Cj4+Cj4+Ci9Db250ZW50cyA2IDAgUgovUGFyZW50IDIgMCBSCj4+CmVuZG9iago1IDAgb2JqCjw8Ci9UeXBlIC9Gb250Ci9TdWJ0eXBlIC9U"
            "eXBlMQovQmFzZUZvbnQgL0hlbHZldGljYQovRW5jb2RpbmcgL1dpbkFuc2lFbmNvZGluZwo+PgplbmRvYmoKNiAwIG9iago8PAovTGVuZ3Ro"
            "IDM4Cj4+CnN0cmVhbQpCVCAvRjEgMTIgVGYgNzIgNzIwIFRkIChTYXlmYSA2KSBUaiBFVAplbmRzdHJlYW0KZW5kb2JqCnhyZWYKMCA3CjAw"
            "MDAwMDAwMDAgNjU1MzUgZiAKMDAwMDAwMDAxNSAwMDAwMCBuIAowMDAwMDAwMDU0IDAwMDAwIG4gCjAwMDAwMDAxMTMgMDAwMDAgbiAKMDAw"
            "MDAwMDE2MiAwMDAwMCBuIAowMDAwMDAwMjkwIDAwMDAwIG4gCjAwMDAwMDAzODcgMDAwMDAgbiAKdHJhaWxlcgo8PAovU2l6ZSA3Ci9Sb290"
            "IDMgMCBSCi9JbmZvIDEgMCBSCj4+CnN0YXJ0eHJlZgo0NzUKJSVFT0YK"
        ),
        (
            "JVBERi0xLjQKJeLjz9MKMSAwIG9iago8PAovUHJvZHVjZXIgKHB5cGRmKQo+PgplbmRvYmoKMiAwIG9iago8PAovVHlwZSAvUGFnZXMKL0Nv"
            "dW50IDEKL0tpZHMgWyA0IDAgUiBdCj4+CmVuZG9iagozIDAgb2JqCjw8Ci9UeXBlIC9DYXRhbG9nCi9QYWdlcyAyIDAgUgo+PgplbmRvYmoK"
            "NCAwIG9iago8PAovVHlwZSAvUGFnZQovTWVkaWFCb3ggWyAwIDAgNjEyIDc5MiBdCi9SZXNvdXJjZXMgPDwKL0ZvbnQgPDwKL0YxIDUgMCBS"
            "Cj4+Cj4+Ci9Db250ZW50cyA2IDAgUgovUGFyZW50IDIgMCBSCj4+CmVuZG9iago1IDAgb2JqCjw8Ci9UeXBlIC9Gb250Ci9TdWJ0eXBlIC9U"
            "eXBlMQovQmFzZUZvbnQgL0hlbHZldGljYQovRW5jb2RpbmcgL1dpbkFuc2lFbmNvZGluZwo+PgplbmRvYmoKNiAwIG9iago8PAovTGVuZ3Ro"
            "IDM4Cj4+CnN0cmVhbQpCVCAvRjEgMTIgVGYgNzIgNzIwIFRkIChTYXlmYSA3KSBUaiBFVAplbmRzdHJlYW0KZW5kb2JqCnhyZWYKMCA3CjAw"
            "MDAwMDAwMDAgNjU1MzUgZiAKMDAwMDAwMDAxNSAwMDAwMCBuIAowMDAwMDAwMDU0IDAwMDAwIG4gCjAwMDAwMDAxMTMgMDAwMDAgbiAKMDAw"
            "MDAwMDE2MiAwMDAwMCBuIAowMDAwMDAwMjkwIDAwMDAwIG4gCjAwMDAwMDAzODcgMDAwMDAgbiAKdHJhaWxlcgo8PAovU2l6ZSA3Ci9Sb290"
            "IDMgMCBSCi9JbmZvIDEgMCBSCj4+CnN0YXJ0eHJlZgo0NzUKJSVFT0YK"
        ),
        (
            "JVBERi0xLjQKJeLjz9MKMSAwIG9iago8PAovUHJvZHVjZXIgKHB5cGRmKQo+PgplbmRvYmoKMiAwIG9iago8PAovVHlwZSAvUGFnZXMKL0Nv"
            "dW50IDEKL0tpZHMgWyA0IDAgUiBdCj4+CmVuZG9iagozIDAgb2JqCjw8Ci9UeXBlIC9DYXRhbG9nCi9QYWdlcyAyIDAgUgo+PgplbmRvYmoK"
            "NCAwIG9iago8PAovVHlwZSAvUGFnZQovTWVkaWFCb3ggWyAwIDAgNjEyIDc5MiBdCi9SZXNvdXJjZXMgPDwKL0ZvbnQgPDwKL0YxIDUgMCBS"
            "Cj4+Cj4+Ci9Db250ZW50cyA2IDAgUgovUGFyZW50IDIgMCBSCj4+CmVuZG9iago1IDAgb2JqCjw8Ci9UeXBlIC9Gb250Ci9TdWJ0eXBlIC9U"
            "eXBlMQovQmFzZUZvbnQgL0hlbHZldGljYQovRW5jb2RpbmcgL1dpbkFuc2lFbmNvZGluZwo+PgplbmRvYmoKNiAwIG9iago8PAovTGVuZ3Ro"
            "IDM4Cj4+CnN0cmVhbQpCVCAvRjEgMTIgVGYgNzIgNzIwIFRkIChTYXlmYSA4KSBUaiBFVAplbmRzdHJlYW0KZW5kb2JqCnhyZWYKMCA3CjAw"
            "MDAwMDAwMDAgNjU1MzUgZiAKMDAwMDAwMDAxNSAwMDAwMCBuIAowMDAwMDAwMDU0IDAwMDAwIG4gCjAwMDAwMDAxMTMgMDAwMDAgbiAKMDAw"
            "MDAwMDE2MiAwMDAwMCBuIAowMDAwMDAwMjkwIDAwMDAwIG4gCjAwMDAwMDAzODcgMDAwMDAgbiAKdHJhaWxlcgo8PAovU2l6ZSA3Ci9Sb290"
            "IDMgMCBSCi9JbmZvIDEgMCBSCj4+CnN0YXJ0eHJlZgo0NzUKJSVFT0YK"
        ),
        (
            "JVBERi0xLjQKJeLjz9MKMSAwIG9iago8PAovUHJvZHVjZXIgKHB5cGRmKQo+PgplbmRvYmoKMiAwIG9iago8PAovVHlwZSAvUGFnZXMKL0Nv"
            "dW50IDEKL0tpZHMgWyA0IDAgUiBdCj4+CmVuZG9iagozIDAgb2JqCjw8Ci9UeXBlIC9DYXRhbG9nCi9QYWdlcyAyIDAgUgo+PgplbmRvYmoK"
            "NCAwIG9iago8PAovVHlwZSAvUGFnZQovTWVkaWFCb3ggWyAwIDAgNjEyIDc5MiBdCi9SZXNvdXJjZXMgPDwKL0ZvbnQgPDwKL0YxIDUgMCBS"
            "Cj4+Cj4+Ci9Db250ZW50cyA2IDAgUgovUGFyZW50IDIgMCBSCj4+CmVuZG9iago1IDAgb2JqCjw8Ci9UeXBlIC9Gb250Ci9TdWJ0eXBlIC9U"
            "eXBlMQovQmFzZUZvbnQgL0hlbHZldGljYQovRW5jb2RpbmcgL1dpbkFuc2lFbmNvZGluZwo+PgplbmRvYmoKNiAwIG9iago8PAovTGVuZ3Ro"
            "IDM4Cj4+CnN0cmVhbQpCVCAvRjEgMTIgVGYgNzIgNzIwIFRkIChTYXlmYSA5KSBUaiBFVAplbmRzdHJlYW0KZW5kb2JqCnhyZWYKMCA3CjAw"
            "MDAwMDAwMDAgNjU1MzUgZiAKMDAwMDAwMDAxNSAwMDAwMCBuIAowMDAwMDAwMDU0IDAwMDAwIG4gCjAwMDAwMDAxMTMgMDAwMDAgbiAKMDAw"
            "MDAwMDE2MiAwMDAwMCBuIAowMDAwMDAwMjkwIDAwMDAwIG4gCjAwMDAwMDAzODcgMDAwMDAgbiAKdHJhaWxlcgo8PAovU2l6ZSA3Ci9Sb290"
            "IDMgMCBSCi9JbmZvIDEgMCBSCj4+CnN0YXJ0eHJlZgo0NzUKJSVFT0YK"
        ),
        (
            "JVBERi0xLjQKJeLjz9MKMSAwIG9iago8PAovUHJvZHVjZXIgKHB5cGRmKQo+PgplbmRvYmoKMiAwIG9iago8PAovVHlwZSAvUGFnZXMKL0Nv"
            "dW50IDEKL0tpZHMgWyA0IDAgUiBdCj4+CmVuZG9iagozIDAgb2JqCjw8Ci9UeXBlIC9DYXRhbG9nCi9QYWdlcyAyIDAgUgo+PgplbmRvYmoK"
            "NCAwIG9iago8PAovVHlwZSAvUGFnZQovTWVkaWFCb3ggWyAwIDAgNjEyIDc5MiBdCi9SZXNvdXJjZXMgPDwKL0ZvbnQgPDwKL0YxIDUgMCBS"
            "Cj4+Cj4+Ci9Db250ZW50cyA2IDAgUgovUGFyZW50IDIgMCBSCj4+CmVuZG9iago1IDAgb2JqCjw8Ci9UeXBlIC9Gb250Ci9TdWJ0eXBlIC9U"
            "eXBlMQovQmFzZUZvbnQgL0hlbHZldGljYQovRW5jb2RpbmcgL1dpbkFuc2lFbmNvZGluZwo+PgplbmRvYmoKNiAwIG9iago8PAovTGVuZ3Ro"
            "IDM5Cj4+CnN0cmVhbQpCVCAvRjEgMTIgVGYgNzIgNzIwIFRkIChTYXlmYSAxMCkgVGogRVQKZW5kc3RyZWFtCmVuZG9iagp4cmVmCjAgNwow"
            "MDAwMDAwMDAwIDY1NTM1IGYgCjAwMDAwMDAwMTUgMDAwMDAgbiAKMDAwMDAwMDA1NCAwMDAwMCBuIAowMDAwMDAwMTEzIDAwMDAwIG4gCjAw"
            "MDAwMDAxNjIgMDAwMDAgbiAKMDAwMDAwMDI5MCAwMDAwMCBuIAowMDAwMDAwMzg3IDAwMDAwIG4gCnRyYWlsZXIKPDwKL1NpemUgNwovUm9v"
            "dCAzIDAgUgovSW5mbyAxIDAgUgo+PgpzdGFydHhyZWYKNDc2CiUlRU9GCg=="
        ),
        (
            "JVBERi0xLjQKJeLjz9MKMSAwIG9iago8PAovUHJvZHVjZXIgKHB5cGRmKQo+PgplbmRvYmoKMiAwIG9iago8PAovVHlwZSAvUGFnZXMKL0Nv"
            "dW50IDEKL0tpZHMgWyA0IDAgUiBdCj4+CmVuZG9iagozIDAgb2JqCjw8Ci9UeXBlIC9DYXRhbG9nCi9QYWdlcyAyIDAgUgo+PgplbmRvYmoK"
            "NCAwIG9iago8PAovVHlwZSAvUGFnZQovTWVkaWFCb3ggWyAwIDAgNjEyIDc5MiBdCi9SZXNvdXJjZXMgPDwKL0ZvbnQgPDwKL0YxIDUgMCBS"
            "Cj4+Cj4+Ci9Db250ZW50cyA2IDAgUgovUGFyZW50IDIgMCBSCj4+CmVuZG9iago1IDAgb2JqCjw8Ci9UeXBlIC9Gb250Ci9TdWJ0eXBlIC9U"
            "eXBlMQovQmFzZUZvbnQgL0hlbHZldGljYQovRW5jb2RpbmcgL1dpbkFuc2lFbmNvZGluZwo+PgplbmRvYmoKNiAwIG9iago8PAovTGVuZ3Ro"
            "IDM4Cj4+CnN0cmVhbQpCVCAvRjEgMTIgVGYgNzIgNzIwIFRkIChTYXlmYSAxKSBUaiBFVAplbmRzdHJlYW0KZW5kb2JqCnhyZWYKMCA3CjAw"
            "MDAwMDAwMDAgNjU1MzUgZiAKMDAwMDAwMDAxNSAwMDAwMCBuIAowMDAwMDAwMDU0IDAwMDAwIG4gCjAwMDAwMDAxMTMgMDAwMDAgbiAKMDAw"
            "MDAwMDE2MiAwMDAwMCBuIAowMDAwMDAwMjkwIDAwMDAwIG4gCjAwMDAwMDAzODcgMDAwMDAgbiAKdHJhaWxlcgo8PAovU2l6ZSA3Ci9Sb290"
            "IDMgMCBSCi9JbmZvIDEgMCBSCj4+CnN0YXJ0eHJlZgo0NzUKJSVFT0YK"
        ),
        (
            "JVBERi0xLjQKJeLjz9MKMSAwIG9iago8PAovUHJvZHVjZXIgKHB5cGRmKQo+PgplbmRvYmoKMiAwIG9iago8PAovVHlwZSAvUGFnZXMKL0Nv"
            "dW50IDEKL0tpZHMgWyA0IDAgUiBdCj4+CmVuZG9iagozIDAgb2JqCjw8Ci9UeXBlIC9DYXRhbG9nCi9QYWdlcyAyIDAgUgo+PgplbmRvYmoK"
            "NCAwIG9iago8PAovVHlwZSAvUGFnZQovTWVkaWFCb3ggWyAwIDAgNjEyIDc5MiBdCi9SZXNvdXJjZXMgPDwKL0ZvbnQgPDwKL0YxIDUgMCBS"
            "Cj4+Cj4+Ci9Db250ZW50cyA2IDAgUgovUGFyZW50IDIgMCBSCj4+CmVuZG9iago1IDAgb2JqCjw8Ci9UeXBlIC9Gb250Ci9TdWJ0eXBlIC9U"
            "eXBlMQovQmFzZUZvbnQgL0hlbHZldGljYQovRW5jb2RpbmcgL1dpbkFuc2lFbmNvZGluZwo+PgplbmRvYmoKNiAwIG9iago8PAovTGVuZ3Ro"
            "IDM4Cj4+CnN0cmVhbQpCVCAvRjEgMTIgVGYgNzIgNzIwIFRkIChTYXlmYSAyKSBUaiBFVAplbmRzdHJlYW0KZW5kb2JqCnhyZWYKMCA3CjAw"
            "MDAwMDAwMDAgNjU1MzUgZiAKMDAwMDAwMDAxNSAwMDAwMCBuIAowMDAwMDAwMDU0IDAwMDAwIG4gCjAwMDAwMDAxMTMgMDAwMDAgbiAKMDAw"
            "MDAwMDE2MiAwMDAwMCBuIAowMDAwMDAwMjkwIDAwMDAwIG4gCjAwMDAwMDAzODcgMDAwMDAgbiAKdHJhaWxlcgo8PAovU2l6ZSA3Ci9Sb290"
            "IDMgMCBSCi9JbmZvIDEgMCBSCj4+CnN0YXJ0eHJlZgo0NzUKJSVFT0YK"
        ),
        (
            "JVBERi0xLjQKJeLjz9MKMSAwIG9iago8PAovUHJvZHVjZXIgKHB5cGRmKQo+PgplbmRvYmoKMiAwIG9iago8PAovVHlwZSAvUGFnZXMKL0Nv"
            "dW50IDEKL0tpZHMgWyA0IDAgUiBdCj4+CmVuZG9iagozIDAgb2JqCjw8Ci9UeXBlIC9DYXRhbG9nCi9QYWdlcyAyIDAgUgo+PgplbmRvYmoK"
            "NCAwIG9iago8PAovVHlwZSAvUGFnZQovTWVkaWFCb3ggWyAwIDAgNjEyIDc5MiBdCi9SZXNvdXJjZXMgPDwKL0ZvbnQgPDwKL0YxIDUgMCBS"
            "Cj4+Cj4+Ci9Db250ZW50cyA2IDAgUgovUGFyZW50IDIgMCBSCj4+CmVuZG9iago1IDAgb2JqCjw8Ci9UeXBlIC9Gb250Ci9TdWJ0eXBlIC9U"
            "eXBlMQovQmFzZUZvbnQgL0hlbHZldGljYQovRW5jb2RpbmcgL1dpbkFuc2lFbmNvZGluZwo+PgplbmRvYmoKNiAwIG9iago8PAovTGVuZ3Ro"
            "IDM4Cj4+CnN0cmVhbQpCVCAvRjEgMTIgVGYgNzIgNzIwIFRkIChTYXlmYSAzKSBUaiBFVAplbmRzdHJlYW0KZW5kb2JqCnhyZWYKMCA3CjAw"
            "MDAwMDAwMDAgNjU1MzUgZiAKMDAwMDAwMDAxNSAwMDAwMCBuIAowMDAwMDAwMDU0IDAwMDAwIG4gCjAwMDAwMDAxMTMgMDAwMDAgbiAKMDAw"
            "MDAwMDE2MiAwMDAwMCBuIAowMDAwMDAwMjkwIDAwMDAwIG4gCjAwMDAwMDAzODcgMDAwMDAgbiAKdHJhaWxlcgo8PAovU2l6ZSA3Ci9Sb290"
            "IDMgMCBSCi9JbmZvIDEgMCBSCj4+CnN0YXJ0eHJlZgo0NzUKJSVFT0YK"
        ),
        (
            "JVBERi0xLjQKJeLjz9MKMSAwIG9iago8PAovUHJvZHVjZXIgKHB5cGRmKQo+PgplbmRvYmoKMiAwIG9iago8PAovVHlwZSAvUGFnZXMKL0Nv"
            "dW50IDEKL0tpZHMgWyA0IDAgUiBdCj4+CmVuZG9iagozIDAgb2JqCjw8Ci9UeXBlIC9DYXRhbG9nCi9QYWdlcyAyIDAgUgo+PgplbmRvYmoK"
            "NCAwIG9iago8PAovVHlwZSAvUGFnZQovTWVkaWFCb3ggWyAwIDAgNjEyIDc5MiBdCi9SZXNvdXJjZXMgPDwKL0ZvbnQgPDwKL0YxIDUgMCBS"
            "Cj4+Cj4+Ci9Db250ZW50cyA2IDAgUgovUGFyZW50IDIgMCBSCj4+CmVuZG9iago1IDAgb2JqCjw8Ci9UeXBlIC9Gb250Ci9TdWJ0eXBlIC9U"
            "eXBlMQovQmFzZUZvbnQgL0hlbHZldGljYQovRW5jb2RpbmcgL1dpbkFuc2lFbmNvZGluZwo+PgplbmRvYmoKNiAwIG9iago8PAovTGVuZ3Ro"
            "IDM4Cj4+CnN0cmVhbQpCVCAvRjEgMTIgVGYgNzIgNzIwIFRkIChTYXlmYSA0KSBUaiBFVAplbmRzdHJlYW0KZW5kb2JqCnhyZWYKMCA3CjAw"
            "MDAwMDAwMDAgNjU1MzUgZiAKMDAwMDAwMDAxNSAwMDAwMCBuIAowMDAwMDAwMDU0IDAwMDAwIG4gCjAwMDAwMDAxMTMgMDAwMDAgbiAKMDAw"
            "MDAwMDE2MiAwMDAwMCBuIAowMDAwMDAwMjkwIDAwMDAwIG4gCjAwMDAwMDAzODcgMDAwMDAgbiAKdHJhaWxlcgo8PAovU2l6ZSA3Ci9Sb290"
            "IDMgMCBSCi9JbmZvIDEgMCBSCj4+CnN0YXJ0eHJlZgo0NzUKJSVFT0YK"
        ),
        (
            "JVBERi0xLjQKJeLjz9MKMSAwIG9iago8PAovUHJvZHVjZXIgKHB5cGRmKQo+PgplbmRvYmoKMiAwIG9iago8PAovVHlwZSAvUGFnZXMKL0Nv"
            "dW50IDEKL0tpZHMgWyA0IDAgUiBdCj4+CmVuZG9iagozIDAgb2JqCjw8Ci9UeXBlIC9DYXRhbG9nCi9QYWdlcyAyIDAgUgo+PgplbmRvYmoK"
            "NCAwIG9iago8PAovVHlwZSAvUGFnZQovTWVkaWFCb3ggWyAwIDAgNjEyIDc5MiBdCi9SZXNvdXJjZXMgPDwKL0ZvbnQgPDwKL0YxIDUgMCBS"
            "Cj4+Cj4+Ci9Db250ZW50cyA2IDAgUgovUGFyZW50IDIgMCBSCj4+CmVuZG9iago1IDAgb2JqCjw8Ci9UeXBlIC9Gb250Ci9TdWJ0eXBlIC9U"
            "eXBlMQovQmFzZUZvbnQgL0hlbHZldGljYQovRW5jb2RpbmcgL1dpbkFuc2lFbmNvZGluZwo+PgplbmRvYmoKNiAwIG9iago8PAovTGVuZ3Ro"
            "IDM4Cj4+CnN0cmVhbQpCVCAvRjEgMTIgVGYgNzIgNzIwIFRkIChTYXlmYSA1KSBUaiBFVAplbmRzdHJlYW0KZW5kb2JqCnhyZWYKMCA3CjAw"
            "MDAwMDAwMDAgNjU1MzUgZiAKMDAwMDAwMDAxNSAwMDAwMCBuIAowMDAwMDAwMDU0IDAwMDAwIG4gCjAwMDAwMDAxMTMgMDAwMDAgbiAKMDAw"
            "MDAwMDE2MiAwMDAwMCBuIAowMDAwMDAwMjkwIDAwMDAwIG4gCjAwMDAwMDAzODcgMDAwMDAgbiAKdHJhaWxlcgo8PAovU2l6ZSA3Ci9Sb290"
            "IDMgMCBSCi9JbmZvIDEgMCBSCj4+CnN0YXJ0eHJlZgo0NzUKJSVFT0YK"
        ),
        (
            "JVBERi0xLjQKJeLjz9MKMSAwIG9iago8PAovUHJvZHVjZXIgKHB5cGRmKQo+PgplbmRvYmoKMiAwIG9iago8PAovVHlwZSAvUGFnZXMKL0Nv"
            "dW50IDEKL0tpZHMgWyA0IDAgUiBdCj4+CmVuZG9iagozIDAgb2JqCjw8Ci9UeXBlIC9DYXRhbG9nCi9QYWdlcyAyIDAgUgo+PgplbmRvYmoK"
            "NCAwIG9iago8PAovVHlwZSAvUGFnZQovTWVkaWFCb3ggWyAwIDAgNjEyIDc5MiBdCi9SZXNvdXJjZXMgPDwKL0ZvbnQgPDwKL0YxIDUgMCBS"
            "Cj4+Cj4+Ci9Db250ZW50cyA2IDAgUgovUGFyZW50IDIgMCBSCj4+CmVuZG9iago1IDAgb2JqCjw8Ci9UeXBlIC9Gb250Ci9TdWJ0eXBlIC9U"
            "eXBlMQovQmFzZUZvbnQgL0hlbHZldGljYQovRW5jb2RpbmcgL1dpbkFuc2lFbmNvZGluZwo+PgplbmRvYmoKNiAwIG9iago8PAovTGVuZ3Ro"
            "IDM4Cj4+CnN0cmVhbQpCVCAvRjEgMTIgVGYgNzIgNzIwIFRkIChTYXlmYSA2KSBUaiBFVAplbmRzdHJlYW0KZW5kb2JqCnhyZWYKMCA3CjAw"
            "MDAwMDAwMDAgNjU1MzUgZiAKMDAwMDAwMDAxNSAwMDAwMCBuIAowMDAwMDAwMDU0IDAwMDAwIG4gCjAwMDAwMDAxMTMgMDAwMDAgbiAKMDAw"
            "MDAwMDE2MiAwMDAwMCBuIAowMDAwMDAwMjkwIDAwMDAwIG4gCjAwMDAwMDAzODcgMDAwMDAgbiAKdHJhaWxlcgo8PAovU2l6ZSA3Ci9Sb290"
            "IDMgMCBSCi9JbmZvIDEgMCBSCj4+CnN0YXJ0eHJlZgo0NzUKJSVFT0YK"
        ),
        (
            "JVBERi0xLjQKJeLjz9MKMSAwIG9iago8PAovUHJvZHVjZXIgKHB5cGRmKQo+PgplbmRvYmoKMiAwIG9iago8PAovVHlwZSAvUGFnZXMKL0Nv"
            "dW50IDEKL0tpZHMgWyA0IDAgUiBdCj4+CmVuZG9iagozIDAgb2JqCjw8Ci9UeXBlIC9DYXRhbG9nCi9QYWdlcyAyIDAgUgo+PgplbmRvYmoK"
            "NCAwIG9iago8PAovVHlwZSAvUGFnZQovTWVkaWFCb3ggWyAwIDAgNjEyIDc5MiBdCi9SZXNvdXJjZXMgPDwKL0ZvbnQgPDwKL0YxIDUgMCBS"
            "Cj4+Cj4+Ci9Db250ZW50cyA2IDAgUgovUGFyZW50IDIgMCBSCj4+CmVuZG9iago1IDAgb2JqCjw8Ci9UeXBlIC9Gb250Ci9TdWJ0eXBlIC9U"
            "eXBlMQovQmFzZUZvbnQgL0hlbHZldGljYQovRW5jb2RpbmcgL1dpbkFuc2lFbmNvZGluZwo+PgplbmRvYmoKNiAwIG9iago8PAovTGVuZ3Ro"
            "IDM4Cj4+CnN0cmVhbQpCVCAvRjEgMTIgVGYgNzIgNzIwIFRkIChTYXlmYSA3KSBUaiBFVAplbmRzdHJlYW0KZW5kb2JqCnhyZWYKMCA3CjAw"
            "MDAwMDAwMDAgNjU1MzUgZiAKMDAwMDAwMDAxNSAwMDAwMCBuIAowMDAwMDAwMDU0IDAwMDAwIG4gCjAwMDAwMDAxMTMgMDAwMDAgbiAKMDAw"
            "MDAwMDE2MiAwMDAwMCBuIAowMDAwMDAwMjkwIDAwMDAwIG4gCjAwMDAwMDAzODcgMDAwMDAgbiAKdHJhaWxlcgo8PAovU2l6ZSA3Ci9Sb290"
            "IDMgMCBSCi9JbmZvIDEgMCBSCj4+CnN0YXJ0eHJlZgo0NzUKJSVFT0YK"
        ),
        (
            "JVBERi0xLjQKJeLjz9MKMSAwIG9iago8PAovUHJvZHVjZXIgKHB5cGRmKQo+PgplbmRvYmoKMiAwIG9iago8PAovVHlwZSAvUGFnZXMKL0Nv"
            "dW50IDEKL0tpZHMgWyA0IDAgUiBdCj4+CmVuZG9iagozIDAgb2JqCjw8Ci9UeXBlIC9DYXRhbG9nCi9QYWdlcyAyIDAgUgo+PgplbmRvYmoK"
            "NCAwIG9iago8PAovVHlwZSAvUGFnZQovTWVkaWFCb3ggWyAwIDAgNjEyIDc5MiBdCi9SZXNvdXJjZXMgPDwKL0ZvbnQgPDwKL0YxIDUgMCBS"
            "Cj4+Cj4+Ci9Db250ZW50cyA2IDAgUgovUGFyZW50IDIgMCBSCj4+CmVuZG9iago1IDAgb2JqCjw8Ci9UeXBlIC9Gb250Ci9TdWJ0eXBlIC9U"
            "eXBlMQovQmFzZUZvbnQgL0hlbHZldGljYQovRW5jb2RpbmcgL1dpbkFuc2lFbmNvZGluZwo+PgplbmRvYmoKNiAwIG9iago8PAovTGVuZ3Ro"
            "IDM4Cj4+CnN0cmVhbQpCVCAvRjEgMTIgVGYgNzIgNzIwIFRkIChTYXlmYSA4KSBUaiBFVAplbmRzdHJlYW0KZW5kb2JqCnhyZWYKMCA3CjAw"
            "MDAwMDAwMDAgNjU1MzUgZiAKMDAwMDAwMDAxNSAwMDAwMCBuIAowMDAwMDAwMDU0IDAwMDAwIG4gCjAwMDAwMDAxMTMgMDAwMDAgbiAKMDAw"
            "MDAwMDE2MiAwMDAwMCBuIAowMDAwMDAwMjkwIDAwMDAwIG4gCjAwMDAwMDAzODcgMDAwMDAgbiAKdHJhaWxlcgo8PAovU2l6ZSA3Ci9Sb290"
            "IDMgMCBSCi9JbmZvIDEgMCBSCj4+CnN0YXJ0eHJlZgo0NzUKJSVFT0YK"
        ),
        (
            "JVBERi0xLjQKJeLjz9MKMSAwIG9iago8PAovUHJvZHVjZXIgKHB5cGRmKQo+PgplbmRvYmoKMiAwIG9iago8PAovVHlwZSAvUGFnZXMKL0Nv"
            "dW50IDEKL0tpZHMgWyA0IDAgUiBdCj4+CmVuZG9iagozIDAgb2JqCjw8Ci9UeXBlIC9DYXRhbG9nCi9QYWdlcyAyIDAgUgo+PgplbmRvYmoK"
            "NCAwIG9iago8PAovVHlwZSAvUGFnZQovTWVkaWFCb3ggWyAwIDAgNjEyIDc5MiBdCi9SZXNvdXJjZXMgPDwKL0ZvbnQgPDwKL0YxIDUgMCBS"
            "Cj4+Cj4+Ci9Db250ZW50cyA2IDAgUgovUGFyZW50IDIgMCBSCj4+CmVuZG9iago1IDAgb2JqCjw8Ci9UeXBlIC9Gb250Ci9TdWJ0eXBlIC9U"
            "eXBlMQovQmFzZUZvbnQgL0hlbHZldGljYQovRW5jb2RpbmcgL1dpbkFuc2lFbmNvZGluZwo+PgplbmRvYmoKNiAwIG9iago8PAovTGVuZ3Ro"
            "IDM4Cj4+CnN0cmVhbQpCVCAvRjEgMTIgVGYgNzIgNzIwIFRkIChTYXlmYSA5KSBUaiBFVAplbmRzdHJlYW0KZW5kb2JqCnhyZWYKMCA3CjAw"
            "MDAwMDAwMDAgNjU1MzUgZiAKMDAwMDAwMDAxNSAwMDAwMCBuIAowMDAwMDAwMDU0IDAwMDAwIG4gCjAwMDAwMDAxMTMgMDAwMDAgbiAKMDAw"
            "MDAwMDE2MiAwMDAwMCBuIAowMDAwMDAwMjkwIDAwMDAwIG4gCjAwMDAwMDAzODcgMDAwMDAgbiAKdHJhaWxlcgo8PAovU2l6ZSA3Ci9Sb290"
            "IDMgMCBSCi9JbmZvIDEgMCBSCj4+CnN0YXJ0eHJlZgo0NzUKJSVFT0YK"
        ),
        (
            "JVBERi0xLjQKJeLjz9MKMSAwIG9iago8PAovUHJvZHVjZXIgKHB5cGRmKQo+PgplbmRvYmoKMiAwIG9iago8PAovVHlwZSAvUGFnZXMKL0Nv"
            "dW50IDEKL0tpZHMgWyA0IDAgUiBdCj4+CmVuZG9iagozIDAgb2JqCjw8Ci9UeXBlIC9DYXRhbG9nCi9QYWdlcyAyIDAgUgo+PgplbmRvYmoK"
            "NCAwIG9iago8PAovVHlwZSAvUGFnZQovTWVkaWFCb3ggWyAwIDAgNjEyIDc5MiBdCi9SZXNvdXJjZXMgPDwKL0ZvbnQgPDwKL0YxIDUgMCBS"
            "Cj4+Cj4+Ci9Db250ZW50cyA2IDAgUgovUGFyZW50IDIgMCBSCj4+CmVuZG9iago1IDAgb2JqCjw8Ci9UeXBlIC9Gb250Ci9TdWJ0eXBlIC9U"
            "eXBlMQovQmFzZUZvbnQgL0hlbHZldGljYQovRW5jb2RpbmcgL1dpbkFuc2lFbmNvZGluZwo+PgplbmRvYmoKNiAwIG9iago8PAovTGVuZ3Ro"
            "IDM5Cj4+CnN0cmVhbQpCVCAvRjEgMTIgVGYgNzIgNzIwIFRkIChTYXlmYSAxMCkgVGogRVQKZW5kc3RyZWFtCmVuZG9iagp4cmVmCjAgNwow"
            "MDAwMDAwMDAwIDY1NTM1IGYgCjAwMDAwMDAwMTUgMDAwMDAgbiAKMDAwMDAwMDA1NCAwMDAwMCBuIAowMDAwMDAwMTEzIDAwMDAwIG4gCjAw"
            "MDAwMDAxNjIgMDAwMDAgbiAKMDAwMDAwMDI5MCAwMDAwMCBuIAowMDAwMDAwMzg3IDAwMDAwIG4gCnRyYWlsZXIKPDwKL1NpemUgNwovUm9v"
            "dCAzIDAgUgovSW5mbyAxIDAgUgo+PgpzdGFydHhyZWYKNDc2CiUlRU9GCg=="
        ),
        (
            "JVBERi0xLjQKJeLjz9MKMSAwIG9iago8PAovUHJvZHVjZXIgKHB5cGRmKQo+PgplbmRvYmoKMiAwIG9iago8PAovVHlwZSAvUGFnZXMKL0Nv"
            "dW50IDEKL0tpZHMgWyA0IDAgUiBdCj4+CmVuZG9iagozIDAgb2JqCjw8Ci9UeXBlIC9DYXRhbG9nCi9QYWdlcyAyIDAgUgo+PgplbmRvYmoK"
            "NCAwIG9iago8PAovVHlwZSAvUGFnZQovTWVkaWFCb3ggWyAwIDAgNjEyIDc5MiBdCi9SZXNvdXJjZXMgPDwKL0ZvbnQgPDwKL0YxIDUgMCBS"
            "Cj4+Cj4+Ci9Db250ZW50cyA2IDAgUgovUGFyZW50IDIgMCBSCj4+CmVuZG9iago1IDAgb2JqCjw8Ci9UeXBlIC9Gb250Ci9TdWJ0eXBlIC9U"
            "eXBlMQovQmFzZUZvbnQgL0hlbHZldGljYQovRW5jb2RpbmcgL1dpbkFuc2lFbmNvZGluZwo+PgplbmRvYmoKNiAwIG9iago8PAovTGVuZ3Ro"
            "IDM4Cj4+CnN0cmVhbQpCVCAvRjEgMTIgVGYgNzIgNzIwIFRkIChTYXlmYSAxKSBUaiBFVAplbmRzdHJlYW0KZW5kb2JqCnhyZWYKMCA3CjAw"
            "MDAwMDAwMDAgNjU1MzUgZiAKMDAwMDAwMDAxNSAwMDAwMCBuIAowMDAwMDAwMDU0IDAwMDAwIG4gCjAwMDAwMDAxMTMgMDAwMDAgbiAKMDAw"
            "MDAwMDE2MiAwMDAwMCBuIAowMDAwMDAwMjkwIDAwMDAwIG4gCjAwMDAwMDAzODcgMDAwMDAgbiAKdHJhaWxlcgo8PAovU2l6ZSA3Ci9Sb290"
            "IDMgMCBSCi9JbmZvIDEgMCBSCj4+CnN0YXJ0eHJlZgo0NzUKJSVFT0YK"
        ),
        (
            "JVBERi0xLjQKJeLjz9MKMSAwIG9iago8PAovUHJvZHVjZXIgKHB5cGRmKQo+PgplbmRvYmoKMiAwIG9iago8PAovVHlwZSAvUGFnZXMKL0Nv"
            "dW50IDEKL0tpZHMgWyA0IDAgUiBdCj4+CmVuZG9iagozIDAgb2JqCjw8Ci9UeXBlIC9DYXRhbG9nCi9QYWdlcyAyIDAgUgo+PgplbmRvYmoK"
            "NCAwIG9iago8PAovVHlwZSAvUGFnZQovTWVkaWFCb3ggWyAwIDAgNjEyIDc5MiBdCi9SZXNvdXJjZXMgPDwKL0ZvbnQgPDwKL0YxIDUgMCBS"
            "Cj4+Cj4+Ci9Db250ZW50cyA2IDAgUgovUGFyZW50IDIgMCBSCj4+CmVuZG9iago1IDAgb2JqCjw8Ci9UeXBlIC9Gb250Ci9TdWJ0eXBlIC9U"
            "eXBlMQovQmFzZUZvbnQgL0hlbHZldGljYQovRW5jb2RpbmcgL1dpbkFuc2lFbmNvZGluZwo+PgplbmRvYmoKNiAwIG9iago8PAovTGVuZ3Ro"
            "IDM4Cj4+CnN0cmVhbQpCVCAvRjEgMTIgVGYgNzIgNzIwIFRkIChTYXlmYSAyKSBUaiBFVAplbmRzdHJlYW0KZW5kb2JqCnhyZWYKMCA3CjAw"
            "MDAwMDAwMDAgNjU1MzUgZiAKMDAwMDAwMDAxNSAwMDAwMCBuIAowMDAwMDAwMDU0IDAwMDAwIG4gCjAwMDAwMDAxMTMgMDAwMDAgbiAKMDAw"
            "MDAwMDE2MiAwMDAwMCBuIAowMDAwMDAwMjkwIDAwMDAwIG4gCjAwMDAwMDAzODcgMDAwMDAgbiAKdHJhaWxlcgo8PAovU2l6ZSA3Ci9Sb290"
            "IDMgMCBSCi9JbmZvIDEgMCBSCj4+CnN0YXJ0eHJlZgo0NzUKJSVFT0YK"
        ),
        (
            "JVBERi0xLjQKJeLjz9MKMSAwIG9iago8PAovUHJvZHVjZXIgKHB5cGRmKQo+PgplbmRvYmoKMiAwIG9iago8PAovVHlwZSAvUGFnZXMKL0Nv"
            "dW50IDEKL0tpZHMgWyA0IDAgUiBdCj4+CmVuZG9iagozIDAgb2JqCjw8Ci9UeXBlIC9DYXRhbG9nCi9QYWdlcyAyIDAgUgo+PgplbmRvYmoK"
            "NCAwIG9iago8PAovVHlwZSAvUGFnZQovTWVkaWFCb3ggWyAwIDAgNjEyIDc5MiBdCi9SZXNvdXJjZXMgPDwKL0ZvbnQgPDwKL0YxIDUgMCBS"
            "Cj4+Cj4+Ci9Db250ZW50cyA2IDAgUgovUGFyZW50IDIgMCBSCj4+CmVuZG9iago1IDAgb2JqCjw8Ci9UeXBlIC9Gb250Ci9TdWJ0eXBlIC9U"
            "eXBlMQovQmFzZUZvbnQgL0hlbHZldGljYQovRW5jb2RpbmcgL1dpbkFuc2lFbmNvZGluZwo+PgplbmRvYmoKNiAwIG9iago8PAovTGVuZ3Ro"
            "IDM4Cj4+CnN0cmVhbQpCVCAvRjEgMTIgVGYgNzIgNzIwIFRkIChTYXlmYSAzKSBUaiBFVAplbmRzdHJlYW0KZW5kb2JqCnhyZWYKMCA3CjAw"
            "MDAwMDAwMDAgNjU1MzUgZiAKMDAwMDAwMDAxNSAwMDAwMCBuIAowMDAwMDAwMDU0IDAwMDAwIG4gCjAwMDAwMDAxMTMgMDAwMDAgbiAKMDAw"
            "MDAwMDE2MiAwMDAwMCBuIAowMDAwMDAwMjkwIDAwMDAwIG4gCjAwMDAwMDAzODcgMDAwMDAgbiAKdHJhaWxlcgo8PAovU2l6ZSA3Ci9Sb290"
            "IDMgMCBSCi9JbmZvIDEgMCBSCj4+CnN0YXJ0eHJlZgo0NzUKJSVFT0YK"
        ),
        (
            "JVBERi0xLjQKJeLjz9MKMSAwIG9iago8PAovUHJvZHVjZXIgKHB5cGRmKQo+PgplbmRvYmoKMiAwIG9iago8PAovVHlwZSAvUGFnZXMKL0Nv"
            "dW50IDEKL0tpZHMgWyA0IDAgUiBdCj4+CmVuZG9iagozIDAgb2JqCjw8Ci9UeXBlIC9DYXRhbG9nCi9QYWdlcyAyIDAgUgo+PgplbmRvYmoK"
            "NCAwIG9iago8PAovVHlwZSAvUGFnZQovTWVkaWFCb3ggWyAwIDAgNjEyIDc5MiBdCi9SZXNvdXJjZXMgPDwKL0ZvbnQgPDwKL0YxIDUgMCBS"
            "Cj4+Cj4+Ci9Db250ZW50cyA2IDAgUgovUGFyZW50IDIgMCBSCj4+CmVuZG9iago1IDAgb2JqCjw8Ci9UeXBlIC9Gb250Ci9TdWJ0eXBlIC9U"
            "eXBlMQovQmFzZUZvbnQgL0hlbHZldGljYQovRW5jb2RpbmcgL1dpbkFuc2lFbmNvZGluZwo+PgplbmRvYmoKNiAwIG9iago8PAovTGVuZ3Ro"
            "IDM4Cj4+CnN0cmVhbQpCVCAvRjEgMTIgVGYgNzIgNzIwIFRkIChTYXlmYSA0KSBUaiBFVAplbmRzdHJlYW0KZW5kb2JqCnhyZWYKMCA3CjAw"
            "MDAwMDAwMDAgNjU1MzUgZiAKMDAwMDAwMDAxNSAwMDAwMCBuIAowMDAwMDAwMDU0IDAwMDAwIG4gCjAwMDAwMDAxMTMgMDAwMDAgbiAKMDAw"
            "MDAwMDE2MiAwMDAwMCBuIAowMDAwMDAwMjkwIDAwMDAwIG4gCjAwMDAwMDAzODcgMDAwMDAgbiAKdHJhaWxlcgo8PAovU2l6ZSA3Ci9Sb290"
            "IDMgMCBSCi9JbmZvIDEgMCBSCj4+CnN0YXJ0eHJlZgo0NzUKJSVFT0YK"
        ),
        (
            "JVBERi0xLjQKJeLjz9MKMSAwIG9iago8PAovUHJvZHVjZXIgKHB5cGRmKQo+PgplbmRvYmoKMiAwIG9iago8PAovVHlwZSAvUGFnZXMKL0Nv"
            "dW50IDEKL0tpZHMgWyA0IDAgUiBdCj4+CmVuZG9iagozIDAgb2JqCjw8Ci9UeXBlIC9DYXRhbG9nCi9QYWdlcyAyIDAgUgo+PgplbmRvYmoK"
            "NCAwIG9iago8PAovVHlwZSAvUGFnZQovTWVkaWFCb3ggWyAwIDAgNjEyIDc5MiBdCi9SZXNvdXJjZXMgPDwKL0ZvbnQgPDwKL0YxIDUgMCBS"
            "Cj4+Cj4+Ci9Db250ZW50cyA2IDAgUgovUGFyZW50IDIgMCBSCj4+CmVuZG9iago1IDAgb2JqCjw8Ci9UeXBlIC9Gb250Ci9TdWJ0eXBlIC9U"
            "eXBlMQovQmFzZUZvbnQgL0hlbHZldGljYQovRW5jb2RpbmcgL1dpbkFuc2lFbmNvZGluZwo+PgplbmRvYmoKNiAwIG9iago8PAovTGVuZ3Ro"
            "IDM4Cj4+CnN0cmVhbQpCVCAvRjEgMTIgVGYgNzIgNzIwIFRkIChTYXlmYSA1KSBUaiBFVAplbmRzdHJlYW0KZW5kb2JqCnhyZWYKMCA3CjAw"
            "MDAwMDAwMDAgNjU1MzUgZiAKMDAwMDAwMDAxNSAwMDAwMCBuIAowMDAwMDAwMDU0IDAwMDAwIG4gCjAwMDAwMDAxMTMgMDAwMDAgbiAKMDAw"
            "MDAwMDE2MiAwMDAwMCBuIAowMDAwMDAwMjkwIDAwMDAwIG4gCjAwMDAwMDAzODcgMDAwMDAgbiAKdHJhaWxlcgo8PAovU2l6ZSA3Ci9Sb290"
            "IDMgMCBSCi9JbmZvIDEgMCBSCj4+CnN0YXJ0eHJlZgo0NzUKJSVFT0YK"
        ),
        (
            "JVBERi0xLjQKJeLjz9MKMSAwIG9iago8PAovUHJvZHVjZXIgKHB5cGRmKQo+PgplbmRvYmoKMiAwIG9iago8PAovVHlwZSAvUGFnZXMKL0Nv"
            "dW50IDEKL0tpZHMgWyA0IDAgUiBdCj4+CmVuZG9iagozIDAgb2JqCjw8Ci9UeXBlIC9DYXRhbG9nCi9QYWdlcyAyIDAgUgo+PgplbmRvYmoK"
            "NCAwIG9iago8PAovVHlwZSAvUGFnZQovTWVkaWFCb3ggWyAwIDAgNjEyIDc5MiBdCi9SZXNvdXJjZXMgPDwKL0ZvbnQgPDwKL0YxIDUgMCBS"
            "Cj4+Cj4+Ci9Db250ZW50cyA2IDAgUgovUGFyZW50IDIgMCBSCj4+CmVuZG9iago1IDAgb2JqCjw8Ci9UeXBlIC9Gb250Ci9TdWJ0eXBlIC9U"
            "eXBlMQovQmFzZUZvbnQgL0hlbHZldGljYQovRW5jb2RpbmcgL1dpbkFuc2lFbmNvZGluZwo+PgplbmRvYmoKNiAwIG9iago8PAovTGVuZ3Ro"
            "IDM4Cj4+CnN0cmVhbQpCVCAvRjEgMTIgVGYgNzIgNzIwIFRkIChTYXlmYSA2KSBUaiBFVAplbmRzdHJlYW0KZW5kb2JqCnhyZWYKMCA3CjAw"
            "MDAwMDAwMDAgNjU1MzUgZiAKMDAwMDAwMDAxNSAwMDAwMCBuIAowMDAwMDAwMDU0IDAwMDAwIG4gCjAwMDAwMDAxMTMgMDAwMDAgbiAKMDAw"
            "MDAwMDE2MiAwMDAwMCBuIAowMDAwMDAwMjkwIDAwMDAwIG4gCjAwMDAwMDAzODcgMDAwMDAgbiAKdHJhaWxlcgo8PAovU2l6ZSA3Ci9Sb290"
            "IDMgMCBSCi9JbmZvIDEgMCBSCj4+CnN0YXJ0eHJlZgo0NzUKJSVFT0YK"
        ),
        (
            "JVBERi0xLjQKJeLjz9MKMSAwIG9iago8PAovUHJvZHVjZXIgKHB5cGRmKQo+PgplbmRvYmoKMiAwIG9iago8PAovVHlwZSAvUGFnZXMKL0Nv"
            "dW50IDEKL0tpZHMgWyA0IDAgUiBdCj4+CmVuZG9iagozIDAgb2JqCjw8Ci9UeXBlIC9DYXRhbG9nCi9QYWdlcyAyIDAgUgo+PgplbmRvYmoK"
            "NCAwIG9iago8PAovVHlwZSAvUGFnZQovTWVkaWFCb3ggWyAwIDAgNjEyIDc5MiBdCi9SZXNvdXJjZXMgPDwKL0ZvbnQgPDwKL0YxIDUgMCBS"
            "Cj4+Cj4+Ci9Db250ZW50cyA2IDAgUgovUGFyZW50IDIgMCBSCj4+CmVuZG9iago1IDAgb2JqCjw8Ci9UeXBlIC9Gb250Ci9TdWJ0eXBlIC9U"
            "eXBlMQovQmFzZUZvbnQgL0hlbHZldGljYQovRW5jb2RpbmcgL1dpbkFuc2lFbmNvZGluZwo+PgplbmRvYmoKNiAwIG9iago8PAovTGVuZ3Ro"
            "IDM4Cj4+CnN0cmVhbQpCVCAvRjEgMTIgVGYgNzIgNzIwIFRkIChTYXlmYSA3KSBUaiBFVAplbmRzdHJlYW0KZW5kb2JqCnhyZWYKMCA3CjAw"
            "MDAwMDAwMDAgNjU1MzUgZiAKMDAwMDAwMDAxNSAwMDAwMCBuIAowMDAwMDAwMDU0IDAwMDAwIG4gCjAwMDAwMDAxMTMgMDAwMDAgbiAKMDAw"
            "MDAwMDE2MiAwMDAwMCBuIAowMDAwMDAwMjkwIDAwMDAwIG4gCjAwMDAwMDAzODcgMDAwMDAgbiAKdHJhaWxlcgo8PAovU2l6ZSA3Ci9Sb290"
            "IDMgMCBSCi9JbmZvIDEgMCBSCj4+CnN0YXJ0eHJlZgo0NzUKJSVFT0YK"
        ),
        (
            "JVBERi0xLjQKJeLjz9MKMSAwIG9iago8PAovUHJvZHVjZXIgKHB5cGRmKQo+PgplbmRvYmoKMiAwIG9iago8PAovVHlwZSAvUGFnZXMKL0Nv"
            "dW50IDEKL0tpZHMgWyA0IDAgUiBdCj4+CmVuZG9iagozIDAgb2JqCjw8Ci9UeXBlIC9DYXRhbG9nCi9QYWdlcyAyIDAgUgo+PgplbmRvYmoK"
            "NCAwIG9iago8PAovVHlwZSAvUGFnZQovTWVkaWFCb3ggWyAwIDAgNjEyIDc5MiBdCi9SZXNvdXJjZXMgPDwKL0ZvbnQgPDwKL0YxIDUgMCBS"
            "Cj4+Cj4+Ci9Db250ZW50cyA2IDAgUgovUGFyZW50IDIgMCBSCj4+CmVuZG9iago1IDAgb2JqCjw8Ci9UeXBlIC9Gb250Ci9TdWJ0eXBlIC9U"
            "eXBlMQovQmFzZUZvbnQgL0hlbHZldGljYQovRW5jb2RpbmcgL1dpbkFuc2lFbmNvZGluZwo+PgplbmRvYmoKNiAwIG9iago8PAovTGVuZ3Ro"
            "IDM4Cj4+CnN0cmVhbQpCVCAvRjEgMTIgVGYgNzIgNzIwIFRkIChTYXlmYSA4KSBUaiBFVAplbmRzdHJlYW0KZW5kb2JqCnhyZWYKMCA3CjAw"
            "MDAwMDAwMDAgNjU1MzUgZiAKMDAwMDAwMDAxNSAwMDAwMCBuIAowMDAwMDAwMDU0IDAwMDAwIG4gCjAwMDAwMDAxMTMgMDAwMDAgbiAKMDAw"
            "MDAwMDE2MiAwMDAwMCBuIAowMDAwMDAwMjkwIDAwMDAwIG4gCjAwMDAwMDAzODcgMDAwMDAgbiAKdHJhaWxlcgo8PAovU2l6ZSA3Ci9Sb290"
            "IDMgMCBSCi9JbmZvIDEgMCBSCj4+CnN0YXJ0eHJlZgo0NzUKJSVFT0YK"
        ),
        (
            "JVBERi0xLjQKJeLjz9MKMSAwIG9iago8PAovUHJvZHVjZXIgKHB5cGRmKQo+PgplbmRvYmoKMiAwIG9iago8PAovVHlwZSAvUGFnZXMKL0Nv"
            "dW50IDEKL0tpZHMgWyA0IDAgUiBdCj4+CmVuZG9iagozIDAgb2JqCjw8Ci9UeXBlIC9DYXRhbG9nCi9QYWdlcyAyIDAgUgo+PgplbmRvYmoK"
            "NCAwIG9iago8PAovVHlwZSAvUGFnZQovTWVkaWFCb3ggWyAwIDAgNjEyIDc5MiBdCi9SZXNvdXJjZXMgPDwKL0ZvbnQgPDwKL0YxIDUgMCBS"
            "Cj4+Cj4+Ci9Db250ZW50cyA2IDAgUgovUGFyZW50IDIgMCBSCj4+CmVuZG9iago1IDAgb2JqCjw8Ci9UeXBlIC9Gb250Ci9TdWJ0eXBlIC9U"
            "eXBlMQovQmFzZUZvbnQgL0hlbHZldGljYQovRW5jb2RpbmcgL1dpbkFuc2lFbmNvZGluZwo+PgplbmRvYmoKNiAwIG9iago8PAovTGVuZ3Ro"
            "IDM4Cj4+CnN0cmVhbQpCVCAvRjEgMTIgVGYgNzIgNzIwIFRkIChTYXlmYSA5KSBUaiBFVAplbmRzdHJlYW0KZW5kb2JqCnhyZWYKMCA3CjAw"
            "MDAwMDAwMDAgNjU1MzUgZiAKMDAwMDAwMDAxNSAwMDAwMCBuIAowMDAwMDAwMDU0IDAwMDAwIG4gCjAwMDAwMDAxMTMgMDAwMDAgbiAKMDAw"
            "MDAwMDE2MiAwMDAwMCBuIAowMDAwMDAwMjkwIDAwMDAwIG4gCjAwMDAwMDAzODcgMDAwMDAgbiAKdHJhaWxlcgo8PAovU2l6ZSA3Ci9Sb290"
            "IDMgMCBSCi9JbmZvIDEgMCBSCj4+CnN0YXJ0eHJlZgo0NzUKJSVFT0YK"
        ),
        (
            "JVBERi0xLjQKJeLjz9MKMSAwIG9iago8PAovUHJvZHVjZXIgKHB5cGRmKQo+PgplbmRvYmoKMiAwIG9iago8PAovVHlwZSAvUGFnZXMKL0Nv"
            "dW50IDEKL0tpZHMgWyA0IDAgUiBdCj4+CmVuZG9iagozIDAgb2JqCjw8Ci9UeXBlIC9DYXRhbG9nCi9QYWdlcyAyIDAgUgo+PgplbmRvYmoK"
            "NCAwIG9iago8PAovVHlwZSAvUGFnZQovTWVkaWFCb3ggWyAwIDAgNjEyIDc5MiBdCi9SZXNvdXJjZXMgPDwKL0ZvbnQgPDwKL0YxIDUgMCBS"
            "Cj4+Cj4+Ci9Db250ZW50cyA2IDAgUgovUGFyZW50IDIgMCBSCj4+CmVuZG9iago1IDAgb2JqCjw8Ci9UeXBlIC9Gb250Ci9TdWJ0eXBlIC9U"
            "eXBlMQovQmFzZUZvbnQgL0hlbHZldGljYQovRW5jb2RpbmcgL1dpbkFuc2lFbmNvZGluZwo+PgplbmRvYmoKNiAwIG9iago8PAovTGVuZ3Ro"
            "IDM5Cj4+CnN0cmVhbQpCVCAvRjEgMTIgVGYgNzIgNzIwIFRkIChTYXlmYSAxMCkgVGogRVQKZW5kc3RyZWFtCmVuZG9iagp4cmVmCjAgNwow"
            "MDAwMDAwMDAwIDY1NTM1IGYgCjAwMDAwMDAwMTUgMDAwMDAgbiAKMDAwMDAwMDA1NCAwMDAwMCBuIAowMDAwMDAwMTEzIDAwMDAwIG4gCjAw"
            "MDAwMDAxNjIgMDAwMDAgbiAKMDAwMDAwMDI5MCAwMDAwMCBuIAowMDAwMDAwMzg3IDAwMDAwIG4gCnRyYWlsZXIKPDwKL1NpemUgNwovUm9v"
            "dCAzIDAgUgovSW5mbyAxIDAgUgo+PgpzdGFydHhyZWYKNDc2CiUlRU9GCg=="
        ),
        (
            "JVBERi0xLjQKJeLjz9MKMSAwIG9iago8PAovUHJvZHVjZXIgKHB5cGRmKQo+PgplbmRvYmoKMiAwIG9iago8PAovVHlwZSAvUGFnZXMKL0Nv"
            "dW50IDEKL0tpZHMgWyA0IDAgUiBdCj4+CmVuZG9iagozIDAgb2JqCjw8Ci9UeXBlIC9DYXRhbG9nCi9QYWdlcyAyIDAgUgo+PgplbmRvYmoK"
            "NCAwIG9iago8PAovVHlwZSAvUGFnZQovTWVkaWFCb3ggWyAwIDAgNjEyIDc5MiBdCi9SZXNvdXJjZXMgPDwKL0ZvbnQgPDwKL0YxIDUgMCBS"
            "Cj4+Cj4+Ci9Db250ZW50cyA2IDAgUgovUGFyZW50IDIgMCBSCj4+CmVuZG9iago1IDAgb2JqCjw8Ci9UeXBlIC9Gb250Ci9TdWJ0eXBlIC9U"
            "eXBlMQovQmFzZUZvbnQgL0hlbHZldGljYQovRW5jb2RpbmcgL1dpbkFuc2lFbmNvZGluZwo+PgplbmRvYmoKNiAwIG9iago8PAovTGVuZ3Ro"
            "IDM4Cj4+CnN0cmVhbQpCVCAvRjEgMTIgVGYgNzIgNzIwIFRkIChTYXlmYSAxKSBUaiBFVAplbmRzdHJlYW0KZW5kb2JqCnhyZWYKMCA3CjAw"
            "MDAwMDAwMDAgNjU1MzUgZiAKMDAwMDAwMDAxNSAwMDAwMCBuIAowMDAwMDAwMDU0IDAwMDAwIG4gCjAwMDAwMDAxMTMgMDAwMDAgbiAKMDAw"
            "MDAwMDE2MiAwMDAwMCBuIAowMDAwMDAwMjkwIDAwMDAwIG4gCjAwMDAwMDAzODcgMDAwMDAgbiAKdHJhaWxlcgo8PAovU2l6ZSA3Ci9Sb290"
            "IDMgMCBSCi9JbmZvIDEgMCBSCj4+CnN0YXJ0eHJlZgo0NzUKJSVFT0YK"
        ),
        (
            "JVBERi0xLjQKJeLjz9MKMSAwIG9iago8PAovUHJvZHVjZXIgKHB5cGRmKQo+PgplbmRvYmoKMiAwIG9iago8PAovVHlwZSAvUGFnZXMKL0Nv"
            "dW50IDEKL0tpZHMgWyA0IDAgUiBdCj4+CmVuZG9iagozIDAgb2JqCjw8Ci9UeXBlIC9DYXRhbG9nCi9QYWdlcyAyIDAgUgo+PgplbmRvYmoK"
            "NCAwIG9iago8PAovVHlwZSAvUGFnZQovTWVkaWFCb3ggWyAwIDAgNjEyIDc5MiBdCi9SZXNvdXJjZXMgPDwKL0ZvbnQgPDwKL0YxIDUgMCBS"
            "Cj4+Cj4+Ci9Db250ZW50cyA2IDAgUgovUGFyZW50IDIgMCBSCj4+CmVuZG9iago1IDAgb2JqCjw8Ci9UeXBlIC9Gb250Ci9TdWJ0eXBlIC9U"
            "eXBlMQovQmFzZUZvbnQgL0hlbHZldGljYQovRW5jb2RpbmcgL1dpbkFuc2lFbmNvZGluZwo+PgplbmRvYmoKNiAwIG9iago8PAovTGVuZ3Ro"
            "IDM4Cj4+CnN0cmVhbQpCVCAvRjEgMTIgVGYgNzIgNzIwIFRkIChTYXlmYSAyKSBUaiBFVAplbmRzdHJlYW0KZW5kb2JqCnhyZWYKMCA3CjAw"
            "MDAwMDAwMDAgNjU1MzUgZiAKMDAwMDAwMDAxNSAwMDAwMCBuIAowMDAwMDAwMDU0IDAwMDAwIG4gCjAwMDAwMDAxMTMgMDAwMDAgbiAKMDAw"
            "MDAwMDE2MiAwMDAwMCBuIAowMDAwMDAwMjkwIDAwMDAwIG4gCjAwMDAwMDAzODcgMDAwMDAgbiAKdHJhaWxlcgo8PAovU2l6ZSA3Ci9Sb290"
            "IDMgMCBSCi9JbmZvIDEgMCBSCj4+CnN0YXJ0eHJlZgo0NzUKJSVFT0YK"
        ),
        (
            "JVBERi0xLjQKJeLjz9MKMSAwIG9iago8PAovUHJvZHVjZXIgKHB5cGRmKQo+PgplbmRvYmoKMiAwIG9iago8PAovVHlwZSAvUGFnZXMKL0Nv"
            "dW50IDEKL0tpZHMgWyA0IDAgUiBdCj4+CmVuZG9iagozIDAgb2JqCjw8Ci9UeXBlIC9DYXRhbG9nCi9QYWdlcyAyIDAgUgo+PgplbmRvYmoK"
            "NCAwIG9iago8PAovVHlwZSAvUGFnZQovTWVkaWFCb3ggWyAwIDAgNjEyIDc5MiBdCi9SZXNvdXJjZXMgPDwKL0ZvbnQgPDwKL0YxIDUgMCBS"
            "Cj4+Cj4+Ci9Db250ZW50cyA2IDAgUgovUGFyZW50IDIgMCBSCj4+CmVuZG9iago1IDAgb2JqCjw8Ci9UeXBlIC9Gb250Ci9TdWJ0eXBlIC9U"
            "eXBlMQovQmFzZUZvbnQgL0hlbHZldGljYQovRW5jb2RpbmcgL1dpbkFuc2lFbmNvZGluZwo+PgplbmRvYmoKNiAwIG9iago8PAovTGVuZ3Ro"
            "IDM4Cj4+CnN0cmVhbQpCVCAvRjEgMTIgVGYgNzIgNzIwIFRkIChTYXlmYSAzKSBUaiBFVAplbmRzdHJlYW0KZW5kb2JqCnhyZWYKMCA3CjAw"
            "MDAwMDAwMDAgNjU1MzUgZiAKMDAwMDAwMDAxNSAwMDAwMCBuIAowMDAwMDAwMDU0IDAwMDAwIG4gCjAwMDAwMDAxMTMgMDAwMDAgbiAKMDAw"
            "MDAwMDE2MiAwMDAwMCBuIAowMDAwMDAwMjkwIDAwMDAwIG4gCjAwMDAwMDAzODcgMDAwMDAgbiAKdHJhaWxlcgo8PAovU2l6ZSA3Ci9Sb290"
            "IDMgMCBSCi9JbmZvIDEgMCBSCj4+CnN0YXJ0eHJlZgo0NzUKJSVFT0YK"
        ),
        (
            "JVBERi0xLjQKJeLjz9MKMSAwIG9iago8PAovUHJvZHVjZXIgKHB5cGRmKQo+PgplbmRvYmoKMiAwIG9iago8PAovVHlwZSAvUGFnZXMKL0Nv"
            "dW50IDEKL0tpZHMgWyA0IDAgUiBdCj4+CmVuZG9iagozIDAgb2JqCjw8Ci9UeXBlIC9DYXRhbG9nCi9QYWdlcyAyIDAgUgo+PgplbmRvYmoK"
            "NCAwIG9iago8PAovVHlwZSAvUGFnZQovTWVkaWFCb3ggWyAwIDAgNjEyIDc5MiBdCi9SZXNvdXJjZXMgPDwKL0ZvbnQgPDwKL0YxIDUgMCBS"
            "Cj4+Cj4+Ci9Db250ZW50cyA2IDAgUgovUGFyZW50IDIgMCBSCj4+CmVuZG9iago1IDAgb2JqCjw8Ci9UeXBlIC9Gb250Ci9TdWJ0eXBlIC9U"
            "eXBlMQovQmFzZUZvbnQgL0hlbHZldGljYQovRW5jb2RpbmcgL1dpbkFuc2lFbmNvZGluZwo+PgplbmRvYmoKNiAwIG9iago8PAovTGVuZ3Ro"
            "IDM4Cj4+CnN0cmVhbQpCVCAvRjEgMTIgVGYgNzIgNzIwIFRkIChTYXlmYSA0KSBUaiBFVAplbmRzdHJlYW0KZW5kb2JqCnhyZWYKMCA3CjAw"
            "MDAwMDAwMDAgNjU1MzUgZiAKMDAwMDAwMDAxNSAwMDAwMCBuIAowMDAwMDAwMDU0IDAwMDAwIG4gCjAwMDAwMDAxMTMgMDAwMDAgbiAKMDAw"
            "MDAwMDE2MiAwMDAwMCBuIAowMDAwMDAwMjkwIDAwMDAwIG4gCjAwMDAwMDAzODcgMDAwMDAgbiAKdHJhaWxlcgo8PAovU2l6ZSA3Ci9Sb290"
            "IDMgMCBSCi9JbmZvIDEgMCBSCj4+CnN0YXJ0eHJlZgo0NzUKJSVFT0YK"
        ),
        (
            "JVBERi0xLjQKJeLjz9MKMSAwIG9iago8PAovUHJvZHVjZXIgKHB5cGRmKQo+PgplbmRvYmoKMiAwIG9iago8PAovVHlwZSAvUGFnZXMKL0Nv"
            "dW50IDEKL0tpZHMgWyA0IDAgUiBdCj4+CmVuZG9iagozIDAgb2JqCjw8Ci9UeXBlIC9DYXRhbG9nCi9QYWdlcyAyIDAgUgo+PgplbmRvYmoK"
            "NCAwIG9iago8PAovVHlwZSAvUGFnZQovTWVkaWFCb3ggWyAwIDAgNjEyIDc5MiBdCi9SZXNvdXJjZXMgPDwKL0ZvbnQgPDwKL0YxIDUgMCBS"
            "Cj4+Cj4+Ci9Db250ZW50cyA2IDAgUgovUGFyZW50IDIgMCBSCj4+CmVuZG9iago1IDAgb2JqCjw8Ci9UeXBlIC9Gb250Ci9TdWJ0eXBlIC9U"
            "eXBlMQovQmFzZUZvbnQgL0hlbHZldGljYQovRW5jb2RpbmcgL1dpbkFuc2lFbmNvZGluZwo+PgplbmRvYmoKNiAwIG9iago8PAovTGVuZ3Ro"
            "IDM4Cj4+CnN0cmVhbQpCVCAvRjEgMTIgVGYgNzIgNzIwIFRkIChTYXlmYSA1KSBUaiBFVAplbmRzdHJlYW0KZW5kb2JqCnhyZWYKMCA3CjAw"
            "MDAwMDAwMDAgNjU1MzUgZiAKMDAwMDAwMDAxNSAwMDAwMCBuIAowMDAwMDAwMDU0IDAwMDAwIG4gCjAwMDAwMDAxMTMgMDAwMDAgbiAKMDAw"
            "MDAwMDE2MiAwMDAwMCBuIAowMDAwMDAwMjkwIDAwMDAwIG4gCjAwMDAwMDAzODcgMDAwMDAgbiAKdHJhaWxlcgo8PAovU2l6ZSA3Ci9Sb290"
            "IDMgMCBSCi9JbmZvIDEgMCBSCj4+CnN0YXJ0eHJlZgo0NzUKJSVFT0YK"
        ),
        (
            "JVBERi0xLjQKJeLjz9MKMSAwIG9iago8PAovUHJvZHVjZXIgKHB5cGRmKQo+PgplbmRvYmoKMiAwIG9iago8PAovVHlwZSAvUGFnZXMKL0Nv"
            "dW50IDEKL0tpZHMgWyA0IDAgUiBdCj4+CmVuZG9iagozIDAgb2JqCjw8Ci9UeXBlIC9DYXRhbG9nCi9QYWdlcyAyIDAgUgo+PgplbmRvYmoK"
            "NCAwIG9iago8PAovVHlwZSAvUGFnZQovTWVkaWFCb3ggWyAwIDAgNjEyIDc5MiBdCi9SZXNvdXJjZXMgPDwKL0ZvbnQgPDwKL0YxIDUgMCBS"
            "Cj4+Cj4+Ci9Db250ZW50cyA2IDAgUgovUGFyZW50IDIgMCBSCj4+CmVuZG9iago1IDAgb2JqCjw8Ci9UeXBlIC9Gb250Ci9TdWJ0eXBlIC9U"
            "eXBlMQovQmFzZUZvbnQgL0hlbHZldGljYQovRW5jb2RpbmcgL1dpbkFuc2lFbmNvZGluZwo+PgplbmRvYmoKNiAwIG9iago8PAovTGVuZ3Ro"
            "IDM4Cj4+CnN0cmVhbQpCVCAvRjEgMTIgVGYgNzIgNzIwIFRkIChTYXlmYSA2KSBUaiBFVAplbmRzdHJlYW0KZW5kb2JqCnhyZWYKMCA3CjAw"
            "MDAwMDAwMDAgNjU1MzUgZiAKMDAwMDAwMDAxNSAwMDAwMCBuIAowMDAwMDAwMDU0IDAwMDAwIG4gCjAwMDAwMDAxMTMgMDAwMDAgbiAKMDAw"
            "MDAwMDE2MiAwMDAwMCBuIAowMDAwMDAwMjkwIDAwMDAwIG4gCjAwMDAwMDAzODcgMDAwMDAgbiAKdHJhaWxlcgo8PAovU2l6ZSA3Ci9Sb290"
            "IDMgMCBSCi9JbmZvIDEgMCBSCj4+CnN0YXJ0eHJlZgo0NzUKJSVFT0YK"
        ),
        (
            "JVBERi0xLjQKJeLjz9MKMSAwIG9iago8PAovUHJvZHVjZXIgKHB5cGRmKQo+PgplbmRvYmoKMiAwIG9iago8PAovVHlwZSAvUGFnZXMKL0Nv"
            "dW50IDEKL0tpZHMgWyA0IDAgUiBdCj4+CmVuZG9iagozIDAgb2JqCjw8Ci9UeXBlIC9DYXRhbG9nCi9QYWdlcyAyIDAgUgo+PgplbmRvYmoK"
            "NCAwIG9iago8PAovVHlwZSAvUGFnZQovTWVkaWFCb3ggWyAwIDAgNjEyIDc5MiBdCi9SZXNvdXJjZXMgPDwKL0ZvbnQgPDwKL0YxIDUgMCBS"
            "Cj4+Cj4+Ci9Db250ZW50cyA2IDAgUgovUGFyZW50IDIgMCBSCj4+CmVuZG9iago1IDAgb2JqCjw8Ci9UeXBlIC9Gb250Ci9TdWJ0eXBlIC9U"
            "eXBlMQovQmFzZUZvbnQgL0hlbHZldGljYQovRW5jb2RpbmcgL1dpbkFuc2lFbmNvZGluZwo+PgplbmRvYmoKNiAwIG9iago8PAovTGVuZ3Ro"
            "IDM4Cj4+CnN0cmVhbQpCVCAvRjEgMTIgVGYgNzIgNzIwIFRkIChTYXlmYSA3KSBUaiBFVAplbmRzdHJlYW0KZW5kb2JqCnhyZWYKMCA3CjAw"
            "MDAwMDAwMDAgNjU1MzUgZiAKMDAwMDAwMDAxNSAwMDAwMCBuIAowMDAwMDAwMDU0IDAwMDAwIG4gCjAwMDAwMDAxMTMgMDAwMDAgbiAKMDAw"
            "MDAwMDE2MiAwMDAwMCBuIAowMDAwMDAwMjkwIDAwMDAwIG4gCjAwMDAwMDAzODcgMDAwMDAgbiAKdHJhaWxlcgo8PAovU2l6ZSA3Ci9Sb290"
            "IDMgMCBSCi9JbmZvIDEgMCBSCj4+CnN0YXJ0eHJlZgo0NzUKJSVFT0YK"
        ),
        (
            "JVBERi0xLjQKJeLjz9MKMSAwIG9iago8PAovUHJvZHVjZXIgKHB5cGRmKQo+PgplbmRvYmoKMiAwIG9iago8PAovVHlwZSAvUGFnZXMKL0Nv"
            "dW50IDEKL0tpZHMgWyA0IDAgUiBdCj4+CmVuZG9iagozIDAgb2JqCjw8Ci9UeXBlIC9DYXRhbG9nCi9QYWdlcyAyIDAgUgo+PgplbmRvYmoK"
            "NCAwIG9iago8PAovVHlwZSAvUGFnZQovTWVkaWFCb3ggWyAwIDAgNjEyIDc5MiBdCi9SZXNvdXJjZXMgPDwKL0ZvbnQgPDwKL0YxIDUgMCBS"
            "Cj4+Cj4+Ci9Db250ZW50cyA2IDAgUgovUGFyZW50IDIgMCBSCj4+CmVuZG9iago1IDAgb2JqCjw8Ci9UeXBlIC9Gb250Ci9TdWJ0eXBlIC9U"
            "eXBlMQovQmFzZUZvbnQgL0hlbHZldGljYQovRW5jb2RpbmcgL1dpbkFuc2lFbmNvZGluZwo+PgplbmRvYmoKNiAwIG9iago8PAovTGVuZ3Ro"
            "IDM4Cj4+CnN0cmVhbQpCVCAvRjEgMTIgVGYgNzIgNzIwIFRkIChTYXlmYSA4KSBUaiBFVAplbmRzdHJlYW0KZW5kb2JqCnhyZWYKMCA3CjAw"
            "MDAwMDAwMDAgNjU1MzUgZiAKMDAwMDAwMDAxNSAwMDAwMCBuIAowMDAwMDAwMDU0IDAwMDAwIG4gCjAwMDAwMDAxMTMgMDAwMDAgbiAKMDAw"
            "MDAwMDE2MiAwMDAwMCBuIAowMDAwMDAwMjkwIDAwMDAwIG4gCjAwMDAwMDAzODcgMDAwMDAgbiAKdHJhaWxlcgo8PAovU2l6ZSA3Ci9Sb290"
            "IDMgMCBSCi9JbmZvIDEgMCBSCj4+CnN0YXJ0eHJlZgo0NzUKJSVFT0YK"
        ),
        (
            "JVBERi0xLjQKJeLjz9MKMSAwIG9iago8PAovUHJvZHVjZXIgKHB5cGRmKQo+PgplbmRvYmoKMiAwIG9iago8PAovVHlwZSAvUGFnZXMKL0Nv"
            "dW50IDEKL0tpZHMgWyA0IDAgUiBdCj4+CmVuZG9iagozIDAgb2JqCjw8Ci9UeXBlIC9DYXRhbG9nCi9QYWdlcyAyIDAgUgo+PgplbmRvYmoK"
            "NCAwIG9iago8PAovVHlwZSAvUGFnZQovTWVkaWFCb3ggWyAwIDAgNjEyIDc5MiBdCi9SZXNvdXJjZXMgPDwKL0ZvbnQgPDwKL0YxIDUgMCBS"
            "Cj4+Cj4+Ci9Db250ZW50cyA2IDAgUgovUGFyZW50IDIgMCBSCj4+CmVuZG9iago1IDAgb2JqCjw8Ci9UeXBlIC9Gb250Ci9TdWJ0eXBlIC9U"
            "eXBlMQovQmFzZUZvbnQgL0hlbHZldGljYQovRW5jb2RpbmcgL1dpbkFuc2lFbmNvZGluZwo+PgplbmRvYmoKNiAwIG9iago8PAovTGVuZ3Ro"
            "IDM4Cj4+CnN0cmVhbQpCVCAvRjEgMTIgVGYgNzIgNzIwIFRkIChTYXlmYSA5KSBUaiBFVAplbmRzdHJlYW0KZW5kb2JqCnhyZWYKMCA3CjAw"
            "MDAwMDAwMDAgNjU1MzUgZiAKMDAwMDAwMDAxNSAwMDAwMCBuIAowMDAwMDAwMDU0IDAwMDAwIG4gCjAwMDAwMDAxMTMgMDAwMDAgbiAKMDAw"
            "MDAwMDE2MiAwMDAwMCBuIAowMDAwMDAwMjkwIDAwMDAwIG4gCjAwMDAwMDAzODcgMDAwMDAgbiAKdHJhaWxlcgo8PAovU2l6ZSA3Ci9Sb290"
            "IDMgMCBSCi9JbmZvIDEgMCBSCj4+CnN0YXJ0eHJlZgo0NzUKJSVFT0YK"
        ),
        (
            "JVBERi0xLjQKJeLjz9MKMSAwIG9iago8PAovUHJvZHVjZXIgKHB5cGRmKQo+PgplbmRvYmoKMiAwIG9iago8PAovVHlwZSAvUGFnZXMKL0Nv"
            "dW50IDEKL0tpZHMgWyA0IDAgUiBdCj4+CmVuZG9iagozIDAgb2JqCjw8Ci9UeXBlIC9DYXRhbG9nCi9QYWdlcyAyIDAgUgo+PgplbmRvYmoK"
            "NCAwIG9iago8PAovVHlwZSAvUGFnZQovTWVkaWFCb3ggWyAwIDAgNjEyIDc5MiBdCi9SZXNvdXJjZXMgPDwKL0ZvbnQgPDwKL0YxIDUgMCBS"
            "Cj4+Cj4+Ci9Db250ZW50cyA2IDAgUgovUGFyZW50IDIgMCBSCj4+CmVuZG9iago1IDAgb2JqCjw8Ci9UeXBlIC9Gb250Ci9TdWJ0eXBlIC9U"
            "eXBlMQovQmFzZUZvbnQgL0hlbHZldGljYQovRW5jb2RpbmcgL1dpbkFuc2lFbmNvZGluZwo+PgplbmRvYmoKNiAwIG9iago8PAovTGVuZ3Ro"
            "IDM5Cj4+CnN0cmVhbQpCVCAvRjEgMTIgVGYgNzIgNzIwIFRkIChTYXlmYSAxMCkgVGogRVQKZW5kc3RyZWFtCmVuZG9iagp4cmVmCjAgNwow"
            "MDAwMDAwMDAwIDY1NTM1IGYgCjAwMDAwMDAwMTUgMDAwMDAgbiAKMDAwMDAwMDA1NCAwMDAwMCBuIAowMDAwMDAwMTEzIDAwMDAwIG4gCjAw"
            "MDAwMDAxNjIgMDAwMDAgbiAKMDAwMDAwMDI5MCAwMDAwMCBuIAowMDAwMDAwMzg3IDAwMDAwIG4gCnRyYWlsZXIKPDwKL1NpemUgNwovUm9v"
            "dCAzIDAgUgovSW5mbyAxIDAgUgo+PgpzdGFydHhyZWYKNDc2CiUlRU9GCg=="
        ),
        (
            "JVBERi0xLjQKJeLjz9MKMSAwIG9iago8PAovUHJvZHVjZXIgKHB5cGRmKQo+PgplbmRvYmoKMiAwIG9iago8PAovVHlwZSAvUGFnZXMKL0Nv"
            "dW50IDEKL0tpZHMgWyA0IDAgUiBdCj4+CmVuZG9iagozIDAgb2JqCjw8Ci9UeXBlIC9DYXRhbG9nCi9QYWdlcyAyIDAgUgo+PgplbmRvYmoK"
            "NCAwIG9iago8PAovVHlwZSAvUGFnZQovTWVkaWFCb3ggWyAwIDAgNjEyIDc5MiBdCi9SZXNvdXJjZXMgPDwKL0ZvbnQgPDwKL0YxIDUgMCBS"
            "Cj4+Cj4+Ci9Db250ZW50cyA2IDAgUgovUGFyZW50IDIgMCBSCj4+CmVuZG9iago1IDAgb2JqCjw8Ci9UeXBlIC9Gb250Ci9TdWJ0eXBlIC9U"
            "eXBlMQovQmFzZUZvbnQgL0hlbHZldGljYQovRW5jb2RpbmcgL1dpbkFuc2lFbmNvZGluZwo+PgplbmRvYmoKNiAwIG9iago8PAovTGVuZ3Ro"
            "IDM4Cj4+CnN0cmVhbQpCVCAvRjEgMTIgVGYgNzIgNzIwIFRkIChTYXlmYSAxKSBUaiBFVAplbmRzdHJlYW0KZW5kb2JqCnhyZWYKMCA3CjAw"
            "MDAwMDAwMDAgNjU1MzUgZiAKMDAwMDAwMDAxNSAwMDAwMCBuIAowMDAwMDAwMDU0IDAwMDAwIG4gCjAwMDAwMDAxMTMgMDAwMDAgbiAKMDAw"
            "MDAwMDE2MiAwMDAwMCBuIAowMDAwMDAwMjkwIDAwMDAwIG4gCjAwMDAwMDAzODcgMDAwMDAgbiAKdHJhaWxlcgo8PAovU2l6ZSA3Ci9Sb290"
            "IDMgMCBSCi9JbmZvIDEgMCBSCj4+CnN0YXJ0eHJlZgo0NzUKJSVFT0YK"
        ),
        (
            "JVBERi0xLjQKJeLjz9MKMSAwIG9iago8PAovUHJvZHVjZXIgKHB5cGRmKQo+PgplbmRvYmoKMiAwIG9iago8PAovVHlwZSAvUGFnZXMKL0Nv"
            "dW50IDEKL0tpZHMgWyA0IDAgUiBdCj4+CmVuZG9iagozIDAgb2JqCjw8Ci9UeXBlIC9DYXRhbG9nCi9QYWdlcyAyIDAgUgo+PgplbmRvYmoK"
            "NCAwIG9iago8PAovVHlwZSAvUGFnZQovTWVkaWFCb3ggWyAwIDAgNjEyIDc5MiBdCi9SZXNvdXJjZXMgPDwKL0ZvbnQgPDwKL0YxIDUgMCBS"
            "Cj4+Cj4+Ci9Db250ZW50cyA2IDAgUgovUGFyZW50IDIgMCBSCj4+CmVuZG9iago1IDAgb2JqCjw8Ci9UeXBlIC9Gb250Ci9TdWJ0eXBlIC9U"
            "eXBlMQovQmFzZUZvbnQgL0hlbHZldGljYQovRW5jb2RpbmcgL1dpbkFuc2lFbmNvZGluZwo+PgplbmRvYmoKNiAwIG9iago8PAovTGVuZ3Ro"
            "IDM4Cj4+CnN0cmVhbQpCVCAvRjEgMTIgVGYgNzIgNzIwIFRkIChTYXlmYSAyKSBUaiBFVAplbmRzdHJlYW0KZW5kb2JqCnhyZWYKMCA3CjAw"
            "MDAwMDAwMDAgNjU1MzUgZiAKMDAwMDAwMDAxNSAwMDAwMCBuIAowMDAwMDAwMDU0IDAwMDAwIG4gCjAwMDAwMDAxMTMgMDAwMDAgbiAKMDAw"
            "MDAwMDE2MiAwMDAwMCBuIAowMDAwMDAwMjkwIDAwMDAwIG4gCjAwMDAwMDAzODcgMDAwMDAgbiAKdHJhaWxlcgo8PAovU2l6ZSA3Ci9Sb290"
            "IDMgMCBSCi9JbmZvIDEgMCBSCj4+CnN0YXJ0eHJlZgo0NzUKJSVFT0YK"
        ),
        (
            "JVBERi0xLjQKJeLjz9MKMSAwIG9iago8PAovUHJvZHVjZXIgKHB5cGRmKQo+PgplbmRvYmoKMiAwIG9iago8PAovVHlwZSAvUGFnZXMKL0Nv"
            "dW50IDEKL0tpZHMgWyA0IDAgUiBdCj4+CmVuZG9iagozIDAgb2JqCjw8Ci9UeXBlIC9DYXRhbG9nCi9QYWdlcyAyIDAgUgo+PgplbmRvYmoK"
            "NCAwIG9iago8PAovVHlwZSAvUGFnZQovTWVkaWFCb3ggWyAwIDAgNjEyIDc5MiBdCi9SZXNvdXJjZXMgPDwKL0ZvbnQgPDwKL0YxIDUgMCBS"
            "Cj4+Cj4+Ci9Db250ZW50cyA2IDAgUgovUGFyZW50IDIgMCBSCj4+CmVuZG9iago1IDAgb2JqCjw8Ci9UeXBlIC9Gb250Ci9TdWJ0eXBlIC9U"
            "eXBlMQovQmFzZUZvbnQgL0hlbHZldGljYQovRW5jb2RpbmcgL1dpbkFuc2lFbmNvZGluZwo+PgplbmRvYmoKNiAwIG9iago8PAovTGVuZ3Ro"
            "IDM4Cj4+CnN0cmVhbQpCVCAvRjEgMTIgVGYgNzIgNzIwIFRkIChTYXlmYSAzKSBUaiBFVAplbmRzdHJlYW0KZW5kb2JqCnhyZWYKMCA3CjAw"
            "MDAwMDAwMDAgNjU1MzUgZiAKMDAwMDAwMDAxNSAwMDAwMCBuIAowMDAwMDAwMDU0IDAwMDAwIG4gCjAwMDAwMDAxMTMgMDAwMDAgbiAKMDAw"
            "MDAwMDE2MiAwMDAwMCBuIAowMDAwMDAwMjkwIDAwMDAwIG4gCjAwMDAwMDAzODcgMDAwMDAgbiAKdHJhaWxlcgo8PAovU2l6ZSA3Ci9Sb290"
            "IDMgMCBSCi9JbmZvIDEgMCBSCj4+CnN0YXJ0eHJlZgo0NzUKJSVFT0YK"
        ),
        (
            "JVBERi0xLjQKJeLjz9MKMSAwIG9iago8PAovUHJvZHVjZXIgKHB5cGRmKQo+PgplbmRvYmoKMiAwIG9iago8PAovVHlwZSAvUGFnZXMKL0Nv"
            "dW50IDEKL0tpZHMgWyA0IDAgUiBdCj4+CmVuZG9iagozIDAgb2JqCjw8Ci9UeXBlIC9DYXRhbG9nCi9QYWdlcyAyIDAgUgo+PgplbmRvYmoK"
            "NCAwIG9iago8PAovVHlwZSAvUGFnZQovTWVkaWFCb3ggWyAwIDAgNjEyIDc5MiBdCi9SZXNvdXJjZXMgPDwKL0ZvbnQgPDwKL0YxIDUgMCBS"
            "Cj4+Cj4+Ci9Db250ZW50cyA2IDAgUgovUGFyZW50IDIgMCBSCj4+CmVuZG9iago1IDAgb2JqCjw8Ci9UeXBlIC9Gb250Ci9TdWJ0eXBlIC9U"
            "eXBlMQovQmFzZUZvbnQgL0hlbHZldGljYQovRW5jb2RpbmcgL1dpbkFuc2lFbmNvZGluZwo+PgplbmRvYmoKNiAwIG9iago8PAovTGVuZ3Ro"
            "IDM4Cj4+CnN0cmVhbQpCVCAvRjEgMTIgVGYgNzIgNzIwIFRkIChTYXlmYSA0KSBUaiBFVAplbmRzdHJlYW0KZW5kb2JqCnhyZWYKMCA3CjAw"
            "MDAwMDAwMDAgNjU1MzUgZiAKMDAwMDAwMDAxNSAwMDAwMCBuIAowMDAwMDAwMDU0IDAwMDAwIG4gCjAwMDAwMDAxMTMgMDAwMDAgbiAKMDAw"
            "MDAwMDE2MiAwMDAwMCBuIAowMDAwMDAwMjkwIDAwMDAwIG4gCjAwMDAwMDAzODcgMDAwMDAgbiAKdHJhaWxlcgo8PAovU2l6ZSA3Ci9Sb290"
            "IDMgMCBSCi9JbmZvIDEgMCBSCj4+CnN0YXJ0eHJlZgo0NzUKJSVFT0YK"
        ),
        (
            "JVBERi0xLjQKJeLjz9MKMSAwIG9iago8PAovUHJvZHVjZXIgKHB5cGRmKQo+PgplbmRvYmoKMiAwIG9iago8PAovVHlwZSAvUGFnZXMKL0Nv"
            "dW50IDEKL0tpZHMgWyA0IDAgUiBdCj4+CmVuZG9iagozIDAgb2JqCjw8Ci9UeXBlIC9DYXRhbG9nCi9QYWdlcyAyIDAgUgo+PgplbmRvYmoK"
            "NCAwIG9iago8PAovVHlwZSAvUGFnZQovTWVkaWFCb3ggWyAwIDAgNjEyIDc5MiBdCi9SZXNvdXJjZXMgPDwKL0ZvbnQgPDwKL0YxIDUgMCBS"
            "Cj4+Cj4+Ci9Db250ZW50cyA2IDAgUgovUGFyZW50IDIgMCBSCj4+CmVuZG9iago1IDAgb2JqCjw8Ci9UeXBlIC9Gb250Ci9TdWJ0eXBlIC9U"
            "eXBlMQovQmFzZUZvbnQgL0hlbHZldGljYQovRW5jb2RpbmcgL1dpbkFuc2lFbmNvZGluZwo+PgplbmRvYmoKNiAwIG9iago8PAovTGVuZ3Ro"
            "IDM4Cj4+CnN0cmVhbQpCVCAvRjEgMTIgVGYgNzIgNzIwIFRkIChTYXlmYSA1KSBUaiBFVAplbmRzdHJlYW0KZW5kb2JqCnhyZWYKMCA3CjAw"
            "MDAwMDAwMDAgNjU1MzUgZiAKMDAwMDAwMDAxNSAwMDAwMCBuIAowMDAwMDAwMDU0IDAwMDAwIG4gCjAwMDAwMDAxMTMgMDAwMDAgbiAKMDAw"
            "MDAwMDE2MiAwMDAwMCBuIAowMDAwMDAwMjkwIDAwMDAwIG4gCjAwMDAwMDAzODcgMDAwMDAgbiAKdHJhaWxlcgo8PAovU2l6ZSA3Ci9Sb290"
            "IDMgMCBSCi9JbmZvIDEgMCBSCj4+CnN0YXJ0eHJlZgo0NzUKJSVFT0YK"
        ),
        (
            "JVBERi0xLjQKJeLjz9MKMSAwIG9iago8PAovUHJvZHVjZXIgKHB5cGRmKQo+PgplbmRvYmoKMiAwIG9iago8PAovVHlwZSAvUGFnZXMKL0Nv"
            "dW50IDEKL0tpZHMgWyA0IDAgUiBdCj4+CmVuZG9iagozIDAgb2JqCjw8Ci9UeXBlIC9DYXRhbG9nCi9QYWdlcyAyIDAgUgo+PgplbmRvYmoK"
            "NCAwIG9iago8PAovVHlwZSAvUGFnZQovTWVkaWFCb3ggWyAwIDAgNjEyIDc5MiBdCi9SZXNvdXJjZXMgPDwKL0ZvbnQgPDwKL0YxIDUgMCBS"
            "Cj4+Cj4+Ci9Db250ZW50cyA2IDAgUgovUGFyZW50IDIgMCBSCj4+CmVuZG9iago1IDAgb2JqCjw8Ci9UeXBlIC9Gb250Ci9TdWJ0eXBlIC9U"
            "eXBlMQovQmFzZUZvbnQgL0hlbHZldGljYQovRW5jb2RpbmcgL1dpbkFuc2lFbmNvZGluZwo+PgplbmRvYmoKNiAwIG9iago8PAovTGVuZ3Ro"
            "IDM4Cj4+CnN0cmVhbQpCVCAvRjEgMTIgVGYgNzIgNzIwIFRkIChTYXlmYSA2KSBUaiBFVAplbmRzdHJlYW0KZW5kb2JqCnhyZWYKMCA3CjAw"
            "MDAwMDAwMDAgNjU1MzUgZiAKMDAwMDAwMDAxNSAwMDAwMCBuIAowMDAwMDAwMDU0IDAwMDAwIG4gCjAwMDAwMDAxMTMgMDAwMDAgbiAKMDAw"
            "MDAwMDE2MiAwMDAwMCBuIAowMDAwMDAwMjkwIDAwMDAwIG4gCjAwMDAwMDAzODcgMDAwMDAgbiAKdHJhaWxlcgo8PAovU2l6ZSA3Ci9Sb290"
            "IDMgMCBSCi9JbmZvIDEgMCBSCj4+CnN0YXJ0eHJlZgo0NzUKJSVFT0YK"
        ),
        (
            "JVBERi0xLjQKJeLjz9MKMSAwIG9iago8PAovUHJvZHVjZXIgKHB5cGRmKQo+PgplbmRvYmoKMiAwIG9iago8PAovVHlwZSAvUGFnZXMKL0Nv"
            "dW50IDEKL0tpZHMgWyA0IDAgUiBdCj4+CmVuZG9iagozIDAgb2JqCjw8Ci9UeXBlIC9DYXRhbG9nCi9QYWdlcyAyIDAgUgo+PgplbmRvYmoK"
            "NCAwIG9iago8PAovVHlwZSAvUGFnZQovTWVkaWFCb3ggWyAwIDAgNjEyIDc5MiBdCi9SZXNvdXJjZXMgPDwKL0ZvbnQgPDwKL0YxIDUgMCBS"
            "Cj4+Cj4+Ci9Db250ZW50cyA2IDAgUgovUGFyZW50IDIgMCBSCj4+CmVuZG9iago1IDAgb2JqCjw8Ci9UeXBlIC9Gb250Ci9TdWJ0eXBlIC9U"
            "eXBlMQovQmFzZUZvbnQgL0hlbHZldGljYQovRW5jb2RpbmcgL1dpbkFuc2lFbmNvZGluZwo+PgplbmRvYmoKNiAwIG9iago8PAovTGVuZ3Ro"
            "IDM4Cj4+CnN0cmVhbQpCVCAvRjEgMTIgVGYgNzIgNzIwIFRkIChTYXlmYSA3KSBUaiBFVAplbmRzdHJlYW0KZW5kb2JqCnhyZWYKMCA3CjAw"
            "MDAwMDAwMDAgNjU1MzUgZiAKMDAwMDAwMDAxNSAwMDAwMCBuIAowMDAwMDAwMDU0IDAwMDAwIG4gCjAwMDAwMDAxMTMgMDAwMDAgbiAKMDAw"
            "MDAwMDE2MiAwMDAwMCBuIAowMDAwMDAwMjkwIDAwMDAwIG4gCjAwMDAwMDAzODcgMDAwMDAgbiAKdHJhaWxlcgo8PAovU2l6ZSA3Ci9Sb290"
            "IDMgMCBSCi9JbmZvIDEgMCBSCj4+CnN0YXJ0eHJlZgo0NzUKJSVFT0YK"
        ),
        (
            "JVBERi0xLjQKJeLjz9MKMSAwIG9iago8PAovUHJvZHVjZXIgKHB5cGRmKQo+PgplbmRvYmoKMiAwIG9iago8PAovVHlwZSAvUGFnZXMKL0Nv"
            "dW50IDEKL0tpZHMgWyA0IDAgUiBdCj4+CmVuZG9iagozIDAgb2JqCjw8Ci9UeXBlIC9DYXRhbG9nCi9QYWdlcyAyIDAgUgo+PgplbmRvYmoK"
            "NCAwIG9iago8PAovVHlwZSAvUGFnZQovTWVkaWFCb3ggWyAwIDAgNjEyIDc5MiBdCi9SZXNvdXJjZXMgPDwKL0ZvbnQgPDwKL0YxIDUgMCBS"
            "Cj4+Cj4+Ci9Db250ZW50cyA2IDAgUgovUGFyZW50IDIgMCBSCj4+CmVuZG9iago1IDAgb2JqCjw8Ci9UeXBlIC9Gb250Ci9TdWJ0eXBlIC9U"
            "eXBlMQovQmFzZUZvbnQgL0hlbHZldGljYQovRW5jb2RpbmcgL1dpbkFuc2lFbmNvZGluZwo+PgplbmRvYmoKNiAwIG9iago8PAovTGVuZ3Ro"
            "IDM4Cj4+CnN0cmVhbQpCVCAvRjEgMTIgVGYgNzIgNzIwIFRkIChTYXlmYSA4KSBUaiBFVAplbmRzdHJlYW0KZW5kb2JqCnhyZWYKMCA3CjAw"
            "MDAwMDAwMDAgNjU1MzUgZiAKMDAwMDAwMDAxNSAwMDAwMCBuIAowMDAwMDAwMDU0IDAwMDAwIG4gCjAwMDAwMDAxMTMgMDAwMDAgbiAKMDAw"
            "MDAwMDE2MiAwMDAwMCBuIAowMDAwMDAwMjkwIDAwMDAwIG4gCjAwMDAwMDAzODcgMDAwMDAgbiAKdHJhaWxlcgo8PAovU2l6ZSA3Ci9Sb290"
            "IDMgMCBSCi9JbmZvIDEgMCBSCj4+CnN0YXJ0eHJlZgo0NzUKJSVFT0YK"
        ),
        (
            "JVBERi0xLjQKJeLjz9MKMSAwIG9iago8PAovUHJvZHVjZXIgKHB5cGRmKQo+PgplbmRvYmoKMiAwIG9iago8PAovVHlwZSAvUGFnZXMKL0Nv"
            "dW50IDEKL0tpZHMgWyA0IDAgUiBdCj4+CmVuZG9iagozIDAgb2JqCjw8Ci9UeXBlIC9DYXRhbG9nCi9QYWdlcyAyIDAgUgo+PgplbmRvYmoK"
            "NCAwIG9iago8PAovVHlwZSAvUGFnZQovTWVkaWFCb3ggWyAwIDAgNjEyIDc5MiBdCi9SZXNvdXJjZXMgPDwKL0ZvbnQgPDwKL0YxIDUgMCBS"
            "Cj4+Cj4+Ci9Db250ZW50cyA2IDAgUgovUGFyZW50IDIgMCBSCj4+CmVuZG9iago1IDAgb2JqCjw8Ci9UeXBlIC9Gb250Ci9TdWJ0eXBlIC9U"
            "eXBlMQovQmFzZUZvbnQgL0hlbHZldGljYQovRW5jb2RpbmcgL1dpbkFuc2lFbmNvZGluZwo+PgplbmRvYmoKNiAwIG9iago8PAovTGVuZ3Ro"
            "IDM4Cj4+CnN0cmVhbQpCVCAvRjEgMTIgVGYgNzIgNzIwIFRkIChTYXlmYSA5KSBUaiBFVAplbmRzdHJlYW0KZW5kb2JqCnhyZWYKMCA3CjAw"
            "MDAwMDAwMDAgNjU1MzUgZiAKMDAwMDAwMDAxNSAwMDAwMCBuIAowMDAwMDAwMDU0IDAwMDAwIG4gCjAwMDAwMDAxMTMgMDAwMDAgbiAKMDAw"
            "MDAwMDE2MiAwMDAwMCBuIAowMDAwMDAwMjkwIDAwMDAwIG4gCjAwMDAwMDAzODcgMDAwMDAgbiAKdHJhaWxlcgo8PAovU2l6ZSA3Ci9Sb290"
            "IDMgMCBSCi9JbmZvIDEgMCBSCj4+CnN0YXJ0eHJlZgo0NzUKJSVFT0YK"
        ),
        (
            "JVBERi0xLjQKJeLjz9MKMSAwIG9iago8PAovUHJvZHVjZXIgKHB5cGRmKQo+PgplbmRvYmoKMiAwIG9iago8PAovVHlwZSAvUGFnZXMKL0Nv"
            "dW50IDEKL0tpZHMgWyA0IDAgUiBdCj4+CmVuZG9iagozIDAgb2JqCjw8Ci9UeXBlIC9DYXRhbG9nCi9QYWdlcyAyIDAgUgo+PgplbmRvYmoK"
            "NCAwIG9iago8PAovVHlwZSAvUGFnZQovTWVkaWFCb3ggWyAwIDAgNjEyIDc5MiBdCi9SZXNvdXJjZXMgPDwKL0ZvbnQgPDwKL0YxIDUgMCBS"
            "Cj4+Cj4+Ci9Db250ZW50cyA2IDAgUgovUGFyZW50IDIgMCBSCj4+CmVuZG9iago1IDAgb2JqCjw8Ci9UeXBlIC9Gb250Ci9TdWJ0eXBlIC9U"
            "eXBlMQovQmFzZUZvbnQgL0hlbHZldGljYQovRW5jb2RpbmcgL1dpbkFuc2lFbmNvZGluZwo+PgplbmRvYmoKNiAwIG9iago8PAovTGVuZ3Ro"
            "IDM5Cj4+CnN0cmVhbQpCVCAvRjEgMTIgVGYgNzIgNzIwIFRkIChTYXlmYSAxMCkgVGogRVQKZW5kc3RyZWFtCmVuZG9iagp4cmVmCjAgNwow"
            "MDAwMDAwMDAwIDY1NTM1IGYgCjAwMDAwMDAwMTUgMDAwMDAgbiAKMDAwMDAwMDA1NCAwMDAwMCBuIAowMDAwMDAwMTEzIDAwMDAwIG4gCjAw"
            "MDAwMDAxNjIgMDAwMDAgbiAKMDAwMDAwMDI5MCAwMDAwMCBuIAowMDAwMDAwMzg3IDAwMDAwIG4gCnRyYWlsZXIKPDwKL1NpemUgNwovUm9v"
            "dCAzIDAgUgovSW5mbyAxIDAgUgo+PgpzdGFydHhyZWYKNDc2CiUlRU9GCg=="
        ),
        (
            "JVBERi0xLjQKJeLjz9MKMSAwIG9iago8PAovUHJvZHVjZXIgKHB5cGRmKQo+PgplbmRvYmoKMiAwIG9iago8PAovVHlwZSAvUGFnZXMKL0Nv"
            "dW50IDEKL0tpZHMgWyA0IDAgUiBdCj4+CmVuZG9iagozIDAgb2JqCjw8Ci9UeXBlIC9DYXRhbG9nCi9QYWdlcyAyIDAgUgo+PgplbmRvYmoK"
            "NCAwIG9iago8PAovVHlwZSAvUGFnZQovTWVkaWFCb3ggWyAwIDAgNjEyIDc5MiBdCi9SZXNvdXJjZXMgPDwKL0ZvbnQgPDwKL0YxIDUgMCBS"
            "Cj4+Cj4+Ci9Db250ZW50cyA2IDAgUgovUGFyZW50IDIgMCBSCj4+CmVuZG9iago1IDAgb2JqCjw8Ci9UeXBlIC9Gb250Ci9TdWJ0eXBlIC9U"
            "eXBlMQovQmFzZUZvbnQgL0hlbHZldGljYQovRW5jb2RpbmcgL1dpbkFuc2lFbmNvZGluZwo+PgplbmRvYmoKNiAwIG9iago8PAovTGVuZ3Ro"
            "IDM4Cj4+CnN0cmVhbQpCVCAvRjEgMTIgVGYgNzIgNzIwIFRkIChTYXlmYSAxKSBUaiBFVAplbmRzdHJlYW0KZW5kb2JqCnhyZWYKMCA3CjAw"
            "MDAwMDAwMDAgNjU1MzUgZiAKMDAwMDAwMDAxNSAwMDAwMCBuIAowMDAwMDAwMDU0IDAwMDAwIG4gCjAwMDAwMDAxMTMgMDAwMDAgbiAKMDAw"
            "MDAwMDE2MiAwMDAwMCBuIAowMDAwMDAwMjkwIDAwMDAwIG4gCjAwMDAwMDAzODcgMDAwMDAgbiAKdHJhaWxlcgo8PAovU2l6ZSA3Ci9Sb290"
            "IDMgMCBSCi9JbmZvIDEgMCBSCj4+CnN0YXJ0eHJlZgo0NzUKJSVFT0YK"
        ),
        (
            "JVBERi0xLjQKJeLjz9MKMSAwIG9iago8PAovUHJvZHVjZXIgKHB5cGRmKQo+PgplbmRvYmoKMiAwIG9iago8PAovVHlwZSAvUGFnZXMKL0Nv"
            "dW50IDEKL0tpZHMgWyA0IDAgUiBdCj4+CmVuZG9iagozIDAgb2JqCjw8Ci9UeXBlIC9DYXRhbG9nCi9QYWdlcyAyIDAgUgo+PgplbmRvYmoK"
            "NCAwIG9iago8PAovVHlwZSAvUGFnZQovTWVkaWFCb3ggWyAwIDAgNjEyIDc5MiBdCi9SZXNvdXJjZXMgPDwKL0ZvbnQgPDwKL0YxIDUgMCBS"
            "Cj4+Cj4+Ci9Db250ZW50cyA2IDAgUgovUGFyZW50IDIgMCBSCj4+CmVuZG9iago1IDAgb2JqCjw8Ci9UeXBlIC9Gb250Ci9TdWJ0eXBlIC9U"
            "eXBlMQovQmFzZUZvbnQgL0hlbHZldGljYQovRW5jb2RpbmcgL1dpbkFuc2lFbmNvZGluZwo+PgplbmRvYmoKNiAwIG9iago8PAovTGVuZ3Ro"
            "IDM4Cj4+CnN0cmVhbQpCVCAvRjEgMTIgVGYgNzIgNzIwIFRkIChTYXlmYSAyKSBUaiBFVAplbmRzdHJlYW0KZW5kb2JqCnhyZWYKMCA3CjAw"
            "MDAwMDAwMDAgNjU1MzUgZiAKMDAwMDAwMDAxNSAwMDAwMCBuIAowMDAwMDAwMDU0IDAwMDAwIG4gCjAwMDAwMDAxMTMgMDAwMDAgbiAKMDAw"
            "MDAwMDE2MiAwMDAwMCBuIAowMDAwMDAwMjkwIDAwMDAwIG4gCjAwMDAwMDAzODcgMDAwMDAgbiAKdHJhaWxlcgo8PAovU2l6ZSA3Ci9Sb290"
            "IDMgMCBSCi9JbmZvIDEgMCBSCj4+CnN0YXJ0eHJlZgo0NzUKJSVFT0YK"
        ),
        (
            "JVBERi0xLjQKJeLjz9MKMSAwIG9iago8PAovUHJvZHVjZXIgKHB5cGRmKQo+PgplbmRvYmoKMiAwIG9iago8PAovVHlwZSAvUGFnZXMKL0Nv"
            "dW50IDEKL0tpZHMgWyA0IDAgUiBdCj4+CmVuZG9iagozIDAgb2JqCjw8Ci9UeXBlIC9DYXRhbG9nCi9QYWdlcyAyIDAgUgo+PgplbmRvYmoK"
            "NCAwIG9iago8PAovVHlwZSAvUGFnZQovTWVkaWFCb3ggWyAwIDAgNjEyIDc5MiBdCi9SZXNvdXJjZXMgPDwKL0ZvbnQgPDwKL0YxIDUgMCBS"
            "Cj4+Cj4+Ci9Db250ZW50cyA2IDAgUgovUGFyZW50IDIgMCBSCj4+CmVuZG9iago1IDAgb2JqCjw8Ci9UeXBlIC9Gb250Ci9TdWJ0eXBlIC9U"
            "eXBlMQovQmFzZUZvbnQgL0hlbHZldGljYQovRW5jb2RpbmcgL1dpbkFuc2lFbmNvZGluZwo+PgplbmRvYmoKNiAwIG9iago8PAovTGVuZ3Ro"
            "IDM4Cj4+CnN0cmVhbQpCVCAvRjEgMTIgVGYgNzIgNzIwIFRkIChTYXlmYSAzKSBUaiBFVAplbmRzdHJlYW0KZW5kb2JqCnhyZWYKMCA3CjAw"
            "MDAwMDAwMDAgNjU1MzUgZiAKMDAwMDAwMDAxNSAwMDAwMCBuIAowMDAwMDAwMDU0IDAwMDAwIG4gCjAwMDAwMDAxMTMgMDAwMDAgbiAKMDAw"
            "MDAwMDE2MiAwMDAwMCBuIAowMDAwMDAwMjkwIDAwMDAwIG4gCjAwMDAwMDAzODcgMDAwMDAgbiAKdHJhaWxlcgo8PAovU2l6ZSA3Ci9Sb290"
            "IDMgMCBSCi9JbmZvIDEgMCBSCj4+CnN0YXJ0eHJlZgo0NzUKJSVFT0YK"
        ),
        (
            "JVBERi0xLjQKJeLjz9MKMSAwIG9iago8PAovUHJvZHVjZXIgKHB5cGRmKQo+PgplbmRvYmoKMiAwIG9iago8PAovVHlwZSAvUGFnZXMKL0Nv"
            "dW50IDEKL0tpZHMgWyA0IDAgUiBdCj4+CmVuZG9iagozIDAgb2JqCjw8Ci9UeXBlIC9DYXRhbG9nCi9QYWdlcyAyIDAgUgo+PgplbmRvYmoK"
            "NCAwIG9iago8PAovVHlwZSAvUGFnZQovTWVkaWFCb3ggWyAwIDAgNjEyIDc5MiBdCi9SZXNvdXJjZXMgPDwKL0ZvbnQgPDwKL0YxIDUgMCBS"
            "Cj4+Cj4+Ci9Db250ZW50cyA2IDAgUgovUGFyZW50IDIgMCBSCj4+CmVuZG9iago1IDAgb2JqCjw8Ci9UeXBlIC9Gb250Ci9TdWJ0eXBlIC9U"
            "eXBlMQovQmFzZUZvbnQgL0hlbHZldGljYQovRW5jb2RpbmcgL1dpbkFuc2lFbmNvZGluZwo+PgplbmRvYmoKNiAwIG9iago8PAovTGVuZ3Ro"
            "IDM4Cj4+CnN0cmVhbQpCVCAvRjEgMTIgVGYgNzIgNzIwIFRkIChTYXlmYSA0KSBUaiBFVAplbmRzdHJlYW0KZW5kb2JqCnhyZWYKMCA3CjAw"
            "MDAwMDAwMDAgNjU1MzUgZiAKMDAwMDAwMDAxNSAwMDAwMCBuIAowMDAwMDAwMDU0IDAwMDAwIG4gCjAwMDAwMDAxMTMgMDAwMDAgbiAKMDAw"
            "MDAwMDE2MiAwMDAwMCBuIAowMDAwMDAwMjkwIDAwMDAwIG4gCjAwMDAwMDAzODcgMDAwMDAgbiAKdHJhaWxlcgo8PAovU2l6ZSA3Ci9Sb290"
            "IDMgMCBSCi9JbmZvIDEgMCBSCj4+CnN0YXJ0eHJlZgo0NzUKJSVFT0YK"
        ),
        (
            "JVBERi0xLjQKJeLjz9MKMSAwIG9iago8PAovUHJvZHVjZXIgKHB5cGRmKQo+PgplbmRvYmoKMiAwIG9iago8PAovVHlwZSAvUGFnZXMKL0Nv"
            "dW50IDEKL0tpZHMgWyA0IDAgUiBdCj4+CmVuZG9iagozIDAgb2JqCjw8Ci9UeXBlIC9DYXRhbG9nCi9QYWdlcyAyIDAgUgo+PgplbmRvYmoK"
            "NCAwIG9iago8PAovVHlwZSAvUGFnZQovTWVkaWFCb3ggWyAwIDAgNjEyIDc5MiBdCi9SZXNvdXJjZXMgPDwKL0ZvbnQgPDwKL0YxIDUgMCBS"
            "Cj4+Cj4+Ci9Db250ZW50cyA2IDAgUgovUGFyZW50IDIgMCBSCj4+CmVuZG9iago1IDAgb2JqCjw8Ci9UeXBlIC9Gb250Ci9TdWJ0eXBlIC9U"
            "eXBlMQovQmFzZUZvbnQgL0hlbHZldGljYQovRW5jb2RpbmcgL1dpbkFuc2lFbmNvZGluZwo+PgplbmRvYmoKNiAwIG9iago8PAovTGVuZ3Ro"
            "IDM4Cj4+CnN0cmVhbQpCVCAvRjEgMTIgVGYgNzIgNzIwIFRkIChTYXlmYSA1KSBUaiBFVAplbmRzdHJlYW0KZW5kb2JqCnhyZWYKMCA3CjAw"
            "MDAwMDAwMDAgNjU1MzUgZiAKMDAwMDAwMDAxNSAwMDAwMCBuIAowMDAwMDAwMDU0IDAwMDAwIG4gCjAwMDAwMDAxMTMgMDAwMDAgbiAKMDAw"
            "MDAwMDE2MiAwMDAwMCBuIAowMDAwMDAwMjkwIDAwMDAwIG4gCjAwMDAwMDAzODcgMDAwMDAgbiAKdHJhaWxlcgo8PAovU2l6ZSA3Ci9Sb290"
            "IDMgMCBSCi9JbmZvIDEgMCBSCj4+CnN0YXJ0eHJlZgo0NzUKJSVFT0YK"
        ),
        (
            "JVBERi0xLjQKJeLjz9MKMSAwIG9iago8PAovUHJvZHVjZXIgKHB5cGRmKQo+PgplbmRvYmoKMiAwIG9iago8PAovVHlwZSAvUGFnZXMKL0Nv"
            "dW50IDEKL0tpZHMgWyA0IDAgUiBdCj4+CmVuZG9iagozIDAgb2JqCjw8Ci9UeXBlIC9DYXRhbG9nCi9QYWdlcyAyIDAgUgo+PgplbmRvYmoK"
            "NCAwIG9iago8PAovVHlwZSAvUGFnZQovTWVkaWFCb3ggWyAwIDAgNjEyIDc5MiBdCi9SZXNvdXJjZXMgPDwKL0ZvbnQgPDwKL0YxIDUgMCBS"
            "Cj4+Cj4+Ci9Db250ZW50cyA2IDAgUgovUGFyZW50IDIgMCBSCj4+CmVuZG9iago1IDAgb2JqCjw8Ci9UeXBlIC9Gb250Ci9TdWJ0eXBlIC9U"
            "eXBlMQovQmFzZUZvbnQgL0hlbHZldGljYQovRW5jb2RpbmcgL1dpbkFuc2lFbmNvZGluZwo+PgplbmRvYmoKNiAwIG9iago8PAovTGVuZ3Ro"
            "IDM4Cj4+CnN0cmVhbQpCVCAvRjEgMTIgVGYgNzIgNzIwIFRkIChTYXlmYSA2KSBUaiBFVAplbmRzdHJlYW0KZW5kb2JqCnhyZWYKMCA3CjAw"
            "MDAwMDAwMDAgNjU1MzUgZiAKMDAwMDAwMDAxNSAwMDAwMCBuIAowMDAwMDAwMDU0IDAwMDAwIG4gCjAwMDAwMDAxMTMgMDAwMDAgbiAKMDAw"
            "MDAwMDE2MiAwMDAwMCBuIAowMDAwMDAwMjkwIDAwMDAwIG4gCjAwMDAwMDAzODcgMDAwMDAgbiAKdHJhaWxlcgo8PAovU2l6ZSA3Ci9Sb290"
            "IDMgMCBSCi9JbmZvIDEgMCBSCj4+CnN0YXJ0eHJlZgo0NzUKJSVFT0YK"
        ),
        (
            "JVBERi0xLjQKJeLjz9MKMSAwIG9iago8PAovUHJvZHVjZXIgKHB5cGRmKQo+PgplbmRvYmoKMiAwIG9iago8PAovVHlwZSAvUGFnZXMKL0Nv"
            "dW50IDEKL0tpZHMgWyA0IDAgUiBdCj4+CmVuZG9iagozIDAgb2JqCjw8Ci9UeXBlIC9DYXRhbG9nCi9QYWdlcyAyIDAgUgo+PgplbmRvYmoK"
            "NCAwIG9iago8PAovVHlwZSAvUGFnZQovTWVkaWFCb3ggWyAwIDAgNjEyIDc5MiBdCi9SZXNvdXJjZXMgPDwKL0ZvbnQgPDwKL0YxIDUgMCBS"
            "Cj4+Cj4+Ci9Db250ZW50cyA2IDAgUgovUGFyZW50IDIgMCBSCj4+CmVuZG9iago1IDAgb2JqCjw8Ci9UeXBlIC9Gb250Ci9TdWJ0eXBlIC9U"
            "eXBlMQovQmFzZUZvbnQgL0hlbHZldGljYQovRW5jb2RpbmcgL1dpbkFuc2lFbmNvZGluZwo+PgplbmRvYmoKNiAwIG9iago8PAovTGVuZ3Ro"
            "IDM4Cj4+CnN0cmVhbQpCVCAvRjEgMTIgVGYgNzIgNzIwIFRkIChTYXlmYSA3KSBUaiBFVAplbmRzdHJlYW0KZW5kb2JqCnhyZWYKMCA3CjAw"
            "MDAwMDAwMDAgNjU1MzUgZiAKMDAwMDAwMDAxNSAwMDAwMCBuIAowMDAwMDAwMDU0IDAwMDAwIG4gCjAwMDAwMDAxMTMgMDAwMDAgbiAKMDAw"
            "MDAwMDE2MiAwMDAwMCBuIAowMDAwMDAwMjkwIDAwMDAwIG4gCjAwMDAwMDAzODcgMDAwMDAgbiAKdHJhaWxlcgo8PAovU2l6ZSA3Ci9Sb290"
            "IDMgMCBSCi9JbmZvIDEgMCBSCj4+CnN0YXJ0eHJlZgo0NzUKJSVFT0YK"
        ),
        (
            "JVBERi0xLjQKJeLjz9MKMSAwIG9iago8PAovUHJvZHVjZXIgKHB5cGRmKQo+PgplbmRvYmoKMiAwIG9iago8PAovVHlwZSAvUGFnZXMKL0Nv"
            "dW50IDEKL0tpZHMgWyA0IDAgUiBdCj4+CmVuZG9iagozIDAgb2JqCjw8Ci9UeXBlIC9DYXRhbG9nCi9QYWdlcyAyIDAgUgo+PgplbmRvYmoK"
            "NCAwIG9iago8PAovVHlwZSAvUGFnZQovTWVkaWFCb3ggWyAwIDAgNjEyIDc5MiBdCi9SZXNvdXJjZXMgPDwKL0ZvbnQgPDwKL0YxIDUgMCBS"
            "Cj4+Cj4+Ci9Db250ZW50cyA2IDAgUgovUGFyZW50IDIgMCBSCj4+CmVuZG9iago1IDAgb2JqCjw8Ci9UeXBlIC9Gb250Ci9TdWJ0eXBlIC9U"
            "eXBlMQovQmFzZUZvbnQgL0hlbHZldGljYQovRW5jb2RpbmcgL1dpbkFuc2lFbmNvZGluZwo+PgplbmRvYmoKNiAwIG9iago8PAovTGVuZ3Ro"
            "IDM4Cj4+CnN0cmVhbQpCVCAvRjEgMTIgVGYgNzIgNzIwIFRkIChTYXlmYSA4KSBUaiBFVAplbmRzdHJlYW0KZW5kb2JqCnhyZWYKMCA3CjAw"
            "MDAwMDAwMDAgNjU1MzUgZiAKMDAwMDAwMDAxNSAwMDAwMCBuIAowMDAwMDAwMDU0IDAwMDAwIG4gCjAwMDAwMDAxMTMgMDAwMDAgbiAKMDAw"
            "MDAwMDE2MiAwMDAwMCBuIAowMDAwMDAwMjkwIDAwMDAwIG4gCjAwMDAwMDAzODcgMDAwMDAgbiAKdHJhaWxlcgo8PAovU2l6ZSA3Ci9Sb290"
            "IDMgMCBSCi9JbmZvIDEgMCBSCj4+CnN0YXJ0eHJlZgo0NzUKJSVFT0YK"
        ),
        (
            "JVBERi0xLjQKJeLjz9MKMSAwIG9iago8PAovUHJvZHVjZXIgKHB5cGRmKQo+PgplbmRvYmoKMiAwIG9iago8PAovVHlwZSAvUGFnZXMKL0Nv"
            "dW50IDEKL0tpZHMgWyA0IDAgUiBdCj4+CmVuZG9iagozIDAgb2JqCjw8Ci9UeXBlIC9DYXRhbG9nCi9QYWdlcyAyIDAgUgo+PgplbmRvYmoK"
            "NCAwIG9iago8PAovVHlwZSAvUGFnZQovTWVkaWFCb3ggWyAwIDAgNjEyIDc5MiBdCi9SZXNvdXJjZXMgPDwKL0ZvbnQgPDwKL0YxIDUgMCBS"
            "Cj4+Cj4+Ci9Db250ZW50cyA2IDAgUgovUGFyZW50IDIgMCBSCj4+CmVuZG9iago1IDAgb2JqCjw8Ci9UeXBlIC9Gb250Ci9TdWJ0eXBlIC9U"
            "eXBlMQovQmFzZUZvbnQgL0hlbHZldGljYQovRW5jb2RpbmcgL1dpbkFuc2lFbmNvZGluZwo+PgplbmRvYmoKNiAwIG9iago8PAovTGVuZ3Ro"
            "IDM4Cj4+CnN0cmVhbQpCVCAvRjEgMTIgVGYgNzIgNzIwIFRkIChTYXlmYSA5KSBUaiBFVAplbmRzdHJlYW0KZW5kb2JqCnhyZWYKMCA3CjAw"
            "MDAwMDAwMDAgNjU1MzUgZiAKMDAwMDAwMDAxNSAwMDAwMCBuIAowMDAwMDAwMDU0IDAwMDAwIG4gCjAwMDAwMDAxMTMgMDAwMDAgbiAKMDAw"
            "MDAwMDE2MiAwMDAwMCBuIAowMDAwMDAwMjkwIDAwMDAwIG4gCjAwMDAwMDAzODcgMDAwMDAgbiAKdHJhaWxlcgo8PAovU2l6ZSA3Ci9Sb290"
            "IDMgMCBSCi9JbmZvIDEgMCBSCj4+CnN0YXJ0eHJlZgo0NzUKJSVFT0YK"
        ),
        (
            "JVBERi0xLjQKJeLjz9MKMSAwIG9iago8PAovUHJvZHVjZXIgKHB5cGRmKQo+PgplbmRvYmoKMiAwIG9iago8PAovVHlwZSAvUGFnZXMKL0Nv"
            "dW50IDEKL0tpZHMgWyA0IDAgUiBdCj4+CmVuZG9iagozIDAgb2JqCjw8Ci9UeXBlIC9DYXRhbG9nCi9QYWdlcyAyIDAgUgo+PgplbmRvYmoK"
            "NCAwIG9iago8PAovVHlwZSAvUGFnZQovTWVkaWFCb3ggWyAwIDAgNjEyIDc5MiBdCi9SZXNvdXJjZXMgPDwKL0ZvbnQgPDwKL0YxIDUgMCBS"
            "Cj4+Cj4+Ci9Db250ZW50cyA2IDAgUgovUGFyZW50IDIgMCBSCj4+CmVuZG9iago1IDAgb2JqCjw8Ci9UeXBlIC9Gb250Ci9TdWJ0eXBlIC9U"
            "eXBlMQovQmFzZUZvbnQgL0hlbHZldGljYQovRW5jb2RpbmcgL1dpbkFuc2lFbmNvZGluZwo+PgplbmRvYmoKNiAwIG9iago8PAovTGVuZ3Ro"
            "IDM5Cj4+CnN0cmVhbQpCVCAvRjEgMTIgVGYgNzIgNzIwIFRkIChTYXlmYSAxMCkgVGogRVQKZW5kc3RyZWFtCmVuZG9iagp4cmVmCjAgNwow"
            "MDAwMDAwMDAwIDY1NTM1IGYgCjAwMDAwMDAwMTUgMDAwMDAgbiAKMDAwMDAwMDA1NCAwMDAwMCBuIAowMDAwMDAwMTEzIDAwMDAwIG4gCjAw"
            "MDAwMDAxNjIgMDAwMDAgbiAKMDAwMDAwMDI5MCAwMDAwMCBuIAowMDAwMDAwMzg3IDAwMDAwIG4gCnRyYWlsZXIKPDwKL1NpemUgNwovUm9v"
            "dCAzIDAgUgovSW5mbyAxIDAgUgo+PgpzdGFydHhyZWYKNDc2CiUlRU9GCg=="
        ),
        (
            "JVBERi0xLjQKJeLjz9MKMSAwIG9iago8PAovUHJvZHVjZXIgKHB5cGRmKQo+PgplbmRvYmoKMiAwIG9iago8PAovVHlwZSAvUGFnZXMKL0Nv"
            "dW50IDEKL0tpZHMgWyA0IDAgUiBdCj4+CmVuZG9iagozIDAgb2JqCjw8Ci9UeXBlIC9DYXRhbG9nCi9QYWdlcyAyIDAgUgo+PgplbmRvYmoK"
            "NCAwIG9iago8PAovVHlwZSAvUGFnZQovTWVkaWFCb3ggWyAwIDAgNjEyIDc5MiBdCi9SZXNvdXJjZXMgPDwKL0ZvbnQgPDwKL0YxIDUgMCBS"
            "Cj4+Cj4+Ci9Db250ZW50cyA2IDAgUgovUGFyZW50IDIgMCBSCj4+CmVuZG9iago1IDAgb2JqCjw8Ci9UeXBlIC9Gb250Ci9TdWJ0eXBlIC9U"
            "eXBlMQovQmFzZUZvbnQgL0hlbHZldGljYQovRW5jb2RpbmcgL1dpbkFuc2lFbmNvZGluZwo+PgplbmRvYmoKNiAwIG9iago8PAovTGVuZ3Ro"
            "IDM4Cj4+CnN0cmVhbQpCVCAvRjEgMTIgVGYgNzIgNzIwIFRkIChTYXlmYSAxKSBUaiBFVAplbmRzdHJlYW0KZW5kb2JqCnhyZWYKMCA3CjAw"
            "MDAwMDAwMDAgNjU1MzUgZiAKMDAwMDAwMDAxNSAwMDAwMCBuIAowMDAwMDAwMDU0IDAwMDAwIG4gCjAwMDAwMDAxMTMgMDAwMDAgbiAKMDAw"
            "MDAwMDE2MiAwMDAwMCBuIAowMDAwMDAwMjkwIDAwMDAwIG4gCjAwMDAwMDAzODcgMDAwMDAgbiAKdHJhaWxlcgo8PAovU2l6ZSA3Ci9Sb290"
            "IDMgMCBSCi9JbmZvIDEgMCBSCj4+CnN0YXJ0eHJlZgo0NzUKJSVFT0YK"
        ),
        (
            "JVBERi0xLjQKJeLjz9MKMSAwIG9iago8PAovUHJvZHVjZXIgKHB5cGRmKQo+PgplbmRvYmoKMiAwIG9iago8PAovVHlwZSAvUGFnZXMKL0Nv"
            "dW50IDEKL0tpZHMgWyA0IDAgUiBdCj4+CmVuZG9iagozIDAgb2JqCjw8Ci9UeXBlIC9DYXRhbG9nCi9QYWdlcyAyIDAgUgo+PgplbmRvYmoK"
            "NCAwIG9iago8PAovVHlwZSAvUGFnZQovTWVkaWFCb3ggWyAwIDAgNjEyIDc5MiBdCi9SZXNvdXJjZXMgPDwKL0ZvbnQgPDwKL0YxIDUgMCBS"
            "Cj4+Cj4+Ci9Db250ZW50cyA2IDAgUgovUGFyZW50IDIgMCBSCj4+CmVuZG9iago1IDAgb2JqCjw8Ci9UeXBlIC9Gb250Ci9TdWJ0eXBlIC9U"
            "eXBlMQovQmFzZUZvbnQgL0hlbHZldGljYQovRW5jb2RpbmcgL1dpbkFuc2lFbmNvZGluZwo+PgplbmRvYmoKNiAwIG9iago8PAovTGVuZ3Ro"
            "IDM4Cj4+CnN0cmVhbQpCVCAvRjEgMTIgVGYgNzIgNzIwIFRkIChTYXlmYSAyKSBUaiBFVAplbmRzdHJlYW0KZW5kb2JqCnhyZWYKMCA3CjAw"
            "MDAwMDAwMDAgNjU1MzUgZiAKMDAwMDAwMDAxNSAwMDAwMCBuIAowMDAwMDAwMDU0IDAwMDAwIG4gCjAwMDAwMDAxMTMgMDAwMDAgbiAKMDAw"
            "MDAwMDE2MiAwMDAwMCBuIAowMDAwMDAwMjkwIDAwMDAwIG4gCjAwMDAwMDAzODcgMDAwMDAgbiAKdHJhaWxlcgo8PAovU2l6ZSA3Ci9Sb290"
            "IDMgMCBSCi9JbmZvIDEgMCBSCj4+CnN0YXJ0eHJlZgo0NzUKJSVFT0YK"
        ),
        (
            "JVBERi0xLjQKJeLjz9MKMSAwIG9iago8PAovUHJvZHVjZXIgKHB5cGRmKQo+PgplbmRvYmoKMiAwIG9iago8PAovVHlwZSAvUGFnZXMKL0Nv"
            "dW50IDEKL0tpZHMgWyA0IDAgUiBdCj4+CmVuZG9iagozIDAgb2JqCjw8Ci9UeXBlIC9DYXRhbG9nCi9QYWdlcyAyIDAgUgo+PgplbmRvYmoK"
            "NCAwIG9iago8PAovVHlwZSAvUGFnZQovTWVkaWFCb3ggWyAwIDAgNjEyIDc5MiBdCi9SZXNvdXJjZXMgPDwKL0ZvbnQgPDwKL0YxIDUgMCBS"
            "Cj4+Cj4+Ci9Db250ZW50cyA2IDAgUgovUGFyZW50IDIgMCBSCj4+CmVuZG9iago1IDAgb2JqCjw8Ci9UeXBlIC9Gb250Ci9TdWJ0eXBlIC9U"
            "eXBlMQovQmFzZUZvbnQgL0hlbHZldGljYQovRW5jb2RpbmcgL1dpbkFuc2lFbmNvZGluZwo+PgplbmRvYmoKNiAwIG9iago8PAovTGVuZ3Ro"
            "IDM4Cj4+CnN0cmVhbQpCVCAvRjEgMTIgVGYgNzIgNzIwIFRkIChTYXlmYSAzKSBUaiBFVAplbmRzdHJlYW0KZW5kb2JqCnhyZWYKMCA3CjAw"
            "MDAwMDAwMDAgNjU1MzUgZiAKMDAwMDAwMDAxNSAwMDAwMCBuIAowMDAwMDAwMDU0IDAwMDAwIG4gCjAwMDAwMDAxMTMgMDAwMDAgbiAKMDAw"
            "MDAwMDE2MiAwMDAwMCBuIAowMDAwMDAwMjkwIDAwMDAwIG4gCjAwMDAwMDAzODcgMDAwMDAgbiAKdHJhaWxlcgo8PAovU2l6ZSA3Ci9Sb290"
            "IDMgMCBSCi9JbmZvIDEgMCBSCj4+CnN0YXJ0eHJlZgo0NzUKJSVFT0YK"
        ),
        (
            "JVBERi0xLjQKJeLjz9MKMSAwIG9iago8PAovUHJvZHVjZXIgKHB5cGRmKQo+PgplbmRvYmoKMiAwIG9iago8PAovVHlwZSAvUGFnZXMKL0Nv"
            "dW50IDEKL0tpZHMgWyA0IDAgUiBdCj4+CmVuZG9iagozIDAgb2JqCjw8Ci9UeXBlIC9DYXRhbG9nCi9QYWdlcyAyIDAgUgo+PgplbmRvYmoK"
            "NCAwIG9iago8PAovVHlwZSAvUGFnZQovTWVkaWFCb3ggWyAwIDAgNjEyIDc5MiBdCi9SZXNvdXJjZXMgPDwKL0ZvbnQgPDwKL0YxIDUgMCBS"
            "Cj4+Cj4+Ci9Db250ZW50cyA2IDAgUgovUGFyZW50IDIgMCBSCj4+CmVuZG9iago1IDAgb2JqCjw8Ci9UeXBlIC9Gb250Ci9TdWJ0eXBlIC9U"
            "eXBlMQovQmFzZUZvbnQgL0hlbHZldGljYQovRW5jb2RpbmcgL1dpbkFuc2lFbmNvZGluZwo+PgplbmRvYmoKNiAwIG9iago8PAovTGVuZ3Ro"
            "IDM4Cj4+CnN0cmVhbQpCVCAvRjEgMTIgVGYgNzIgNzIwIFRkIChTYXlmYSA0KSBUaiBFVAplbmRzdHJlYW0KZW5kb2JqCnhyZWYKMCA3CjAw"
            "MDAwMDAwMDAgNjU1MzUgZiAKMDAwMDAwMDAxNSAwMDAwMCBuIAowMDAwMDAwMDU0IDAwMDAwIG4gCjAwMDAwMDAxMTMgMDAwMDAgbiAKMDAw"
            "MDAwMDE2MiAwMDAwMCBuIAowMDAwMDAwMjkwIDAwMDAwIG4gCjAwMDAwMDAzODcgMDAwMDAgbiAKdHJhaWxlcgo8PAovU2l6ZSA3Ci9Sb290"
            "IDMgMCBSCi9JbmZvIDEgMCBSCj4+CnN0YXJ0eHJlZgo0NzUKJSVFT0YK"
        ),
        (
            "JVBERi0xLjQKJeLjz9MKMSAwIG9iago8PAovUHJvZHVjZXIgKHB5cGRmKQo+PgplbmRvYmoKMiAwIG9iago8PAovVHlwZSAvUGFnZXMKL0Nv"
            "dW50IDEKL0tpZHMgWyA0IDAgUiBdCj4+CmVuZG9iagozIDAgb2JqCjw8Ci9UeXBlIC9DYXRhbG9nCi9QYWdlcyAyIDAgUgo+PgplbmRvYmoK"
            "NCAwIG9iago8PAovVHlwZSAvUGFnZQovTWVkaWFCb3ggWyAwIDAgNjEyIDc5MiBdCi9SZXNvdXJjZXMgPDwKL0ZvbnQgPDwKL0YxIDUgMCBS"
            "Cj4+Cj4+Ci9Db250ZW50cyA2IDAgUgovUGFyZW50IDIgMCBSCj4+CmVuZG9iago1IDAgb2JqCjw8Ci9UeXBlIC9Gb250Ci9TdWJ0eXBlIC9U"
            "eXBlMQovQmFzZUZvbnQgL0hlbHZldGljYQovRW5jb2RpbmcgL1dpbkFuc2lFbmNvZGluZwo+PgplbmRvYmoKNiAwIG9iago8PAovTGVuZ3Ro"
            "IDM4Cj4+CnN0cmVhbQpCVCAvRjEgMTIgVGYgNzIgNzIwIFRkIChTYXlmYSA1KSBUaiBFVAplbmRzdHJlYW0KZW5kb2JqCnhyZWYKMCA3CjAw"
            "MDAwMDAwMDAgNjU1MzUgZiAKMDAwMDAwMDAxNSAwMDAwMCBuIAowMDAwMDAwMDU0IDAwMDAwIG4gCjAwMDAwMDAxMTMgMDAwMDAgbiAKMDAw"
            "MDAwMDE2MiAwMDAwMCBuIAowMDAwMDAwMjkwIDAwMDAwIG4gCjAwMDAwMDAzODcgMDAwMDAgbiAKdHJhaWxlcgo8PAovU2l6ZSA3Ci9Sb290"
            "IDMgMCBSCi9JbmZvIDEgMCBSCj4+CnN0YXJ0eHJlZgo0NzUKJSVFT0YK"
        ),
        (
            "JVBERi0xLjQKJeLjz9MKMSAwIG9iago8PAovUHJvZHVjZXIgKHB5cGRmKQo+PgplbmRvYmoKMiAwIG9iago8PAovVHlwZSAvUGFnZXMKL0Nv"
            "dW50IDEKL0tpZHMgWyA0IDAgUiBdCj4+CmVuZG9iagozIDAgb2JqCjw8Ci9UeXBlIC9DYXRhbG9nCi9QYWdlcyAyIDAgUgo+PgplbmRvYmoK"
            "NCAwIG9iago8PAovVHlwZSAvUGFnZQovTWVkaWFCb3ggWyAwIDAgNjEyIDc5MiBdCi9SZXNvdXJjZXMgPDwKL0ZvbnQgPDwKL0YxIDUgMCBS"
            "Cj4+Cj4+Ci9Db250ZW50cyA2IDAgUgovUGFyZW50IDIgMCBSCj4+CmVuZG9iago1IDAgb2JqCjw8Ci9UeXBlIC9Gb250Ci9TdWJ0eXBlIC9U"
            "eXBlMQovQmFzZUZvbnQgL0hlbHZldGljYQovRW5jb2RpbmcgL1dpbkFuc2lFbmNvZGluZwo+PgplbmRvYmoKNiAwIG9iago8PAovTGVuZ3Ro"
            "IDM4Cj4+CnN0cmVhbQpCVCAvRjEgMTIgVGYgNzIgNzIwIFRkIChTYXlmYSA2KSBUaiBFVAplbmRzdHJlYW0KZW5kb2JqCnhyZWYKMCA3CjAw"
            "MDAwMDAwMDAgNjU1MzUgZiAKMDAwMDAwMDAxNSAwMDAwMCBuIAowMDAwMDAwMDU0IDAwMDAwIG4gCjAwMDAwMDAxMTMgMDAwMDAgbiAKMDAw"
            "MDAwMDE2MiAwMDAwMCBuIAowMDAwMDAwMjkwIDAwMDAwIG4gCjAwMDAwMDAzODcgMDAwMDAgbiAKdHJhaWxlcgo8PAovU2l6ZSA3Ci9Sb290"
            "IDMgMCBSCi9JbmZvIDEgMCBSCj4+CnN0YXJ0eHJlZgo0NzUKJSVFT0YK"
        ),
        (
            "JVBERi0xLjQKJeLjz9MKMSAwIG9iago8PAovUHJvZHVjZXIgKHB5cGRmKQo+PgplbmRvYmoKMiAwIG9iago8PAovVHlwZSAvUGFnZXMKL0Nv"
            "dW50IDEKL0tpZHMgWyA0IDAgUiBdCj4+CmVuZG9iagozIDAgb2JqCjw8Ci9UeXBlIC9DYXRhbG9nCi9QYWdlcyAyIDAgUgo+PgplbmRvYmoK"
            "NCAwIG9iago8PAovVHlwZSAvUGFnZQovTWVkaWFCb3ggWyAwIDAgNjEyIDc5MiBdCi9SZXNvdXJjZXMgPDwKL0ZvbnQgPDwKL0YxIDUgMCBS"
            "Cj4+Cj4+Ci9Db250ZW50cyA2IDAgUgovUGFyZW50IDIgMCBSCj4+CmVuZG9iago1IDAgb2JqCjw8Ci9UeXBlIC9Gb250Ci9TdWJ0eXBlIC9U"
            "eXBlMQovQmFzZUZvbnQgL0hlbHZldGljYQovRW5jb2RpbmcgL1dpbkFuc2lFbmNvZGluZwo+PgplbmRvYmoKNiAwIG9iago8PAovTGVuZ3Ro"
            "IDM4Cj4+CnN0cmVhbQpCVCAvRjEgMTIgVGYgNzIgNzIwIFRkIChTYXlmYSA3KSBUaiBFVAplbmRzdHJlYW0KZW5kb2JqCnhyZWYKMCA3CjAw"
            "MDAwMDAwMDAgNjU1MzUgZiAKMDAwMDAwMDAxNSAwMDAwMCBuIAowMDAwMDAwMDU0IDAwMDAwIG4gCjAwMDAwMDAxMTMgMDAwMDAgbiAKMDAw"
            "MDAwMDE2MiAwMDAwMCBuIAowMDAwMDAwMjkwIDAwMDAwIG4gCjAwMDAwMDAzODcgMDAwMDAgbiAKdHJhaWxlcgo8PAovU2l6ZSA3Ci9Sb290"
            "IDMgMCBSCi9JbmZvIDEgMCBSCj4+CnN0YXJ0eHJlZgo0NzUKJSVFT0YK"
        ),
        (
            "JVBERi0xLjQKJeLjz9MKMSAwIG9iago8PAovUHJvZHVjZXIgKHB5cGRmKQo+PgplbmRvYmoKMiAwIG9iago8PAovVHlwZSAvUGFnZXMKL0Nv"
            "dW50IDEKL0tpZHMgWyA0IDAgUiBdCj4+CmVuZG9iagozIDAgb2JqCjw8Ci9UeXBlIC9DYXRhbG9nCi9QYWdlcyAyIDAgUgo+PgplbmRvYmoK"
            "NCAwIG9iago8PAovVHlwZSAvUGFnZQovTWVkaWFCb3ggWyAwIDAgNjEyIDc5MiBdCi9SZXNvdXJjZXMgPDwKL0ZvbnQgPDwKL0YxIDUgMCBS"
            "Cj4+Cj4+Ci9Db250ZW50cyA2IDAgUgovUGFyZW50IDIgMCBSCj4+CmVuZG9iago1IDAgb2JqCjw8Ci9UeXBlIC9Gb250Ci9TdWJ0eXBlIC9U"
            "eXBlMQovQmFzZUZvbnQgL0hlbHZldGljYQovRW5jb2RpbmcgL1dpbkFuc2lFbmNvZGluZwo+PgplbmRvYmoKNiAwIG9iago8PAovTGVuZ3Ro"
            "IDM4Cj4+CnN0cmVhbQpCVCAvRjEgMTIgVGYgNzIgNzIwIFRkIChTYXlmYSA4KSBUaiBFVAplbmRzdHJlYW0KZW5kb2JqCnhyZWYKMCA3CjAw"
            "MDAwMDAwMDAgNjU1MzUgZiAKMDAwMDAwMDAxNSAwMDAwMCBuIAowMDAwMDAwMDU0IDAwMDAwIG4gCjAwMDAwMDAxMTMgMDAwMDAgbiAKMDAw"
            "MDAwMDE2MiAwMDAwMCBuIAowMDAwMDAwMjkwIDAwMDAwIG4gCjAwMDAwMDAzODcgMDAwMDAgbiAKdHJhaWxlcgo8PAovU2l6ZSA3Ci9Sb290"
            "IDMgMCBSCi9JbmZvIDEgMCBSCj4+CnN0YXJ0eHJlZgo0NzUKJSVFT0YK"
        ),
        (
            "JVBERi0xLjQKJeLjz9MKMSAwIG9iago8PAovUHJvZHVjZXIgKHB5cGRmKQo+PgplbmRvYmoKMiAwIG9iago8PAovVHlwZSAvUGFnZXMKL0Nv"
            "dW50IDEKL0tpZHMgWyA0IDAgUiBdCj4+CmVuZG9iagozIDAgb2JqCjw8Ci9UeXBlIC9DYXRhbG9nCi9QYWdlcyAyIDAgUgo+PgplbmRvYmoK"
            "NCAwIG9iago8PAovVHlwZSAvUGFnZQovTWVkaWFCb3ggWyAwIDAgNjEyIDc5MiBdCi9SZXNvdXJjZXMgPDwKL0ZvbnQgPDwKL0YxIDUgMCBS"
            "Cj4+Cj4+Ci9Db250ZW50cyA2IDAgUgovUGFyZW50IDIgMCBSCj4+CmVuZG9iago1IDAgb2JqCjw8Ci9UeXBlIC9Gb250Ci9TdWJ0eXBlIC9U"
            "eXBlMQovQmFzZUZvbnQgL0hlbHZldGljYQovRW5jb2RpbmcgL1dpbkFuc2lFbmNvZGluZwo+PgplbmRvYmoKNiAwIG9iago8PAovTGVuZ3Ro"
            "IDM4Cj4+CnN0cmVhbQpCVCAvRjEgMTIgVGYgNzIgNzIwIFRkIChTYXlmYSA5KSBUaiBFVAplbmRzdHJlYW0KZW5kb2JqCnhyZWYKMCA3CjAw"
            "MDAwMDAwMDAgNjU1MzUgZiAKMDAwMDAwMDAxNSAwMDAwMCBuIAowMDAwMDAwMDU0IDAwMDAwIG4gCjAwMDAwMDAxMTMgMDAwMDAgbiAKMDAw"
            "MDAwMDE2MiAwMDAwMCBuIAowMDAwMDAwMjkwIDAwMDAwIG4gCjAwMDAwMDAzODcgMDAwMDAgbiAKdHJhaWxlcgo8PAovU2l6ZSA3Ci9Sb290"
            "IDMgMCBSCi9JbmZvIDEgMCBSCj4+CnN0YXJ0eHJlZgo0NzUKJSVFT0YK"
        ),
        (
            "JVBERi0xLjQKJeLjz9MKMSAwIG9iago8PAovUHJvZHVjZXIgKHB5cGRmKQo+PgplbmRvYmoKMiAwIG9iago8PAovVHlwZSAvUGFnZXMKL0Nv"
            "dW50IDEKL0tpZHMgWyA0IDAgUiBdCj4+CmVuZG9iagozIDAgb2JqCjw8Ci9UeXBlIC9DYXRhbG9nCi9QYWdlcyAyIDAgUgo+PgplbmRvYmoK"
            "NCAwIG9iago8PAovVHlwZSAvUGFnZQovTWVkaWFCb3ggWyAwIDAgNjEyIDc5MiBdCi9SZXNvdXJjZXMgPDwKL0ZvbnQgPDwKL0YxIDUgMCBS"
            "Cj4+Cj4+Ci9Db250ZW50cyA2IDAgUgovUGFyZW50IDIgMCBSCj4+CmVuZG9iago1IDAgb2JqCjw8Ci9UeXBlIC9Gb250Ci9TdWJ0eXBlIC9U"
            "eXBlMQovQmFzZUZvbnQgL0hlbHZldGljYQovRW5jb2RpbmcgL1dpbkFuc2lFbmNvZGluZwo+PgplbmRvYmoKNiAwIG9iago8PAovTGVuZ3Ro"
            "IDM5Cj4+CnN0cmVhbQpCVCAvRjEgMTIgVGYgNzIgNzIwIFRkIChTYXlmYSAxMCkgVGogRVQKZW5kc3RyZWFtCmVuZG9iagp4cmVmCjAgNwow"
            "MDAwMDAwMDAwIDY1NTM1IGYgCjAwMDAwMDAwMTUgMDAwMDAgbiAKMDAwMDAwMDA1NCAwMDAwMCBuIAowMDAwMDAwMTEzIDAwMDAwIG4gCjAw"
            "MDAwMDAxNjIgMDAwMDAgbiAKMDAwMDAwMDI5MCAwMDAwMCBuIAowMDAwMDAwMzg3IDAwMDAwIG4gCnRyYWlsZXIKPDwKL1NpemUgNwovUm9v"
            "dCAzIDAgUgovSW5mbyAxIDAgUgo+PgpzdGFydHhyZWYKNDc2CiUlRU9GCg=="
        ),
    ],
    "input-size-max": [
        (
            "JVBERi0xLjQKJeLjz9MKMSAwIG9iago8PAovUHJvZHVjZXIgKHB5cGRmKQo+PgplbmRvYmoKMiAwIG9iago8PAovVHlwZSAvUGFnZXMKL0Nv"
            "dW50IDEKL0tpZHMgWyA0IDAgUiBdCj4+CmVuZG9iagozIDAgb2JqCjw8Ci9UeXBlIC9DYXRhbG9nCi9QYWdlcyAyIDAgUgo+PgplbmRvYmoK"
            "NCAwIG9iago8PAovVHlwZSAvUGFnZQovTWVkaWFCb3ggWyAwIDAgNjEyIDc5MiBdCi9SZXNvdXJjZXMgPDwKL0ZvbnQgPDwKL0YxIDUgMCBS"
            "Cj4+Cj4+Ci9Db250ZW50cyA2IDAgUgovUGFyZW50IDIgMCBSCj4+CmVuZG9iago1IDAgb2JqCjw8Ci9UeXBlIC9Gb250Ci9TdWJ0eXBlIC9U"
            "eXBlMQovQmFzZUZvbnQgL0hlbHZldGljYQovRW5jb2RpbmcgL1dpbkFuc2lFbmNvZGluZwo+PgplbmRvYmoKNiAwIG9iago8PAovTGVuZ3Ro"
            "IDQ4NTM4Cj4+CnN0cmVhbQpCVCAvRjEgMTIgVGYgNzIgNzIwIFRkIChhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZn"
            "aGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWog"
            "YWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNk"
            "ZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdo"
            "aWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBh"
            "YmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2Rl"
            "ZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hp"
            "aiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFi"
            "Y2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVm"
            "Z2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlq"
            "IGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJj"
            "ZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZn"
            "aGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWog"
            "YWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNk"
            "ZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdo"
            "aWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBh"
            "YmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2Rl"
            "ZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hp"
            "aiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFi"
            "Y2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVm"
            "Z2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlq"
            "IGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJj"
            "ZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZn"
            "aGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWog"
            "YWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNk"
            "ZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdo"
            "aWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBh"
            "YmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2Rl"
            "ZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hp"
            "aiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFi"
            "Y2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVm"
            "Z2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlq"
            "IGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJj"
            "ZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZn"
            "aGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWog"
            "YWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNk"
            "ZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdo"
            "aWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBh"
            "YmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2Rl"
            "ZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hp"
            "aiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFi"
            "Y2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVm"
            "Z2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlq"
            "IGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJj"
            "ZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZn"
            "aGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWog"
            "YWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNk"
            "ZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdo"
            "aWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBh"
            "YmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2Rl"
            "ZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hp"
            "aiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFi"
            "Y2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVm"
            "Z2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlq"
            "IGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJj"
            "ZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZn"
            "aGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWog"
            "YWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNk"
            "ZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdo"
            "aWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBh"
            "YmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2Rl"
            "ZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hp"
            "aiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFi"
            "Y2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVm"
            "Z2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlq"
            "IGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJj"
            "ZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZn"
            "aGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWog"
            "YWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNk"
            "ZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdo"
            "aWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBh"
            "YmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2Rl"
            "ZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hp"
            "aiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFi"
            "Y2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVm"
            "Z2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlq"
            "IGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJj"
            "ZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZn"
            "aGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWog"
            "YWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNk"
            "ZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdo"
            "aWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBh"
            "YmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2Rl"
            "ZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hp"
            "aiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFi"
            "Y2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVm"
            "Z2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlq"
            "IGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJj"
            "ZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZn"
            "aGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWog"
            "YWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNk"
            "ZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdo"
            "aWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBh"
            "YmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2Rl"
            "ZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hp"
            "aiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFi"
            "Y2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVm"
            "Z2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlq"
            "IGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJj"
            "ZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZn"
            "aGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWog"
            "YWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNk"
            "ZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdo"
            "aWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBh"
            "YmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2Rl"
            "ZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hp"
            "aiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFi"
            "Y2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVm"
            "Z2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlq"
            "IGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJj"
            "ZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZn"
            "aGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWog"
            "YWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNk"
            "ZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdo"
            "aWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBh"
            "YmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2Rl"
            "ZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hp"
            "aiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFi"
            "Y2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVm"
            "Z2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlq"
            "IGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJj"
            "ZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZn"
            "aGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWog"
            "YWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNk"
            "ZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdo"
            "aWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBh"
            "YmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2Rl"
            "ZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hp"
            "aiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFi"
            "Y2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVm"
            "Z2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlq"
            "IGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJj"
            "ZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZn"
            "aGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWog"
            "YWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNk"
            "ZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdo"
            "aWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBh"
            "YmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2Rl"
            "ZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hp"
            "aiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFi"
            "Y2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVm"
            "Z2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlq"
            "IGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJj"
            "ZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZn"
            "aGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWog"
            "YWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNk"
            "ZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdo"
            "aWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBh"
            "YmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2Rl"
            "ZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hp"
            "aiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFi"
            "Y2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVm"
            "Z2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlq"
            "IGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJj"
            "ZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZn"
            "aGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWog"
            "YWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNk"
            "ZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdo"
            "aWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBh"
            "YmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2Rl"
            "ZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hp"
            "aiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFi"
            "Y2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVm"
            "Z2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlq"
            "IGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJj"
            "ZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZn"
            "aGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWog"
            "YWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNk"
            "ZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdo"
            "aWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBh"
            "YmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2Rl"
            "ZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hp"
            "aiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFi"
            "Y2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVm"
            "Z2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlq"
            "IGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJj"
            "ZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZn"
            "aGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWog"
            "YWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNk"
            "ZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdo"
            "aWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBh"
            "YmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2Rl"
            "ZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hp"
            "aiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFi"
            "Y2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVm"
            "Z2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlq"
            "IGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJj"
            "ZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZn"
            "aGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWog"
            "YWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNk"
            "ZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdo"
            "aWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBh"
            "YmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2Rl"
            "ZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hp"
            "aiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFi"
            "Y2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVm"
            "Z2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlq"
            "IGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJj"
            "ZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZn"
            "aGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWog"
            "YWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNk"
            "ZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdo"
            "aWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBh"
            "YmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2Rl"
            "ZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hp"
            "aiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFi"
            "Y2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVm"
            "Z2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlq"
            "IGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJj"
            "ZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZn"
            "aGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWog"
            "YWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNk"
            "ZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdo"
            "aWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBh"
            "YmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2Rl"
            "ZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hp"
            "aiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFi"
            "Y2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVm"
            "Z2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlq"
            "IGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJj"
            "ZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZn"
            "aGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWog"
            "YWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNk"
            "ZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdo"
            "aWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBh"
            "YmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2Rl"
            "ZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hp"
            "aiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFi"
            "Y2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVm"
            "Z2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlq"
            "IGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJj"
            "ZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZn"
            "aGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWog"
            "YWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNk"
            "ZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdo"
            "aWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBh"
            "YmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2Rl"
            "ZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hp"
            "aiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFi"
            "Y2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVm"
            "Z2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlq"
            "IGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJj"
            "ZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZn"
            "aGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWog"
            "YWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNk"
            "ZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdo"
            "aWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBh"
            "YmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2Rl"
            "ZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hp"
            "aiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFi"
            "Y2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVm"
            "Z2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlq"
            "IGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJj"
            "ZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZn"
            "aGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWog"
            "YWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNk"
            "ZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdo"
            "aWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBh"
            "YmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2Rl"
            "ZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hp"
            "aiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFi"
            "Y2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVm"
            "Z2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlq"
            "IGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJj"
            "ZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZn"
            "aGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWog"
            "YWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNk"
            "ZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdo"
            "aWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBh"
            "YmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2Rl"
            "ZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hp"
            "aiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFi"
            "Y2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVm"
            "Z2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlq"
            "IGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJj"
            "ZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZn"
            "aGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWog"
            "YWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNk"
            "ZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdo"
            "aWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBh"
            "YmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2Rl"
            "ZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hp"
            "aiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFi"
            "Y2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVm"
            "Z2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlq"
            "IGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJj"
            "ZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZn"
            "aGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWog"
            "YWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNk"
            "ZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdo"
            "aWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBh"
            "YmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2Rl"
            "ZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hp"
            "aiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFi"
            "Y2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVm"
            "Z2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlq"
            "IGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJj"
            "ZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZn"
            "aGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWog"
            "YWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNk"
            "ZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdo"
            "aWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBh"
            "YmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2Rl"
            "ZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hp"
            "aiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFi"
            "Y2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVm"
            "Z2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlq"
            "IGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJj"
            "ZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZn"
            "aGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWog"
            "YWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNk"
            "ZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdo"
            "aWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBh"
            "YmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2Rl"
            "ZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hp"
            "aiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFi"
            "Y2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVm"
            "Z2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlq"
            "IGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJj"
            "ZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZn"
            "aGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWog"
            "YWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNk"
            "ZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdo"
            "aWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBh"
            "YmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2Rl"
            "ZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hp"
            "aiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFi"
            "Y2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVm"
            "Z2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlq"
            "IGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJj"
            "ZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZn"
            "aGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWog"
            "YWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNk"
            "ZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdo"
            "aWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBh"
            "YmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2Rl"
            "ZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hp"
            "aiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFi"
            "Y2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVm"
            "Z2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlq"
            "IGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJj"
            "ZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZn"
            "aGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWog"
            "YWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNk"
            "ZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdo"
            "aWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBh"
            "YmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2Rl"
            "ZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hp"
            "aiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFi"
            "Y2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVm"
            "Z2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlq"
            "IGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJj"
            "ZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZn"
            "aGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWog"
            "YWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNk"
            "ZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdo"
            "aWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBh"
            "YmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2Rl"
            "ZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hp"
            "aiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFi"
            "Y2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVm"
            "Z2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlq"
            "IGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJj"
            "ZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZn"
            "aGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWog"
            "YWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNk"
            "ZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdo"
            "aWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBh"
            "YmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2Rl"
            "ZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hp"
            "aiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFi"
            "Y2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVm"
            "Z2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlq"
            "IGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJj"
            "ZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZn"
            "aGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWog"
            "YWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNk"
            "ZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdo"
            "aWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBh"
            "YmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2Rl"
            "ZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hp"
            "aiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFi"
            "Y2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVm"
            "Z2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlq"
            "IGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJj"
            "ZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZn"
            "aGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWog"
            "YWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNk"
            "ZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdo"
            "aWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBh"
            "YmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2Rl"
            "ZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hp"
            "aiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFi"
            "Y2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVm"
            "Z2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlq"
            "IGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJj"
            "ZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZn"
            "aGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWog"
            "YWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNk"
            "ZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdo"
            "aWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBh"
            "YmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2Rl"
            "ZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hp"
            "aiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFi"
            "Y2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVm"
            "Z2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlq"
            "IGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJj"
            "ZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZn"
            "aGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWog"
            "YWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNk"
            "ZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdo"
            "aWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBh"
            "YmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2Rl"
            "ZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hp"
            "aiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFi"
            "Y2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVm"
            "Z2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlq"
            "IGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJj"
            "ZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZn"
            "aGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWog"
            "YWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNk"
            "ZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdo"
            "aWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBh"
            "YmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2Rl"
            "ZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hp"
            "aiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFi"
            "Y2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVm"
            "Z2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlq"
            "IGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJj"
            "ZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZn"
            "aGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWog"
            "YWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNk"
            "ZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdo"
            "aWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBh"
            "YmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2Rl"
            "ZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hp"
            "aiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFi"
            "Y2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVm"
            "Z2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlq"
            "IGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJj"
            "ZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZn"
            "aGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWog"
            "YWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNk"
            "ZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdo"
            "aWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBh"
            "YmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2Rl"
            "ZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hp"
            "aiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFi"
            "Y2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVm"
            "Z2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlq"
            "IGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJj"
            "ZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZn"
            "aGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWog"
            "YWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNk"
            "ZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdo"
            "aWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBh"
            "YmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2Rl"
            "ZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hp"
            "aiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFi"
            "Y2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVm"
            "Z2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlq"
            "IGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJj"
            "ZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZn"
            "aGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWog"
            "YWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNk"
            "ZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdo"
            "aWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBh"
            "YmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2Rl"
            "ZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hp"
            "aiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFi"
            "Y2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVm"
            "Z2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlq"
            "IGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJj"
            "ZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZn"
            "aGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWog"
            "YWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNk"
            "ZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdo"
            "aWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBh"
            "YmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2Rl"
            "ZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hp"
            "aiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFi"
            "Y2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVm"
            "Z2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlq"
            "IGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJj"
            "ZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZn"
            "aGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWog"
            "YWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNk"
            "ZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdo"
            "aWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBh"
            "YmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2Rl"
            "ZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hp"
            "aiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFi"
            "Y2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVm"
            "Z2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlq"
            "IGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJj"
            "ZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZn"
            "aGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWog"
            "YWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNk"
            "ZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdo"
            "aWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBh"
            "YmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2Rl"
            "ZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hp"
            "aiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFi"
            "Y2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVm"
            "Z2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlq"
            "IGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJj"
            "ZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZn"
            "aGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWog"
            "YWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNk"
            "ZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdo"
            "aWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBh"
            "YmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2Rl"
            "ZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hp"
            "aiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFi"
            "Y2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVm"
            "Z2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlq"
            "IGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJj"
            "ZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZn"
            "aGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWog"
            "YWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNk"
            "ZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdo"
            "aWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBh"
            "YmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2Rl"
            "ZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hp"
            "aiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFi"
            "Y2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVm"
            "Z2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlq"
            "IGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJj"
            "ZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZn"
            "aGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWog"
            "YWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNk"
            "ZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdo"
            "aWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBh"
            "YmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2Rl"
            "ZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hp"
            "aiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFi"
            "Y2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVm"
            "Z2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlq"
            "IGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJj"
            "ZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZn"
            "aGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWog"
            "YWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNk"
            "ZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdo"
            "aWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBh"
            "YmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2Rl"
            "ZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hp"
            "aiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFi"
            "Y2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVm"
            "Z2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlq"
            "IGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJj"
            "ZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZn"
            "aGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWog"
            "YWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNk"
            "ZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdo"
            "aWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBh"
            "YmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2Rl"
            "ZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hp"
            "aiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFi"
            "Y2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVm"
            "Z2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlq"
            "IGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJj"
            "ZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZn"
            "aGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWog"
            "YWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNk"
            "ZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdo"
            "aWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBh"
            "YmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2Rl"
            "ZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hp"
            "aiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFi"
            "Y2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVm"
            "Z2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlq"
            "IGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJj"
            "ZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZn"
            "aGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWog"
            "YWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNk"
            "ZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdo"
            "aWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBh"
            "YmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2Rl"
            "ZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hp"
            "aiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFi"
            "Y2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVm"
            "Z2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlq"
            "IGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJj"
            "ZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZn"
            "aGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWog"
            "YWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNk"
            "ZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdo"
            "aWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBh"
            "YmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2Rl"
            "ZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hp"
            "aiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFi"
            "Y2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVm"
            "Z2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlq"
            "IGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJj"
            "ZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZn"
            "aGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWog"
            "YWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNk"
            "ZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdo"
            "aWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBh"
            "YmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2gpIFRqIEVUCmVuZHN0cmVhbQplbmRvYmoKeHJlZgowIDcKMDAwMDAwMDAwMCA2NTUzNSBm"
            "IAowMDAwMDAwMDE1IDAwMDAwIG4gCjAwMDAwMDAwNTQgMDAwMDAgbiAKMDAwMDAwMDExMyAwMDAwMCBuIAowMDAwMDAwMTYyIDAwMDAwIG4g"
            "CjAwMDAwMDAyOTAgMDAwMDAgbiAKMDAwMDAwMDM4NyAwMDAwMCBuIAp0cmFpbGVyCjw8Ci9TaXplIDcKL1Jvb3QgMyAwIFIKL0luZm8gMSAw"
            "IFIKPj4Kc3RhcnR4cmVmCjQ4OTc4CiUlRU9GCg=="
        ),
    ],
    "pdf-header-1-7": [
        (
            "JVBERi0xLjcKJeLjz9MKMSAwIG9iago8PAovUHJvZHVjZXIgKHB5cGRmKQo+PgplbmRvYmoKMiAwIG9iago8PAovVHlwZSAvUGFnZXMKL0Nv"
            "dW50IDEKL0tpZHMgWyA0IDAgUiBdCj4+CmVuZG9iagozIDAgb2JqCjw8Ci9UeXBlIC9DYXRhbG9nCi9QYWdlcyAyIDAgUgo+PgplbmRvYmoK"
            "NCAwIG9iago8PAovVHlwZSAvUGFnZQovTWVkaWFCb3ggWyAwIDAgNjEyIDc5MiBdCi9SZXNvdXJjZXMgPDwKL0ZvbnQgPDwKL0YxIDUgMCBS"
            "Cj4+Cj4+Ci9Db250ZW50cyA2IDAgUgovUGFyZW50IDIgMCBSCj4+CmVuZG9iago1IDAgb2JqCjw8Ci9UeXBlIC9Gb250Ci9TdWJ0eXBlIC9U"
            "eXBlMQovQmFzZUZvbnQgL0hlbHZldGljYQovRW5jb2RpbmcgL1dpbkFuc2lFbmNvZGluZwo+PgplbmRvYmoKNiAwIG9iago8PAovTGVuZ3Ro"
            "IDQwCj4+CnN0cmVhbQpCVCAvRjEgMTIgVGYgNzIgNzIwIFRkIChTdXJ1bSAxLjcpIFRqIEVUCmVuZHN0cmVhbQplbmRvYmoKeHJlZgowIDcK"
            "MDAwMDAwMDAwMCA2NTUzNSBmIAowMDAwMDAwMDE1IDAwMDAwIG4gCjAwMDAwMDAwNTQgMDAwMDAgbiAKMDAwMDAwMDExMyAwMDAwMCBuIAow"
            "MDAwMDAwMTYyIDAwMDAwIG4gCjAwMDAwMDAyOTAgMDAwMDAgbiAKMDAwMDAwMDM4NyAwMDAwMCBuIAp0cmFpbGVyCjw8Ci9TaXplIDcKL1Jv"
            "b3QgMyAwIFIKL0luZm8gMSAwIFIKPj4Kc3RhcnR4cmVmCjQ3NwolJUVPRgo="
        ),
    ],
    "overlapping-ranges": [
        (
            "JVBERi0xLjQKJeLjz9MKMSAwIG9iago8PAovUHJvZHVjZXIgKHB5cGRmKQo+PgplbmRvYmoKMiAwIG9iago8PAovVHlwZSAvUGFnZXMKL0Nv"
            "dW50IDIKL0tpZHMgWyA0IDAgUiA3IDAgUiBdCj4+CmVuZG9iagozIDAgb2JqCjw8Ci9UeXBlIC9DYXRhbG9nCi9QYWdlcyAyIDAgUgo+Pgpl"
            "bmRvYmoKNCAwIG9iago8PAovVHlwZSAvUGFnZQovTWVkaWFCb3ggWyAwIDAgNjEyIDc5MiBdCi9SZXNvdXJjZXMgPDwKL0ZvbnQgPDwKL0Yx"
            "IDUgMCBSCj4+Cj4+Ci9Db250ZW50cyA2IDAgUgovUGFyZW50IDIgMCBSCj4+CmVuZG9iago1IDAgb2JqCjw8Ci9UeXBlIC9Gb250Ci9TdWJ0"
            "eXBlIC9UeXBlMQovQmFzZUZvbnQgL0hlbHZldGljYQovRW5jb2RpbmcgL1dpbkFuc2lFbmNvZGluZwo+PgplbmRvYmoKNiAwIG9iago8PAov"
            "TGVuZ3RoIDQ2Cj4+CnN0cmVhbQpCVCAvRjEgMTIgVGYgNzIgNzIwIFRkIChCZWxnZSBBIHNheWZhIDEpIFRqIEVUCmVuZHN0cmVhbQplbmRv"
            "YmoKNyAwIG9iago8PAovVHlwZSAvUGFnZQovTWVkaWFCb3ggWyAwIDAgNjEyIDc5MiBdCi9SZXNvdXJjZXMgPDwKL0ZvbnQgPDwKL0YxIDUg"
            "MCBSCj4+Cj4+Ci9Db250ZW50cyA4IDAgUgovUGFyZW50IDIgMCBSCj4+CmVuZG9iago4IDAgb2JqCjw8Ci9MZW5ndGggNDYKPj4Kc3RyZWFt"
            "CkJUIC9GMSAxMiBUZiA3MiA3MjAgVGQgKEJlbGdlIEEgc2F5ZmEgMikgVGogRVQKZW5kc3RyZWFtCmVuZG9iagp4cmVmCjAgOQowMDAwMDAw"
            "MDAwIDY1NTM1IGYgCjAwMDAwMDAwMTUgMDAwMDAgbiAKMDAwMDAwMDA1NCAwMDAwMCBuIAowMDAwMDAwMTE5IDAwMDAwIG4gCjAwMDAwMDAx"
            "NjggMDAwMDAgbiAKMDAwMDAwMDI5NiAwMDAwMCBuIAowMDAwMDAwMzkzIDAwMDAwIG4gCjAwMDAwMDA0ODkgMDAwMDAgbiAKMDAwMDAwMDYx"
            "NyAwMDAwMCBuIAp0cmFpbGVyCjw8Ci9TaXplIDkKL1Jvb3QgMyAwIFIKL0luZm8gMSAwIFIKPj4Kc3RhcnR4cmVmCjcxMwolJUVPRgo="
        ),
        (
            "JVBERi0xLjQKJeLjz9MKMSAwIG9iago8PAovUHJvZHVjZXIgKHB5cGRmKQo+PgplbmRvYmoKMiAwIG9iago8PAovVHlwZSAvUGFnZXMKL0Nv"
            "dW50IDIKL0tpZHMgWyA0IDAgUiA3IDAgUiBdCj4+CmVuZG9iagozIDAgb2JqCjw8Ci9UeXBlIC9DYXRhbG9nCi9QYWdlcyAyIDAgUgo+Pgpl"
            "bmRvYmoKNCAwIG9iago8PAovVHlwZSAvUGFnZQovTWVkaWFCb3ggWyAwIDAgNjEyIDc5MiBdCi9SZXNvdXJjZXMgPDwKL0ZvbnQgPDwKL0Yx"
            "IDUgMCBSCj4+Cj4+Ci9Db250ZW50cyA2IDAgUgovUGFyZW50IDIgMCBSCj4+CmVuZG9iago1IDAgb2JqCjw8Ci9UeXBlIC9Gb250Ci9TdWJ0"
            "eXBlIC9UeXBlMQovQmFzZUZvbnQgL0hlbHZldGljYQovRW5jb2RpbmcgL1dpbkFuc2lFbmNvZGluZwo+PgplbmRvYmoKNiAwIG9iago8PAov"
            "TGVuZ3RoIDQ2Cj4+CnN0cmVhbQpCVCAvRjEgMTIgVGYgNzIgNzIwIFRkIChCZWxnZSBBIHNheWZhIDIpIFRqIEVUCmVuZHN0cmVhbQplbmRv"
            "YmoKNyAwIG9iago8PAovVHlwZSAvUGFnZQovTWVkaWFCb3ggWyAwIDAgNjEyIDc5MiBdCi9SZXNvdXJjZXMgPDwKL0ZvbnQgPDwKL0YxIDUg"
            "MCBSCj4+Cj4+Ci9Db250ZW50cyA4IDAgUgovUGFyZW50IDIgMCBSCj4+CmVuZG9iago4IDAgb2JqCjw8Ci9MZW5ndGggNDYKPj4Kc3RyZWFt"
            "CkJUIC9GMSAxMiBUZiA3MiA3MjAgVGQgKEJlbGdlIEEgc2F5ZmEgMykgVGogRVQKZW5kc3RyZWFtCmVuZG9iagp4cmVmCjAgOQowMDAwMDAw"
            "MDAwIDY1NTM1IGYgCjAwMDAwMDAwMTUgMDAwMDAgbiAKMDAwMDAwMDA1NCAwMDAwMCBuIAowMDAwMDAwMTE5IDAwMDAwIG4gCjAwMDAwMDAx"
            "NjggMDAwMDAgbiAKMDAwMDAwMDI5NiAwMDAwMCBuIAowMDAwMDAwMzkzIDAwMDAwIG4gCjAwMDAwMDA0ODkgMDAwMDAgbiAKMDAwMDAwMDYx"
            "NyAwMDAwMCBuIAp0cmFpbGVyCjw8Ci9TaXplIDkKL1Jvb3QgMyAwIFIKL0luZm8gMSAwIFIKPj4Kc3RhcnR4cmVmCjcxMwolJUVPRgo="
        ),
        (
            "JVBERi0xLjQKJeLjz9MKMSAwIG9iago8PAovUHJvZHVjZXIgKHB5cGRmKQo+PgplbmRvYmoKMiAwIG9iago8PAovVHlwZSAvUGFnZXMKL0Nv"
            "dW50IDIKL0tpZHMgWyA0IDAgUiA3IDAgUiBdCj4+CmVuZG9iagozIDAgb2JqCjw8Ci9UeXBlIC9DYXRhbG9nCi9QYWdlcyAyIDAgUgo+Pgpl"
            "bmRvYmoKNCAwIG9iago8PAovVHlwZSAvUGFnZQovTWVkaWFCb3ggWyAwIDAgNjEyIDc5MiBdCi9SZXNvdXJjZXMgPDwKL0ZvbnQgPDwKL0Yx"
            "IDUgMCBSCj4+Cj4+Ci9Db250ZW50cyA2IDAgUgovUGFyZW50IDIgMCBSCj4+CmVuZG9iago1IDAgb2JqCjw8Ci9UeXBlIC9Gb250Ci9TdWJ0"
            "eXBlIC9UeXBlMQovQmFzZUZvbnQgL0hlbHZldGljYQovRW5jb2RpbmcgL1dpbkFuc2lFbmNvZGluZwo+PgplbmRvYmoKNiAwIG9iago8PAov"
            "TGVuZ3RoIDQ2Cj4+CnN0cmVhbQpCVCAvRjEgMTIgVGYgNzIgNzIwIFRkIChCZWxnZSBBIHNheWZhIDEpIFRqIEVUCmVuZHN0cmVhbQplbmRv"
            "YmoKNyAwIG9iago8PAovVHlwZSAvUGFnZQovTWVkaWFCb3ggWyAwIDAgNjEyIDc5MiBdCi9SZXNvdXJjZXMgPDwKL0ZvbnQgPDwKL0YxIDUg"
            "MCBSCj4+Cj4+Ci9Db250ZW50cyA4IDAgUgovUGFyZW50IDIgMCBSCj4+CmVuZG9iago4IDAgb2JqCjw8Ci9MZW5ndGggNDYKPj4Kc3RyZWFt"
            "CkJUIC9GMSAxMiBUZiA3MiA3MjAgVGQgKEJlbGdlIEEgc2F5ZmEgMikgVGogRVQKZW5kc3RyZWFtCmVuZG9iagp4cmVmCjAgOQowMDAwMDAw"
            "MDAwIDY1NTM1IGYgCjAwMDAwMDAwMTUgMDAwMDAgbiAKMDAwMDAwMDA1NCAwMDAwMCBuIAowMDAwMDAwMTE5IDAwMDAwIG4gCjAwMDAwMDAx"
            "NjggMDAwMDAgbiAKMDAwMDAwMDI5NiAwMDAwMCBuIAowMDAwMDAwMzkzIDAwMDAwIG4gCjAwMDAwMDA0ODkgMDAwMDAgbiAKMDAwMDAwMDYx"
            "NyAwMDAwMCBuIAp0cmFpbGVyCjw8Ci9TaXplIDkKL1Jvb3QgMyAwIFIKL0luZm8gMSAwIFIKPj4Kc3RhcnR4cmVmCjcxMwolJUVPRgo="
        ),
    ],
    "reverse-order": [
        (
            "JVBERi0xLjQKJeLjz9MKMSAwIG9iago8PAovUHJvZHVjZXIgKHB5cGRmKQo+PgplbmRvYmoKMiAwIG9iago8PAovVHlwZSAvUGFnZXMKL0Nv"
            "dW50IDEKL0tpZHMgWyA0IDAgUiBdCj4+CmVuZG9iagozIDAgb2JqCjw8Ci9UeXBlIC9DYXRhbG9nCi9QYWdlcyAyIDAgUgo+PgplbmRvYmoK"
            "NCAwIG9iago8PAovVHlwZSAvUGFnZQovTWVkaWFCb3ggWyAwIDAgNjEyIDc5MiBdCi9SZXNvdXJjZXMgPDwKL0ZvbnQgPDwKL0YxIDUgMCBS"
            "Cj4+Cj4+Ci9Db250ZW50cyA2IDAgUgovUGFyZW50IDIgMCBSCj4+CmVuZG9iago1IDAgb2JqCjw8Ci9UeXBlIC9Gb250Ci9TdWJ0eXBlIC9U"
            "eXBlMQovQmFzZUZvbnQgL0hlbHZldGljYQovRW5jb2RpbmcgL1dpbkFuc2lFbmNvZGluZwo+PgplbmRvYmoKNiAwIG9iago8PAovTGVuZ3Ro"
            "IDQ2Cj4+CnN0cmVhbQpCVCAvRjEgMTIgVGYgNzIgNzIwIFRkIChCZWxnZSBBIHNheWZhIDMpIFRqIEVUCmVuZHN0cmVhbQplbmRvYmoKeHJl"
            "ZgowIDcKMDAwMDAwMDAwMCA2NTUzNSBmIAowMDAwMDAwMDE1IDAwMDAwIG4gCjAwMDAwMDAwNTQgMDAwMDAgbiAKMDAwMDAwMDExMyAwMDAw"
            "MCBuIAowMDAwMDAwMTYyIDAwMDAwIG4gCjAwMDAwMDAyOTAgMDAwMDAgbiAKMDAwMDAwMDM4NyAwMDAwMCBuIAp0cmFpbGVyCjw8Ci9TaXpl"
            "IDcKL1Jvb3QgMyAwIFIKL0luZm8gMSAwIFIKPj4Kc3RhcnR4cmVmCjQ4MwolJUVPRgo="
        ),
        (
            "JVBERi0xLjQKJeLjz9MKMSAwIG9iago8PAovUHJvZHVjZXIgKHB5cGRmKQo+PgplbmRvYmoKMiAwIG9iago8PAovVHlwZSAvUGFnZXMKL0Nv"
            "dW50IDIKL0tpZHMgWyA0IDAgUiA3IDAgUiBdCj4+CmVuZG9iagozIDAgb2JqCjw8Ci9UeXBlIC9DYXRhbG9nCi9QYWdlcyAyIDAgUgo+Pgpl"
            "bmRvYmoKNCAwIG9iago8PAovVHlwZSAvUGFnZQovTWVkaWFCb3ggWyAwIDAgNjEyIDc5MiBdCi9SZXNvdXJjZXMgPDwKL0ZvbnQgPDwKL0Yx"
            "IDUgMCBSCj4+Cj4+Ci9Db250ZW50cyA2IDAgUgovUGFyZW50IDIgMCBSCj4+CmVuZG9iago1IDAgb2JqCjw8Ci9UeXBlIC9Gb250Ci9TdWJ0"
            "eXBlIC9UeXBlMQovQmFzZUZvbnQgL0hlbHZldGljYQovRW5jb2RpbmcgL1dpbkFuc2lFbmNvZGluZwo+PgplbmRvYmoKNiAwIG9iago8PAov"
            "TGVuZ3RoIDQ2Cj4+CnN0cmVhbQpCVCAvRjEgMTIgVGYgNzIgNzIwIFRkIChCZWxnZSBBIHNheWZhIDEpIFRqIEVUCmVuZHN0cmVhbQplbmRv"
            "YmoKNyAwIG9iago8PAovVHlwZSAvUGFnZQovTWVkaWFCb3ggWyAwIDAgNjEyIDc5MiBdCi9SZXNvdXJjZXMgPDwKL0ZvbnQgPDwKL0YxIDUg"
            "MCBSCj4+Cj4+Ci9Db250ZW50cyA4IDAgUgovUGFyZW50IDIgMCBSCj4+CmVuZG9iago4IDAgb2JqCjw8Ci9MZW5ndGggNDYKPj4Kc3RyZWFt"
            "CkJUIC9GMSAxMiBUZiA3MiA3MjAgVGQgKEJlbGdlIEEgc2F5ZmEgMikgVGogRVQKZW5kc3RyZWFtCmVuZG9iagp4cmVmCjAgOQowMDAwMDAw"
            "MDAwIDY1NTM1IGYgCjAwMDAwMDAwMTUgMDAwMDAgbiAKMDAwMDAwMDA1NCAwMDAwMCBuIAowMDAwMDAwMTE5IDAwMDAwIG4gCjAwMDAwMDAx"
            "NjggMDAwMDAgbiAKMDAwMDAwMDI5NiAwMDAwMCBuIAowMDAwMDAwMzkzIDAwMDAwIG4gCjAwMDAwMDA0ODkgMDAwMDAgbiAKMDAwMDAwMDYx"
            "NyAwMDAwMCBuIAp0cmFpbGVyCjw8Ci9TaXplIDkKL1Jvb3QgMyAwIFIKL0luZm8gMSAwIFIKPj4Kc3RhcnR4cmVmCjcxMwolJUVPRgo="
        ),
    ],
    "existing-rotate": [
        (
            "JVBERi0xLjQKJeLjz9MKMSAwIG9iago8PAovUHJvZHVjZXIgKHB5cGRmKQo+PgplbmRvYmoKMiAwIG9iago8PAovVHlwZSAvUGFnZXMKL0Nv"
            "dW50IDIKL0tpZHMgWyA0IDAgUiA3IDAgUiBdCj4+CmVuZG9iagozIDAgb2JqCjw8Ci9UeXBlIC9DYXRhbG9nCi9QYWdlcyAyIDAgUgo+Pgpl"
            "bmRvYmoKNCAwIG9iago8PAovVHlwZSAvUGFnZQovTWVkaWFCb3ggWyAwIDAgNjEyIDc5MiBdCi9Sb3RhdGUgOTAKL1Jlc291cmNlcyA8PAov"
            "Rm9udCA8PAovRjEgNSAwIFIKPj4KPj4KL0NvbnRlbnRzIDYgMCBSCi9QYXJlbnQgMiAwIFIKPj4KZW5kb2JqCjUgMCBvYmoKPDwKL1R5cGUg"
            "L0ZvbnQKL1N1YnR5cGUgL1R5cGUxCi9CYXNlRm9udCAvSGVsdmV0aWNhCi9FbmNvZGluZyAvV2luQW5zaUVuY29kaW5nCj4+CmVuZG9iago2"
            "IDAgb2JqCjw8Ci9MZW5ndGggMzkKPj4Kc3RyZWFtCkJUIC9GMSAxMiBUZiA3MiA3MjAgVGQgKERvbmR1IDkwKSBUaiBFVAplbmRzdHJlYW0K"
            "ZW5kb2JqCjcgMCBvYmoKPDwKL1R5cGUgL1BhZ2UKL01lZGlhQm94IFsgMCAwIDYxMiA3OTIgXQovUm90YXRlIDI3MAovUmVzb3VyY2VzIDw8"
            "Ci9Gb250IDw8Ci9GMSA1IDAgUgo+Pgo+PgovQ29udGVudHMgOCAwIFIKL1BhcmVudCAyIDAgUgo+PgplbmRvYmoKOCAwIG9iago8PAovTGVu"
            "Z3RoIDQwCj4+CnN0cmVhbQpCVCAvRjEgMTIgVGYgNzIgNzIwIFRkIChEb25kdSAyNzApIFRqIEVUCmVuZHN0cmVhbQplbmRvYmoKeHJlZgow"
            "IDkKMDAwMDAwMDAwMCA2NTUzNSBmIAowMDAwMDAwMDE1IDAwMDAwIG4gCjAwMDAwMDAwNTQgMDAwMDAgbiAKMDAwMDAwMDExOSAwMDAwMCBu"
            "IAowMDAwMDAwMTY4IDAwMDAwIG4gCjAwMDAwMDAzMDcgMDAwMDAgbiAKMDAwMDAwMDQwNCAwMDAwMCBuIAowMDAwMDAwNDkzIDAwMDAwIG4g"
            "CjAwMDAwMDA2MzMgMDAwMDAgbiAKdHJhaWxlcgo8PAovU2l6ZSA5Ci9Sb290IDMgMCBSCi9JbmZvIDEgMCBSCj4+CnN0YXJ0eHJlZgo3MjMK"
            "JSVFT0YK"
        ),
        (
            "JVBERi0xLjQKJeLjz9MKMSAwIG9iago8PAovUHJvZHVjZXIgKHB5cGRmKQo+PgplbmRvYmoKMiAwIG9iago8PAovVHlwZSAvUGFnZXMKL0Nv"
            "dW50IDEKL0tpZHMgWyA0IDAgUiBdCj4+CmVuZG9iagozIDAgb2JqCjw8Ci9UeXBlIC9DYXRhbG9nCi9QYWdlcyAyIDAgUgo+PgplbmRvYmoK"
            "NCAwIG9iago8PAovVHlwZSAvUGFnZQovTWVkaWFCb3ggWyAwIDAgNjEyIDc5MiBdCi9Sb3RhdGUgLTkwCi9SZXNvdXJjZXMgPDwKL0ZvbnQg"
            "PDwKL0YxIDUgMCBSCj4+Cj4+Ci9Db250ZW50cyA2IDAgUgovUGFyZW50IDIgMCBSCj4+CmVuZG9iago1IDAgb2JqCjw8Ci9UeXBlIC9Gb250"
            "Ci9TdWJ0eXBlIC9UeXBlMQovQmFzZUZvbnQgL0hlbHZldGljYQovRW5jb2RpbmcgL1dpbkFuc2lFbmNvZGluZwo+PgplbmRvYmoKNiAwIG9i"
            "ago8PAovTGVuZ3RoIDQwCj4+CnN0cmVhbQpCVCAvRjEgMTIgVGYgNzIgNzIwIFRkIChEb25kdSAtOTApIFRqIEVUCmVuZHN0cmVhbQplbmRv"
            "YmoKeHJlZgowIDcKMDAwMDAwMDAwMCA2NTUzNSBmIAowMDAwMDAwMDE1IDAwMDAwIG4gCjAwMDAwMDAwNTQgMDAwMDAgbiAKMDAwMDAwMDEx"
            "MyAwMDAwMCBuIAowMDAwMDAwMTYyIDAwMDAwIG4gCjAwMDAwMDAzMDIgMDAwMDAgbiAKMDAwMDAwMDM5OSAwMDAwMCBuIAp0cmFpbGVyCjw8"
            "Ci9TaXplIDcKL1Jvb3QgMyAwIFIKL0luZm8gMSAwIFIKPj4Kc3RhcnR4cmVmCjQ4OQolJUVPRgo="
        ),
    ],
    "empty-page": [
        (
            "JVBERi0xLjQKJeLjz9MKMSAwIG9iago8PAovUHJvZHVjZXIgKHB5cGRmKQo+PgplbmRvYmoKMiAwIG9iago8PAovVHlwZSAvUGFnZXMKL0Nv"
            "dW50IDEKL0tpZHMgWyA0IDAgUiBdCj4+CmVuZG9iagozIDAgb2JqCjw8Ci9UeXBlIC9DYXRhbG9nCi9QYWdlcyAyIDAgUgo+PgplbmRvYmoK"
            "NCAwIG9iago8PAovVHlwZSAvUGFnZQovTWVkaWFCb3ggWyAwIDAgNjEyIDc5MiBdCi9SZXNvdXJjZXMgPDwKL0ZvbnQgPDwKL0YxIDUgMCBS"
            "Cj4+Cj4+Ci9QYXJlbnQgMiAwIFIKPj4KZW5kb2JqCjUgMCBvYmoKPDwKL1R5cGUgL0ZvbnQKL1N1YnR5cGUgL1R5cGUxCi9CYXNlRm9udCAv"
            "SGVsdmV0aWNhCi9FbmNvZGluZyAvV2luQW5zaUVuY29kaW5nCj4+CmVuZG9iagp4cmVmCjAgNgowMDAwMDAwMDAwIDY1NTM1IGYgCjAwMDAw"
            "MDAwMTUgMDAwMDAgbiAKMDAwMDAwMDA1NCAwMDAwMCBuIAowMDAwMDAwMTEzIDAwMDAwIG4gCjAwMDAwMDAxNjIgMDAwMDAgbiAKMDAwMDAw"
            "MDI3NCAwMDAwMCBuIAp0cmFpbGVyCjw8Ci9TaXplIDYKL1Jvb3QgMyAwIFIKL0luZm8gMSAwIFIKPj4Kc3RhcnR4cmVmCjM3MQolJUVPRgo="
        ),
        (
            "JVBERi0xLjQKJeLjz9MKMSAwIG9iago8PAovUHJvZHVjZXIgKHB5cGRmKQo+PgplbmRvYmoKMiAwIG9iago8PAovVHlwZSAvUGFnZXMKL0Nv"
            "dW50IDIKL0tpZHMgWyA0IDAgUiA2IDAgUiBdCj4+CmVuZG9iagozIDAgb2JqCjw8Ci9UeXBlIC9DYXRhbG9nCi9QYWdlcyAyIDAgUgo+Pgpl"
            "bmRvYmoKNCAwIG9iago8PAovVHlwZSAvUGFnZQovTWVkaWFCb3ggWyAwIDAgNjEyIDc5MiBdCi9SZXNvdXJjZXMgPDwKL0ZvbnQgPDwKL0Yx"
            "IDUgMCBSCj4+Cj4+Ci9QYXJlbnQgMiAwIFIKPj4KZW5kb2JqCjUgMCBvYmoKPDwKL1R5cGUgL0ZvbnQKL1N1YnR5cGUgL1R5cGUxCi9CYXNl"
            "Rm9udCAvSGVsdmV0aWNhCi9FbmNvZGluZyAvV2luQW5zaUVuY29kaW5nCj4+CmVuZG9iago2IDAgb2JqCjw8Ci9UeXBlIC9QYWdlCi9NZWRp"
            "YUJveCBbIDAgMCA2MTIgNzkyIF0KL1Jlc291cmNlcyA8PAovRm9udCA8PAovRjEgNSAwIFIKPj4KPj4KL0NvbnRlbnRzIDcgMCBSCi9QYXJl"
            "bnQgMiAwIFIKPj4KZW5kb2JqCjcgMCBvYmoKPDwKL0xlbmd0aCA0Mwo+PgpzdHJlYW0KQlQgL0YxIDEyIFRmIDcyIDcyMCBUZCAoSWtpbmNp"
            "IHNheWZhKSBUaiBFVAplbmRzdHJlYW0KZW5kb2JqCnhyZWYKMCA4CjAwMDAwMDAwMDAgNjU1MzUgZiAKMDAwMDAwMDAxNSAwMDAwMCBuIAow"
            "MDAwMDAwMDU0IDAwMDAwIG4gCjAwMDAwMDAxMTkgMDAwMDAgbiAKMDAwMDAwMDE2OCAwMDAwMCBuIAowMDAwMDAwMjgwIDAwMDAwIG4gCjAw"
            "MDAwMDAzNzcgMDAwMDAgbiAKMDAwMDAwMDUwNSAwMDAwMCBuIAp0cmFpbGVyCjw8Ci9TaXplIDgKL1Jvb3QgMyAwIFIKL0luZm8gMSAwIFIK"
            "Pj4Kc3RhcnR4cmVmCjU5OAolJUVPRgo="
        ),
    ],
    "nested-page-tree": [
        (
            "JVBERi0xLjQKJeLjz9MKMSAwIG9iago8PAovUHJvZHVjZXIgKHB5cGRmKQo+PgplbmRvYmoKMiAwIG9iago8PAovVHlwZSAvUGFnZXMKL0Nv"
            "dW50IDIKL0tpZHMgWyA0IDAgUiA3IDAgUiBdCj4+CmVuZG9iagozIDAgb2JqCjw8Ci9UeXBlIC9DYXRhbG9nCi9QYWdlcyAyIDAgUgo+Pgpl"
            "bmRvYmoKNCAwIG9iago8PAovVHlwZSAvUGFnZQovUmVzb3VyY2VzIDw8Ci9Gb250IDw8Ci9GMSA1IDAgUgo+Pgo+PgovQ29udGVudHMgNiAw"
            "IFIKL01lZGlhQm94IFsgMCAwIDYxMiA3OTIgXQovUGFyZW50IDIgMCBSCj4+CmVuZG9iago1IDAgb2JqCjw8Ci9UeXBlIC9Gb250Ci9TdWJ0"
            "eXBlIC9UeXBlMQovQmFzZUZvbnQgL0hlbHZldGljYQovRW5jb2RpbmcgL1dpbkFuc2lFbmNvZGluZwo+PgplbmRvYmoKNiAwIG9iago8PAov"
            "TGVuZ3RoIDM3Cj4+CnN0cmVhbQpCVCAvRjEgMTIgVGYgNzIgNzIwIFRkIChJa2luY2kpIFRqIEVUCmVuZHN0cmVhbQplbmRvYmoKNyAwIG9i"
            "ago8PAovVHlwZSAvUGFnZQovUmVzb3VyY2VzIDw8Ci9Gb250IDw8Ci9GMSA1IDAgUgo+Pgo+PgovQ29udGVudHMgOCAwIFIKL01lZGlhQm94"
            "IFsgMCAwIDYxMiA3OTIgXQovUGFyZW50IDIgMCBSCj4+CmVuZG9iago4IDAgb2JqCjw8Ci9MZW5ndGggMzcKPj4Kc3RyZWFtCkJUIC9GMSAx"
            "MiBUZiA3MiA3MjAgVGQgKFVjdW5jdSkgVGogRVQKZW5kc3RyZWFtCmVuZG9iagp4cmVmCjAgOQowMDAwMDAwMDAwIDY1NTM1IGYgCjAwMDAw"
            "MDAwMTUgMDAwMDAgbiAKMDAwMDAwMDA1NCAwMDAwMCBuIAowMDAwMDAwMTE5IDAwMDAwIG4gCjAwMDAwMDAxNjggMDAwMDAgbiAKMDAwMDAw"
            "MDI5NiAwMDAwMCBuIAowMDAwMDAwMzkzIDAwMDAwIG4gCjAwMDAwMDA0ODAgMDAwMDAgbiAKMDAwMDAwMDYwOCAwMDAwMCBuIAp0cmFpbGVy"
            "Cjw8Ci9TaXplIDkKL1Jvb3QgMyAwIFIKL0luZm8gMSAwIFIKPj4Kc3RhcnR4cmVmCjY5NQolJUVPRgo="
        ),
        (
            "JVBERi0xLjQKJeLjz9MKMSAwIG9iago8PAovUHJvZHVjZXIgKHB5cGRmKQo+PgplbmRvYmoKMiAwIG9iago8PAovVHlwZSAvUGFnZXMKL0Nv"
            "dW50IDEKL0tpZHMgWyA0IDAgUiBdCj4+CmVuZG9iagozIDAgb2JqCjw8Ci9UeXBlIC9DYXRhbG9nCi9QYWdlcyAyIDAgUgo+PgplbmRvYmoK"
            "NCAwIG9iago8PAovVHlwZSAvUGFnZQovUmVzb3VyY2VzIDw8Ci9Gb250IDw8Ci9GMSA1IDAgUgo+Pgo+PgovQ29udGVudHMgNiAwIFIKL01l"
            "ZGlhQm94IFsgMCAwIDYxMiA3OTIgXQovUGFyZW50IDIgMCBSCj4+CmVuZG9iago1IDAgb2JqCjw8Ci9UeXBlIC9Gb250Ci9TdWJ0eXBlIC9U"
            "eXBlMQovQmFzZUZvbnQgL0hlbHZldGljYQovRW5jb2RpbmcgL1dpbkFuc2lFbmNvZGluZwo+PgplbmRvYmoKNiAwIG9iago8PAovTGVuZ3Ro"
            "IDM4Cj4+CnN0cmVhbQpCVCAvRjEgMTIgVGYgNzIgNzIwIFRkIChCaXJpbmNpKSBUaiBFVAplbmRzdHJlYW0KZW5kb2JqCnhyZWYKMCA3CjAw"
            "MDAwMDAwMDAgNjU1MzUgZiAKMDAwMDAwMDAxNSAwMDAwMCBuIAowMDAwMDAwMDU0IDAwMDAwIG4gCjAwMDAwMDAxMTMgMDAwMDAgbiAKMDAw"
            "MDAwMDE2MiAwMDAwMCBuIAowMDAwMDAwMjkwIDAwMDAwIG4gCjAwMDAwMDAzODcgMDAwMDAgbiAKdHJhaWxlcgo8PAovU2l6ZSA3Ci9Sb290"
            "IDMgMCBSCi9JbmZvIDEgMCBSCj4+CnN0YXJ0eHJlZgo0NzUKJSVFT0YK"
        ),
    ],
    "object-stream": [
        (
            "JVBERi0xLjUKJeLjz9MKMSAwIG9iago8PAovUHJvZHVjZXIgKHB5cGRmKQo+PgplbmRvYmoKMiAwIG9iago8PAovVHlwZSAvUGFnZXMKL0Nv"
            "dW50IDIKL0tpZHMgWyA0IDAgUiA2IDAgUiBdCj4+CmVuZG9iagozIDAgb2JqCjw8Ci9UeXBlIC9DYXRhbG9nCi9QYWdlcyAyIDAgUgo+Pgpl"
            "bmRvYmoKNCAwIG9iago8PAovVHlwZSAvUGFnZQovUmVzb3VyY2VzIDw8Ci9Gb250IDw8Ci9GMSA1IDAgUgo+Pgo+PgovTWVkaWFCb3ggWyAw"
            "IDAgNjEyIDc5MiBdCi9QYXJlbnQgMiAwIFIKPj4KZW5kb2JqCjUgMCBvYmoKPDwKL1R5cGUgL0ZvbnQKL1N1YnR5cGUgL1R5cGUxCi9CYXNl"
            "Rm9udCAvSGVsdmV0aWNhCi9FbmNvZGluZyAvV2luQW5zaUVuY29kaW5nCj4+CmVuZG9iago2IDAgb2JqCjw8Ci9UeXBlIC9QYWdlCi9SZXNv"
            "dXJjZXMgPDwKL0ZvbnQgPDwKL0YxIDUgMCBSCj4+Cj4+Ci9NZWRpYUJveCBbIDAgMCA2MTIgNzkyIF0KL1BhcmVudCAyIDAgUgo+PgplbmRv"
            "YmoKeHJlZgowIDcKMDAwMDAwMDAwMCA2NTUzNSBmIAowMDAwMDAwMDE1IDAwMDAwIG4gCjAwMDAwMDAwNTQgMDAwMDAgbiAKMDAwMDAwMDEx"
            "OSAwMDAwMCBuIAowMDAwMDAwMTY4IDAwMDAwIG4gCjAwMDAwMDAyODAgMDAwMDAgbiAKMDAwMDAwMDM3NyAwMDAwMCBuIAp0cmFpbGVyCjw8"
            "Ci9TaXplIDcKL1Jvb3QgMyAwIFIKL0luZm8gMSAwIFIKPj4Kc3RhcnR4cmVmCjQ4OQolJUVPRgo="
        ),
        (
            "JVBERi0xLjUKJeLjz9MKMSAwIG9iago8PAovUHJvZHVjZXIgKHB5cGRmKQo+PgplbmRvYmoKMiAwIG9iago8PAovVHlwZSAvUGFnZXMKL0Nv"
            "dW50IDEKL0tpZHMgWyA0IDAgUiBdCj4+CmVuZG9iagozIDAgb2JqCjw8Ci9UeXBlIC9DYXRhbG9nCi9QYWdlcyAyIDAgUgo+PgplbmRvYmoK"
            "NCAwIG9iago8PAovVHlwZSAvUGFnZQovUmVzb3VyY2VzIDw8Ci9Gb250IDw8Ci9GMSA1IDAgUgo+Pgo+PgovTWVkaWFCb3ggWyAwIDAgNjEy"
            "IDc5MiBdCi9QYXJlbnQgMiAwIFIKPj4KZW5kb2JqCjUgMCBvYmoKPDwKL1R5cGUgL0ZvbnQKL1N1YnR5cGUgL1R5cGUxCi9CYXNlRm9udCAv"
            "SGVsdmV0aWNhCi9FbmNvZGluZyAvV2luQW5zaUVuY29kaW5nCj4+CmVuZG9iagp4cmVmCjAgNgowMDAwMDAwMDAwIDY1NTM1IGYgCjAwMDAw"
            "MDAwMTUgMDAwMDAgbiAKMDAwMDAwMDA1NCAwMDAwMCBuIAowMDAwMDAwMTEzIDAwMDAwIG4gCjAwMDAwMDAxNjIgMDAwMDAgbiAKMDAwMDAw"
            "MDI3NCAwMDAwMCBuIAp0cmFpbGVyCjw8Ci9TaXplIDYKL1Jvb3QgMyAwIFIKL0luZm8gMSAwIFIKPj4Kc3RhcnR4cmVmCjM3MQolJUVPRgo="
        ),
    ],
    "page-without-type-unselected": [
        (
            "JVBERi0xLjQKJeLjz9MKMSAwIG9iago8PAovUHJvZHVjZXIgKHB5cGRmKQo+PgplbmRvYmoKMiAwIG9iago8PAovVHlwZSAvUGFnZXMKL0Nv"
            "dW50IDEKL0tpZHMgWyA0IDAgUiBdCj4+CmVuZG9iagozIDAgb2JqCjw8Ci9UeXBlIC9DYXRhbG9nCi9QYWdlcyAyIDAgUgo+PgplbmRvYmoK"
            "NCAwIG9iago8PAovVHlwZSAvUGFnZQovTWVkaWFCb3ggWyAwIDAgNjEyIDc5MiBdCi9SZXNvdXJjZXMgPDwKL0ZvbnQgPDwKL0YxIDUgMCBS"
            "Cj4+Cj4+Ci9Db250ZW50cyA2IDAgUgovUGFyZW50IDIgMCBSCj4+CmVuZG9iago1IDAgb2JqCjw8Ci9UeXBlIC9Gb250Ci9TdWJ0eXBlIC9U"
            "eXBlMQovQmFzZUZvbnQgL0hlbHZldGljYQovRW5jb2RpbmcgL1dpbkFuc2lFbmNvZGluZwo+PgplbmRvYmoKNiAwIG9iago8PAovTGVuZ3Ro"
            "IDUwCj4+CnN0cmVhbQpCVCAvRjEgMTIgVGYgNzIgNzIwIFRkIChUaXBsaSBiaXJpbmNpIHNheWZhKSBUaiBFVAplbmRzdHJlYW0KZW5kb2Jq"
            "CnhyZWYKMCA3CjAwMDAwMDAwMDAgNjU1MzUgZiAKMDAwMDAwMDAxNSAwMDAwMCBuIAowMDAwMDAwMDU0IDAwMDAwIG4gCjAwMDAwMDAxMTMg"
            "MDAwMDAgbiAKMDAwMDAwMDE2MiAwMDAwMCBuIAowMDAwMDAwMjkwIDAwMDAwIG4gCjAwMDAwMDAzODcgMDAwMDAgbiAKdHJhaWxlcgo8PAov"
            "U2l6ZSA3Ci9Sb290IDMgMCBSCi9JbmZvIDEgMCBSCj4+CnN0YXJ0eHJlZgo0ODcKJSVFT0YK"
        ),
    ],
}


def _md():
    satirlar = [
        "# Önceden belirlenmiş beklenen sonuçlar", "",
        "Doğrulama yöntemi: kaynak kıyası (usta kararı, 2026-12-19). Girdi PDF'leri test tanımında elle kuruldu "
        "(başlık `%PDF-1.4\\n%` E2 E3 CF D3 `\\n`, 1 katalog, 2 sayfalar, 3 Helvetica WinAnsiEncoding, sonra sayfalar "
        "ve içerik akışları; xref ofsetleri yazılırken sayıldı; 3 sayfalık bir belge PDF 1.5 nesne akışı ve çapraz "
        "başvuru akışıyla). Her başarı vektörünün beklenen PDF'leri "
        "[references/upstream-oracle.py](upstream-oracle.py) betiğinin pypdf 6.17.0 (commit "
        "c76eed7bdd6c6a6f05dbcfea147bd41d6d21e598) ile ayrı süreçte (`python -I`) çalıştırılmasıyla, beceri "
        "koşusundan önce alındı. Betik sözleşmedeki adımları birebir izler; beceri koduna bakmaz.", "",
        ORACLE_ADIMLARI, "",
        "Varsayımlar: çıktı baytlarının ayrıntısı (nesne numaraları, `/Producer (pypdf)` bilgi sözlüğü, devralınan "
        "özniteliklerin sayfaya yazılması) pypdf'in `PdfWriter` kuralıdır; sözleşme bunları pypdf'e bırakır.", ""]
    for kimlik, (_c, _k, girdi, aciklama) in BASARI.items():
        pdf = _b64_coz(girdi["pdf_base64"])
        ciktilar = [_b64_coz(m) for m in BEKLENEN_PDFLER[kimlik]]
        ozet = "; ".join(f"{i + 1}. `{a}–{s}` {len(c)} bayt `{hashlib.sha256(c).hexdigest()}`"
                         for i, ((a, s), c) in enumerate(zip(girdi["ranges"], ciktilar)))
        satirlar += [f"## {kimlik}", "", f"Girdi: {aciklama}", "",
                     f"PDF {len(pdf)} bayt, SHA-256 `{hashlib.sha256(pdf).hexdigest()}`; `ranges` "
                     f"{len(girdi['ranges'])} öğe; girdi JSON'u {len(json.dumps(girdi, separators=(',', ':')))} "
                     "bayt.", "",
                     f"Oracle çağrısı: `PdfReader(strict=False)`, {len(girdi['ranges'])} ayrı `PdfWriter`, "
                     f"`add_page`, `write`. Beklenen {len(ciktilar)} PDF (bayt, SHA-256): {ozet}.", ""]
    satirlar += [
        "## Geçersizler", "",
        "`ranges` boş, 101 öğe ya da eksik; aralık tek öğeli, üç öğeli; öğe `\"1\"`; ilk > son; son = N+1; ilk = 0; "
        "geçerli aralıklar arasında tek bozuk aralık; şifreli belge (RC4 40 bit, kullanıcı parolası boş); PDF olmayan "
        "metin; 0 sayfalı belge; aralığa giren `/Type` anahtarsız sayfa (pypdf `add_page` hatası); kanonik olmayan "
        "Base64; fazla alan → INVALID_INPUT, çıkış 2.", ""]
    return "\n".join(satirlar)


BEKLENEN_MD = _md()


def _gec(kimlik, girdi, covers=None):
    return {"id": kimlik, "case": "invalid", "covers": covers or [], "oracle": "sozlesme", "input": girdi}


B_A = _b64(P_A)
M_B64 = _b64(_belge([(L, b"", _metin(b"Base64"))]))
assert M_B64.endswith("=") and "+" in M_B64

VEKTORLER = [
    {"id": k, "case": c, "covers": cov, "oracle": f"upstream:{k}", "input": girdi,
     "expected": {"pdfs": BEKLENEN_PDFLER[k]}}
    for k, (c, cov, girdi, _a) in BASARI.items()
] + [
    _gec("ranges-empty", _g(P_A, []), ["ranges-length"]),
    _gec("ranges-length-101", _g(P_ON, YUZ + [[1, 1]]), ["ranges-length"]),
    _gec("first-greater-than-last", _g(P_A, [[3, 2]]), ["page-bounds"]),
    _gec("last-beyond-page-count", _g(P_A, [[1, 4]]), ["page-bounds"]),
    _gec("first-zero", _g(P_A, [[0, 1]]), ["page-bounds"]),
    _gec("one-bad-range-among-good", _g(P_A, [[1, 1], [2, 3], [3, 4]]), ["page-bounds"]),
    _gec("range-single-item", _g(P_A, [[1]])),
    _gec("range-three-items", _g(P_A, [[1, 2, 3]])),
    _gec("range-string", _g(P_A, [["1", "2"]])),
    _gec("missing-ranges", {"pdf_base64": B_A}),
    _gec("extra-field", {"pdf_base64": B_A, "ranges": [[1, 1]], "prefix": "parca"}),
    _gec("encrypted-empty-user-password", _g(P_SIFRELI_BOS, [[1, 1]]), ["encrypted"]),
    _gec("not-pdf", _g(b"Merhaba\n", [[1, 1]]), ["pdf-header"]),
    _gec("zero-pages", _g(P_SIFIR, [[1, 1]])),
    _gec("page-without-type-selected", _g(P_TIPSIZ_2, [[1, 2]]), ["page-without-type"]),
    _gec("base64-non-canonical", {"pdf_base64": _kanonik_degil(M_B64), "ranges": [[1, 1]]}),
]
