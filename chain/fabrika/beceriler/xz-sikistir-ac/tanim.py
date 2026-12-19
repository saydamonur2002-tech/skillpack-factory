"""KUDÜS: xz-sikistir-ac 0.1.0 test tanımı.

Beklenenler beceri koşusundan önce sabitlendi; beceri kodu ve Python `lzma` modülü kullanılmaz.

- decompress başarı vektörleri: beklenen çıktı, akışa konan bilinen özgün veridir. Girdi akışları ya bu dosyadaki
  ayrı, küçük .xz 1.1.0 yazıcısıyla (`_xz`: akış başlığı, blok başlığı, LZMA2 sıkıştırmasız parçalar, CRC32/CRC64,
  dizin, altbilgi) kurulur ya da xz 5.4.5 komut satırının bir kez üretip burada Base64 olarak dondurulan çıktısıdır.
- compress: boş girdinin 32 baytlık bloksuz akışı bu dosyadaki yazıcıyla elle hesaplanır (bağımsız). Boş olmayan
  girdilerin beklenen baytları sözleşmenin tanımladığı liblzma 5.4.5 çağrısının (hazır ayar 6, CRC64) çıktısıdır:
  oracle `sozlesme`. Bağımsız bir xz kodlayıcısı yok; karalamada bu baytların `xz -6 -T1 -c` ile aynı olduğu ve
  `xz -dc` ile özgün veriye döndüğü sınandı (aynı kitaplık, bağımsız kanıt sayılmaz).
- geçersiz vektörlerin hepsi `sozlesme` oracle'ıdır.
"""

import hashlib

AD = "xz-sikistir-ac"
SURUM = "0.1.0"
GOMULU = []
DOGRULUK = "kismi"
ACIKLAMA = ("Compress data to a single .xz stream (LZMA2 preset 6, CRC64) or decompress one or more concatenated xz "
            "streams, rejecting stream padding, trailing bytes, bad checks and output over 32768 bytes.")
GOVDE = (
    "Veriyi xz biçiminde sıkıştırır ya da xz verisini açar. Biçim: .xz dosya biçimi 1.1.0 (Tukaani), LZMA2. Python "
    "3.12 standart kütüphanesi.\n\n"
    "Girdi: `{\"mode\": \"compress\"|\"decompress\", \"data_base64\": Base64}`; iki alan zorunlu.\n\n"
    "- Base64: RFC 4648 §4 standart alfabe, `=` dolgulu, boşluk ve satır sonu yok; kanonik olmalı (çözülüp yeniden "
    "kodlanınca aynı metin). Değilse girdi geçersizdir. `\"\"` 0 bayttır.\n"
    "- Boyut: `compress` girdisi ve `decompress` çıktısı en çok 32.768 bayttır. Açılan veri bu sınırı geçtiği anda "
    "girdi geçersizdir (açma sürdürülmez).\n"
    "- `compress`: tek .xz akışı, tek LZMA2 süzgeci, hazır ayar 6, sağlama CRC64, liblzma ile (Python "
    "`lzma.compress(veri, format=lzma.FORMAT_XZ, check=lzma.CHECK_CRC64, preset=6)`).\n"
    "- `decompress`: girdi bir ya da daha çok tam xz akışının art arda dizilişidir; çıktı akışların açılmış "
    "içeriklerinin sırayla birleşimidir. Son akıştan sonra tek bayt bile (sıfır dolgu dahil) kalırsa, akış kesikse, "
    "sağlama (CRC) tutmazsa ya da girdi boşsa geçersizdir. Akışlar arasında ya da sonda akış dolgusu (sıfır bayt) "
    "kabul edilmez.\n"
    "- Çıktı: `{\"ok\":true,\"result\":{\"data_base64\": Base64}}`.\n\n"
    "Kurala uymayan tek bir alan bütün girdiyi INVALID_INPUT yapar; kısmi sonuç yoktur. Başka alan yok. "
    "Belirlenimlilik: zaman, saat dilimi, dosya adı ya da sistem bilgisi çıktıya girmez. `decompress` her ortamda "
    "aynı çıktıyı verir. `compress` baytları liblzma’ya bağlıdır (bu ortamda 5.4.5).")
B64 = "^(?:[A-Za-z0-9+/]{4})*(?:[A-Za-z0-9+/]{2}==|[A-Za-z0-9+/]{3}=)?$"
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False, "required": ["mode", "data_base64"],
    "description": "İşlem (compress ya da decompress) ve Base64 veri. Boyut ve kanonik Base64 kuralları giriş "
                   "katmanında uygulanır.",
    "properties": {"mode": {"enum": ["compress", "decompress"]},
                   "data_base64": {"type": "string", "pattern": B64}},
}
SONUC_SEMASI = {"type": "object", "additionalProperties": False, "required": ["data_base64"],
                "properties": {"data_base64": {"type": "string", "pattern": B64}}}
BOLUMLER = ["compress", "decompress"]
SINIRLAR = ["compress-input-size", "decompress-output-size"]
UCLAR = ["all-byte-values", "check-types", "empty-stream", "lzma2-uncompressed-chunks", "multi-block", "multi-stream",
         "stream-padding"]
KAPSAM = {
    "compress": "Tek .xz akışı, LZMA2 hazır ayar 6, CRC64; boş girdi 32 baytlık bloksuz akış.",
    "decompress": "Bir ya da daha çok xz akışı açılır; sözleşme örneği `abc`, elle kurulmuş ve xz 5.4.5 akışları.",
    "compress-input-size": "0 ve 32.768 baytlık compress girdisi geçerli; 32.769 bayt INVALID_INPUT.",
    "decompress-output-size": "Açılan 0 ve 32.768 bayt geçerli (tek akış ve iki akış toplamı); 32.769 bayt (tek akış, "
                              "iki akış toplamı) ve 1.000.000 baytlık bomba INVALID_INPUT.",
    "all-byte-values": "0x00–0xFF baytlarının hepsi (4 tekrar) sıkıştırılır ve açılır.",
    "check-types": "CRC32, CRC64 ve SHA-256 sağlamalı akışlar açılır; her birinin bozuk sağlaması INVALID_INPUT.",
    "empty-stream": "Bloksuz 32 baytlık akış `\"\"` verir; çok akışın ortasında da yer alabilir.",
    "lzma2-uncompressed-chunks": "LZMA2 sıkıştırmasız parçalar (denetim 0x01 sözlük sıfırlamalı, 0x02 sıfırlamasız).",
    "multi-block": "Tek akışta üç blok (xz `--block-size=4096`), dizinde üç kayıt.",
    "multi-stream": "Art arda akışlar birleştirilir; ikinci akışın kusuru bütün girdiyi geçersiz yapar.",
    "stream-padding": "Akış dolgusu (4 sıfır bayt) sonda ya da akışlar arasında INVALID_INPUT; tek `00` de.",
}
KAPSANMAYAN = (
    "Kapsanmayan (doğruluk düzeyi `kismi`): boş girdi dışındaki compress başarı vektörlerinin beklenen baytları "
    "sözleşmenin tanımladığı liblzma 5.4.5 çağrısından alınmıştır (oracle `contract`); bağımsız bir xz kodlayıcısıyla "
    "bayt kıyası yapılamadı. Bu vektörler `compress`, `compress-input-size` ve `all-byte-values` kimliklerinde "
    "sözleşme kıyasıdır; aynı kimliklerin decompress yönü bağımsızdır. Geçersiz vektörler sözleşme kıyasıdır "
    "(bağımsız bir xz çözücüsü yok).")
ORNEK_GECERLI = "ornek-decompress-abc"
ORNEK_GECERSIZ = "mode-zip"
OGRETI = ("Bir .xz akışı 12 baytlık başlık, bloklar, blokların boyutlarını tutan dizin ve 12 baytlık altbilgiden "
          "oluşur; her blok kendi başlığını, LZMA2 verisini ve açık verinin sağlamasını (CRC32, CRC64 ya da SHA-256) "
          "taşır. Açarken her akış sonuna dek okunur, sağlamalar ve dizin sınanır; son akıştan sonra, akış dolgusu "
          "dahil, hiçbir bayt kalmamalıdır.")
KAYNAK = (
    "Görev kaynağı: Linear belgesi \"Beceri kataloğu — açık küçük LLM’ler, PDF siteleri ve arşiv uygulamaları "
    "(19 Ara 2026)\", işlev 39 (\"GZ / BZ2 / XZ sıkıştır ve aç\"; usta kararı 2026-12-19: üç ayrı paket). Biçim "
    "referansı: The .xz File Format 1.1.0 (Tukaani, 2022-12-11) §2–§5; LZMA2 parça denetim baytları (xz-file-format "
    "§5.3.1 ve liblzma lzma2_decoder); Base64 RFC 4648 §4.\n\n"
    "Bağımsız kıyas: decompress girdileri test tanımındaki ayrı xz yazıcısıyla (akış başlığı, blok başlığı, LZMA2 "
    "sıkıştırmasız parçalar, CRC32 ve CRC64 bit bit, dizin, altbilgi) kuruldu ya da xz 5.4.5 komut satırıyla bir kez "
    "üretilip Base64 sabiti olarak dondu; beklenen çıktı bilinen özgün veridir. Boş compress akışı aynı yazıcıyla "
    "elle hesaplanır (bloksuz akış, 32 bayt). Diğer compress beklenenleri sözleşme kıyasıdır (liblzma 5.4.5 hazır "
    "ayar 6, CRC64; `xz -6 -T1 -c` ile aynı ve `xz -dc` ile özgün veriye dönüyor).")


# ---- bağımsız yardımcılar (lzma, base64 modülleri kullanılmaz) ------------------------------------------------------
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


def _b64c(metin):
    """Dondurulmuş sabitleri çözer (yalnız kanonik, dolgulu metin)."""
    out = bytearray()
    for i in range(0, len(metin), 4):
        grup = metin[i:i + 4]
        dolgu = grup.count("=")
        sayi = 0
        for h in grup.replace("=", "A"):
            sayi = (sayi << 6) | _ABC.index(h)
        out += sayi.to_bytes(3, "big")[:3 - dolgu]
    return bytes(out)


def _crc32(veri):
    """CRC32 (xz §6.1): yansıtılmış polinom 0xEDB88320, başlangıç ve son XOR 0xFFFFFFFF."""
    c = 0xFFFFFFFF
    for b in veri:
        c ^= b
        for _ in range(8):
            c = (c >> 1) ^ 0xEDB88320 if c & 1 else c >> 1
    return c ^ 0xFFFFFFFF


def _crc64(veri):
    """CRC64 (xz §6.2, ECMA-182): yansıtılmış polinom 0xC96C5795D7870F42, başlangıç ve son XOR 2⁶⁴ − 1."""
    c = 0xFFFFFFFFFFFFFFFF
    for b in veri:
        c ^= b
        for _ in range(8):
            c = (c >> 1) ^ 0xC96C5795D7870F42 if c & 1 else c >> 1
    return c ^ 0xFFFFFFFFFFFFFFFF


def _vint(n):
    """xz §1.2 çok baytlı tamsayı: 7 bit, düşük gruplar önce, devam biti 0x80."""
    out = bytearray()
    while n >= 0x80:
        out.append((n & 0x7F) | 0x80)
        n >>= 7
    out.append(n)
    return bytes(out)


def _le(n, k):
    return n.to_bytes(k, "little")


def _xz(parcalar, denetim=4, bozuk_denetim=False):
    """Elle tek akış. parcalar: LZMA2 sıkıştırmasız parçaların açık baytları (her biri 1–65.536); [] = bloksuz akış.
    denetim: 1 CRC32, 4 CRC64. Blok başlığı: boyut baytı, bayrak 0 (1 süzgeç, boyut alanı yok), süzgeç 0x21 LZMA2,
    özellik boyutu 1, sözlük baytı 0x08 (64 KiB), dolgu, CRC32."""
    bayrak = bytes([0, denetim])
    akis = b"\xfd7zXZ\x00" + bayrak + _le(_crc32(bayrak), 4)
    kayitlar = []
    if parcalar:
        bh = bytes([0x00, 0x21, 0x01, 0x08])
        bh = bh + b"\0" * (-(len(bh) + 1) % 4)
        bh = bytes([(len(bh) + 1 + 4) // 4 - 1]) + bh
        bh += _le(_crc32(bh), 4)
        lz = b"".join(bytes([0x01 if i == 0 else 0x02]) + (len(p) - 1).to_bytes(2, "big") + p
                      for i, p in enumerate(parcalar)) + b"\x00"
        acik = b"".join(parcalar)
        d = _le(_crc64(acik), 8) if denetim == 4 else _le(_crc32(acik), 4)
        if bozuk_denetim:
            d = bytes([d[0] ^ 1]) + d[1:]
        akis += bh + lz + b"\0" * (-(len(bh) + len(lz)) % 4) + d
        kayitlar.append((len(bh) + len(lz) + len(d), len(acik)))
    ix = b"\x00" + _vint(len(kayitlar)) + b"".join(_vint(u) + _vint(a) for u, a in kayitlar)
    ix += b"\0" * (-len(ix) % 4)
    ix += _le(_crc32(ix), 4)
    geri = _le(len(ix) // 4 - 1, 4) + bayrak
    return akis + ix + _le(_crc32(geri), 4) + geri + b"YZ"


def _sagma_bozuk(akis):
    """Tek bloklu akışta blok sağlamasının (dizinin hemen önü) son baytını çevirir."""
    geri = int.from_bytes(akis[-8:-4], "little")
    dizin = len(akis) - 12 - (geri + 1) * 4
    return akis[:dizin - 1] + bytes([akis[dizin - 1] ^ 0x01]) + akis[dizin:]


def _kanonik_degil(veri):
    """Dolgulu Base64'te son veri karakterinin kullanılmayan en düşük bitini açar (len(veri) % 3 ≠ 0)."""
    m = _b64(veri)
    i = len(m.rstrip("=")) - 1
    return m[:i] + _ABC[_ABC.index(m[i]) | 1] + m[i + 1:]


def _bayt_cevir(veri, konum):
    return veri[:konum] + bytes([veri[konum] ^ 0x01]) + veri[konum + 1:]


def metin(n):
    return (b"Beceri Fabrikasi sikistirma denemesi; satir satir metin. " * (n // 56 + 2))[:n]


def kelimeler(n, s=7):
    k = [b"beceri", b"fabrika", b"sozlesme", b"vektor", b"hakem", b"kilit", b"usta", b"onay", b"test", b"arsiv",
         b"akis", b"blok"]
    out, x = bytearray(), s
    while len(out) < n:
        x = (x * 1103515245 + 12345) & 0x7FFFFFFF
        out += k[(x >> 16) % len(k)] + (b"\n" if (x >> 8) % 7 == 0 else b" ")
    return bytes(out[:n])


def lcg(n, s=20261219):
    out, x = bytearray(), s
    for _ in range(n):
        x = (x * 1103515245 + 12345) & 0x7FFFFFFF
        out.append((x >> 16) & 0xFF)
    return bytes(out)


TUM = bytes(range(256)) * 4
TR = "Merhaba dünya, şöyle böyle; ığüşöç İĞÜŞÖÇ.\n".encode("utf-8")

# ---- xz 5.4.5 komut satırı çıktıları, bir kez üretilip donduruldu (Base64); hepsi `xz -c -T1` -------------------
# XZ_CLI_METIN: -6 ← kelimeler(1000); _TR / _CRC32 / _SHA256: -6, --check=crc64 / crc32 / sha256 ← TR
# XZ_CLI_BLOK: -6 --block-size=4096 ← metin(10000) (3 blok); XZ_CLI_AB: -6 ← ab; XZ_CLI_CD: -0 ← cd
# XZ_CLI_R2000: -0 ← lcg(2000) (LZMA2 sıkıştırmasız parça); XZ_CLI_ABC / _HELLO / _TUM / _M32768: -6
# XZ_CLI_Z32769 / _Z16384 / _Z16385 / _BOMBA: -6 ← 32.769 / 16.384 / 16.385 / 1.000.000 sıfır bayt
# XZ_LZMA_ALONE: `xz --format=lzma -6 -c` ← ab (.lzma, xz değil)
XZ_CLI_METIN = (
    "/Td6WFoAAATm1rRGAgAhARYAAAB0L+Wj4APnARpdADQYSbfeYyUEBwdE8HQ8/W5KSO1D5z0Vs7LjdDdXxbAIZP1geom7K5w7Rh/F"
    "JH64YwGhJIpY/jatDWlriHiZD8W3MmVcQVrMSmw7W2OrrQxwnyBWG1ENASoi4GoaP2cHxEbWOKIVmlluP0/+0B+gvULEPPQ4xJzT"
    "mZEan0KKtkWeZno43zTNx8bz90CxEYdUdrqYAiRuSh6QCG/yCizoBA68emL+N4gT1fWbuotirhR1dcUyikJox9MNIYN1vZNFUeea"
    "RhzL8iBxAUGtqSkcIonD9QOMO9wqOTY4z3BOnmqU3GTQ3fnux1wTe9GK++gLu4Xe5QcQE752qSuFkMx37VWrawUeVdCf/lpI1qsh"
    "ou+UyRLsLJK3qOdA4wAAAEIxt2/sPwsTAAG2AugHAACHCIJjscRn+wIAAAAABFla"
)
XZ_CLI_TR = (
    "/Td6WFoAAATm1rRGAgAhARYAAAB0L+WjAQA6TWVyaGFiYSBkw7xueWEsIMWfw7Z5bGUgYsO2eWxlOyDEscSfw7zFn8O2w6cgxLDE"
    "nsOcxZ7DlsOHLgoAAN3M23VpHu8fAAFTO5hSGwAftvN9AQAAAAAEWVo="
)
XZ_CLI_CRC32 = (
    "/Td6WFoAAAFpIt42AgAhARYAAAB0L+WjAQA6TWVyaGFiYSBkw7xueWEsIMWfw7Z5bGUgYsO2eWxlOyDEscSfw7zFn8O2w6cgxLDE"
    "nsOcxZ7DlsOHLgoAALmxsvYAAU87xQ9s5pBCmQ0BAAAAAAFZWg=="
)
XZ_CLI_SHA256 = (
    "/Td6WFoAAArh+wyhAgAhARYAAAB0L+WjAQA6TWVyaGFiYSBkw7xueWEsIMWfw7Z5bGUgYsO2eWxlOyDEscSfw7zFn8O2w6cgxLDE"
    "nsOcxZ7DlsOHLgoAAOaEs9aDbngUZ7Pmozc63wTH4ksCQHdXPgtJoctCleBiAAFrO2PuhBcYm0uaAQAAAAAKWVo="
)
XZ_CLI_BLOK = (
    "/Td6WFoAAATm1rRGAgAhARYAAAB0L+Wj4A//AEtdACEZSGZx6dIt8niKvcEvwJQ1OI4zjfmLBTUvnT2Rf4oGBGmSezNlDMVdIG1A"
    "aATA3smhYKHRiRUk/mCi7o14ivIcEuVo3YPxETNoAAAAGMh5Kj20QNkCACEBFgAAAHQv5aPgD/8ATV0AEBtIp3e6VSjaBQIdJwKo"
    "sIe1+ivtfPUDjWQDxIjiDKmMC+KbxGUd+VAYTxB94asw7/c2dYZZxbiLNtbkHorEqIvYosPVUqJnCSq/eAAAAAAAndOmqCQ5uNQC"
    "ACEBFgAAAHQv5aPgBw8AQ10ANJyABjF+XlL0476pGSDr+uz4ft5NkcHnTpOQ/In4J4rjAle6sk7cAcwRF4Iq1lddTzxarewkhwmg"
    "992OF5Lk+lXZAAAAWL4iuRD7Y9oAA2eAIGmAIF+QDgAeZY5/FBc7MAMAAAAABFla"
)
XZ_CLI_AB = "/Td6WFoAAATm1rRGAgAhARYAAAB0L+WjAQABYWIAAABGsIQOIHNlvAABGgLcLqV+H7bzfQEAAAAABFla"
XZ_CLI_CD = "/Td6WFoAAATm1rRGAgAhAQwAAACPmEGcAQABY2QAAAA0rOrg13XjmgABGgLcLqV+H7bzfQEAAAAABFla"
XZ_CLI_R2000 = (
    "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"
)
XZ_CLI_ABC = "/Td6WFoAAATm1rRGAgAhARYAAAB0L+WjAQACYWJjAAAndicaSgnYLAABGwMLL7kQH7bzfQEAAAAABFla"
XZ_CLI_HELLO = "/Td6WFoAAATm1rRGAgAhARYAAAB0L+Wj4AARAAxdADQZSe6N6U9+ISGwAAAfAdnIh8FDyAABKBLJamKOH7bzfQEAAAAABFla"
XZ_CLI_TUM = (
    "/Td6WFoAAATm1rRGAgAhARYAAAB0L+Wj4AP/APFdAAAAUlAKhPmbsoAhqWnWJ+A+BlpfBI1T1AS6OVcFCcFVJN6duHFZMWChn/lv"
    "SXPyyOqMuhqLKWkhgP4zg2avRm3snomKC4PwPA6Jjj/tX+eekNkc/zL0suA5UbLSFBW0xXG62wbjeZqfuzjBsACskwuqBhkDEggV"
    "W5vISPAyLv4toIfI8KTg0lHrjWdWkrJNhMXxhjHfamJbwnkt2fc8c7p0dAfYPKlWIiShZvhahF8wZ9L2S0kufyDr2/gQDpR4d8c/"
    "a++0zZXib/ZEbgbPC4Iay9t68FeNmP+QwD7mwRJBde4DKJbrE/unKMyvLNA8AAAAAAAAAMSJx421H9UAAY0CgAgAADhn8fixxGf7"
    "AgAAAAAEWVo="
)
XZ_CLI_M32768 = (
    "/Td6WFoAAATm1rRGAgAhARYAAAB0L+Wj4H//AHNdACEZSGZx6dIt8niKvcEvwJQ1OI4zjfmLBTUvnT2Rf4oGBGmSezNlDMVdIG1A"
    "aATA3smhYKHRiRUk/mCi7o14ivIcEuVo3YQ5cR4Ku4cdotNv+MkGbjFq9UaWiCtTxEV7DhlCIIAotKHOXYoviqyEanCKuAAAANBo"
    "4ISjdPHJAAGPAYCAAgBZlIkvscRn+wIAAAAABFla"
)
XZ_CLI_Z32769 = (
    "/Td6WFoAAATm1rRGAgAhARYAAAB0L+Wj4IAAAEJdAABv/f//o7f/Rz5IFXI5YVG4kijmo4YH+e7kHoLTL8U6PAFLsX7JiopNL6MN"
    "2X+m44wjEVPgWRjFdYrid/dF03YAAAAAAD0OIVa+xYkHAAFegYACAAAtRoqXscRn+wIAAAAABFla"
)
XZ_CLI_Z16384 = (
    "/Td6WFoAAATm1rRGAgAhARYAAAB0L+Wj4D//ADVdAABv/f//o7f/Rz5IFXI5YVG4kijmo4YH+e7kHoLTL8U6PAFLsX7JiopNL6MN"
    "2X+m44tIWB4AAAAAAKexDY0T4ooMAAFRgIABAAARY/pZscRn+wIAAAAABFla"
)
XZ_CLI_Z16385 = (
    "/Td6WFoAAATm1rRGAgAhARYAAAB0L+Wj4EAAADVdAABv/f//o7f/Rz5IFXI5YVG4kijmo4YH+e7kHoLTL8U6PAFLsX7JiopNL6MN"
    "2X+m44tKoZ4AAAAAAD9QY1YZh4ARAAFRgYABAAChSppkscRn+wIAAAAABFla"
)
XZ_CLI_BOMBA = (
    "/Td6WFoAAATm1rRGAgAhARYAAAB0L+Wj70I/ANFdAABv/f//o7f/Rz5IFXI5YVG4kijmo4YH+e7kHoLTL8U6PAFLsX7JiopNL6MN"
    "2X+m44wjEVPgWRjFdYrid/i2lH8MasDedElk4ulcU7IE2PdEDKtfDW1G6eXDdoi3llestk3haR1v+0uIEGxCy4g/XACP0E6vJiiU"
    "cR89jyThcJ6nI1/sKMuF0ZWYin4qkfIndfcZwAaYTZj92K/VkA/EJVP49ZE2MQWlsO5vwXBNRwzRkRGqrWAdus6xJxhcWYbpZlJY"
    "vul2rFnk5VsFCPmTwz82AAAAADKzVZfu0uHjAAHtAcCEPQDV4HauscRn+wIAAAAABFla"
)
XZ_LZMA_ALONE = "XQAAgAD//////////wAwmJz/////8AAAAA=="

BOS_AKIS = _xz([])
GZ_BOS = _b64c("H4sIAAAAAAAC/wMAAAAAAAAAAAA=")
_AB = _b64c(XZ_CLI_AB)
_CD = _b64c(XZ_CLI_CD)
_ABC_AKIS = _b64c(XZ_CLI_ABC)
_ELLE = _xz([b"Merhaba xz\n"])

# (kimlik, tür, covers, mode, giriş baytları, beklenen baytlar, oracle, BEKLENEN_MD açıklaması)
BASARI = [
    ("ornek-compress-bos", "boundary", ["compress", "compress-input-size", "empty-stream"], "compress", b"", BOS_AKIS,
     "ornek-compress-bos",
     "Boş girdi → bloksuz akış, 32 bayt: başlık `fd 37 7a 58 5a 00` + bayrak `00 04` (CRC64) + CRC32 `e6 d6 b4 46`; "
     "dizin `00 00 00 00` + CRC32 `1c df 44 21`; altbilgi CRC32 `1f b6 f3 7d` + geri boyut `01 00 00 00` + bayrak "
     "`00 04` + `59 5a`. Elle hesaplı (bu dosyadaki yazıcı)."),
    ("compress-hello", "typical", ["compress"], "compress", b"hello hello hello\n", _b64c(XZ_CLI_HELLO), "sozlesme", ""),
    ("compress-abc", "typical", ["compress"], "compress", b"abc", _ABC_AKIS, "sozlesme", ""),
    ("compress-turkce", "typical", ["compress"], "compress", TR, _b64c(XZ_CLI_TR), "sozlesme", ""),
    ("compress-kelimeler", "typical", ["compress"], "compress", kelimeler(1000), _b64c(XZ_CLI_METIN), "sozlesme", ""),
    ("compress-32768", "boundary", ["compress", "compress-input-size"], "compress", metin(32768), _b64c(XZ_CLI_M32768),
     "sozlesme", ""),
    ("compress-tum-baytlar", "edge", ["all-byte-values", "compress"], "compress", TUM, _b64c(XZ_CLI_TUM), "sozlesme", ""),
    ("ornek-decompress-abc", "typical", ["decompress"], "decompress", _ABC_AKIS, b"abc", "ornek-decompress-abc",
     "Sözleşme örneği: `abc` için compress çıktısı (60 bayt, compress-abc vektörünün beklenen akışı) → `YWJj`."),
    ("decompress-elle", "typical", ["decompress", "lzma2-uncompressed-chunks"], "decompress", _ELLE, b"Merhaba xz\n",
     "decompress-elle",
     "Elle: başlık (CRC64) + blok başlığı `02 00 21 01 08 00 00 00` + CRC32 + LZMA2 `01 00 0a` + `Merhaba xz\\n` + "
     "`00` + blok dolgusu + CRC64 + dizin (1 kayıt) + altbilgi."),
    ("decompress-kelimeler", "typical", ["decompress"], "decompress", _b64c(XZ_CLI_METIN), kelimeler(1000),
     "decompress-kelimeler", "xz 5.4.5 `-6` akışı (348 bayt) → kelimeler(1000)."),
    ("decompress-bos-akis", "boundary", ["decompress-output-size", "empty-stream"], "decompress", BOS_AKIS, b"",
     "decompress-bos-akis", "32 baytlık bloksuz akış → 0 bayt, `data_base64` `\"\"`."),
    ("decompress-32768", "boundary", ["decompress-output-size", "lzma2-uncompressed-chunks"], "decompress",
     _xz([metin(32768)]), metin(32768), "decompress-32768",
     "Elle: tek LZMA2 sıkıştırmasız parça (`01 7f ff`) metin(32768) → sınırdaki 32.768 bayt geçerli."),
    ("decompress-toplam-32768", "boundary", ["decompress-output-size", "multi-stream"], "decompress",
     _b64c(XZ_CLI_Z16384) * 2, bytes(32768), "decompress-toplam-32768",
     "İki akış, her biri 16.384 sıfır bayt → toplam 32.768 bayt geçerli."),
    ("decompress-crc32-elle", "edge", ["check-types", "lzma2-uncompressed-chunks"], "decompress",
     _xz([b"ilk parca, ", b"ikinci parca\n"], denetim=1), b"ilk parca, ikinci parca\n", "decompress-crc32-elle",
     "Elle: bayrak `00 01` (CRC32); iki parça `01 00 0a …` (sözlük sıfırlamalı) ve `02 00 0c …` (sıfırlamasız); "
     "4 baytlık CRC32 sağlaması."),
    ("decompress-crc32", "edge", ["check-types"], "decompress", _b64c(XZ_CLI_CRC32), TR, "decompress-crc32",
     "xz `--check=crc32` akışı → TR metni."),
    ("decompress-sha256", "edge", ["check-types"], "decompress", _b64c(XZ_CLI_SHA256), TR, "decompress-sha256",
     "xz `--check=sha256` akışı (bayrak `00 0a`, 32 baytlık sağlama) → TR metni."),
    ("decompress-cok-blok", "edge", ["multi-block"], "decompress", _b64c(XZ_CLI_BLOK), metin(10000),
     "decompress-cok-blok", "xz `--block-size=4096` akışı: üç blok (4.096 + 4.096 + 1.808) → metin(10000)."),
    ("decompress-cok-akis", "edge", ["empty-stream", "multi-stream"], "decompress", _AB + BOS_AKIS + _CD, b"abcd",
     "decompress-cok-akis", "`-6` akışı `ab` + 32 baytlık bloksuz akış + `-0` akışı `cd` → `abcd` (dolgu yok)."),
    ("decompress-sikistirmasiz-cli", "edge", ["lzma2-uncompressed-chunks"], "decompress", _b64c(XZ_CLI_R2000), lcg(2000),
     "decompress-sikistirmasiz-cli", "xz `-0` ← lcg(2000) sözde rastgele 2.000 bayt: LZMA2 parça denetimi 0x01."),
    ("decompress-tum-baytlar", "edge", ["all-byte-values"], "decompress", _xz([TUM]), TUM, "decompress-tum-baytlar",
     "Elle tek parça: 0x00–0xFF × 4 = 1.024 bayt, CRC64."),
]


def _gir(mode, veri):
    return {"mode": mode, "data_base64": _b64(veri)}


def _bad(kimlik, covers, girdi):
    return {"id": kimlik, "case": "invalid", "covers": covers, "oracle": "sozlesme", "input": girdi}


def _sha(veri):
    return hashlib.sha256(veri).hexdigest()


def _md():
    s = ["# Önceden belirlenmiş beklenen sonuçlar", "",
         "Bağımsız başarı vektörlerinde beklenen `data_base64` aşağıdaki baytların RFC 4648 §4 Base64'üdür: "
         "decompress için akışa konan özgün veri, boş compress için elle hesaplı 32 baytlık akış. Veri üreticileri: "
         "metin(n) = `Beceri Fabrikasi sikistirma denemesi; satir satir metin. ` tekrarının ilk n baytı; "
         "kelimeler(n) = 12 sözcükten LCG (x ← 1103515245x + 12345 mod 2³¹, tohum 7) ile seçilen dizinin ilk n baytı; "
         "lcg(n) = aynı LCG (tohum 20261219) ile (x >> 16) & 0xFF baytları.", "",
         "Elle akış tarifi (xz 1.1.0): akış başlığı `fd 37 7a 58 5a 00` + bayrak `00 <denetim>` + CRC32(bayrak); blok "
         "başlığı `02 00 21 01 08 00 00 00` + CRC32; LZMA2 sıkıştırmasız parçalar (ilk `01`, sonrakiler `02`, büyük "
         "sonlu 2 bayt boyut − 1, veri), son `00`; blok dolgusu 4'e; sağlama (CRC64 8 bayt ya da CRC32 4 bayt, küçük "
         "sonlu); dizin `00` + kayıt sayısı + (dolgusuz boyut, açık boyut) + dolgu + CRC32; altbilgi CRC32 + geri "
         "boyut + bayrak + `59 5a`.", "",
         "Varsayımlar: yok. Sözleşme kıyası vektörleri (compress, boş girdi dışında) bu belgede yoktur; beklenenleri "
         "liblzma 5.4.5 hazır ayar 6, CRC64 çıktısıdır. Sağlamasız (check none) akış ve LZMA2 dışı süzgeç zinciri "
         "(ör. delta) sözleşmede açıkça yazılı olmadığı için vektöre konmadı.", ""]
    for kimlik, _c, _cv, mode, giris, beklenen, oracle, aciklama in BASARI:
        if oracle == "sozlesme":
            continue
        s += [f"## {kimlik}", "", aciklama, "",
              f"mode `{mode}`; girdi {len(giris)} bayt (SHA-256 `{_sha(giris)}`); beklenen {len(beklenen)} bayt "
              f"(SHA-256 `{_sha(beklenen)}`).", ""]
        if len(beklenen) <= 64:
            s += [f"Beklenen bayt (onaltılık): `{beklenen.hex()}`.", ""]
    s += ["## Sözleşme retleri", "",
          "Boş girdi; geçerli akıştan sonra `00`, `00 00 00 00` (sözleşme örneği), akışlar arasında `00 00 00 00` ya "
          "da `x`; kesik akış; akış başlığı, blok sağlaması (CRC32, CRC64, SHA-256) ya da altbilgi imzası bozuk; .lzma "
          "ve gzip verisi; açılan çıktı 32.769 bayt (tek akış, iki akış toplamı) ve 1.000.000 baytlık bomba; 32.769 "
          "baytlık compress girdisi; mode ve Base64 kural dışı → INVALID_INPUT, çıkış 2.", ""]
    return "\n".join(s)


BEKLENEN_MD = _md()

VEKTORLER = [
    {"id": k, "case": c, "covers": cv, "oracle": o, "input": _gir(mode, giris), "expected": {"data_base64": _b64(b)}}
    for k, c, cv, mode, giris, b, o, _a in BASARI
] + [
    _bad("bos-girdi", [], {"mode": "decompress", "data_base64": ""}),
    _bad("sondaki-00", ["stream-padding"], _gir("decompress", _ABC_AKIS + b"\x00")),
    _bad("dolgu-sonda", ["stream-padding"], _gir("decompress", _ABC_AKIS + b"\x00" * 4)),
    _bad("dolgu-sonda-8", ["stream-padding"], _gir("decompress", _ABC_AKIS + b"\x00" * 8)),
    _bad("dolgu-arada", ["multi-stream", "stream-padding"], _gir("decompress", _AB + b"\x00" * 4 + _CD)),
    _bad("bos-akis-sonrasi-dolgu", ["empty-stream", "stream-padding"], _gir("decompress", BOS_AKIS + b"\x00" * 4)),
    _bad("sondaki-cop", [], _gir("decompress", _ABC_AKIS + b"x")),
    _bad("kesik-son-bayt", [], _gir("decompress", _ABC_AKIS[:-1])),
    _bad("kesik-yarida", [], _gir("decompress", _ABC_AKIS[:30])),
    _bad("yalniz-baslik", [], _gir("decompress", _ABC_AKIS[:12])),
    _bad("ikinci-akis-kesik", ["multi-stream"], _gir("decompress", _AB + _CD[:12])),
    _bad("imza-bozuk", [], _gir("decompress", _bayt_cevir(_ABC_AKIS, 1))),
    _bad("baslik-crc-bozuk", [], _gir("decompress", _bayt_cevir(_ABC_AKIS, 8))),
    _bad("crc64-bozuk", ["check-types"], _gir("decompress", _sagma_bozuk(_ABC_AKIS))),
    _bad("crc64-bozuk-elle", ["check-types"], _gir("decompress", _xz([b"Merhaba xz\n"], bozuk_denetim=True))),
    _bad("crc32-bozuk-elle", ["check-types"],
         _gir("decompress", _xz([b"ilk parca, ", b"ikinci parca\n"], denetim=1, bozuk_denetim=True))),
    _bad("sha256-bozuk", ["check-types"], _gir("decompress", _sagma_bozuk(_b64c(XZ_CLI_SHA256)))),
    _bad("altbilgi-imza-bozuk", [], _gir("decompress", _ABC_AKIS[:-1] + b"Y")),
    _bad("ikinci-akis-crc-bozuk", ["multi-stream"], _gir("decompress", _AB + _sagma_bozuk(_CD))),
    _bad("lzma-alone", [], _gir("decompress", _b64c(XZ_LZMA_ALONE))),
    _bad("gzip-verisi", [], _gir("decompress", GZ_BOS)),
    _bad("decompress-32769", ["decompress-output-size"], _gir("decompress", _b64c(XZ_CLI_Z32769))),
    _bad("decompress-32769-elle", ["decompress-output-size", "lzma2-uncompressed-chunks"],
         _gir("decompress", _xz([metin(32769)]))),
    _bad("decompress-toplam-32769", ["decompress-output-size", "multi-stream"],
         _gir("decompress", _b64c(XZ_CLI_Z16384) + _b64c(XZ_CLI_Z16385))),
    _bad("decompress-bomba", ["decompress-output-size"], _gir("decompress", _b64c(XZ_CLI_BOMBA))),
    _bad("compress-32769", ["compress-input-size"], _gir("compress", metin(32769))),
    _bad("mode-zip", [], {"mode": "zip", "data_base64": ""}),
    _bad("mode-buyuk-harf", [], {"mode": "Compress", "data_base64": "YWJj"}),
    _bad("mode-bos", [], {"mode": "", "data_base64": "YWJj"}),
    _bad("mode-null", [], {"mode": None, "data_base64": "YWJj"}),
    _bad("mode-sayi", [], {"mode": 1, "data_base64": "YWJj"}),
    _bad("mode-eksik", [], {"data_base64": "YWJj"}),
    _bad("data-eksik", [], {"mode": "compress"}),
    _bad("bos-nesne", [], {}),
    _bad("fazla-alan", [], {"mode": "compress", "data_base64": "YWJj", "preset": 6}),
    _bad("data-tip", [], {"mode": "compress", "data_base64": 123}),
    _bad("b64-kanonik-degil", [], {"mode": "compress", "data_base64": "aGl="}),
    _bad("b64-kanonik-degil-decompress", [], {"mode": "decompress", "data_base64": _kanonik_degil(BOS_AKIS)}),
    _bad("b64-bosluk", [], {"mode": "compress", "data_base64": "YW Jj"}),
    _bad("b64-satir-sonu", [], {"mode": "compress", "data_base64": "YWJj\n"}),
    _bad("b64-dolgusuz", [], {"mode": "compress", "data_base64": "aGk"}),
    _bad("b64-url-alfabesi", [], {"mode": "compress", "data_base64": "-_8="}),
]
