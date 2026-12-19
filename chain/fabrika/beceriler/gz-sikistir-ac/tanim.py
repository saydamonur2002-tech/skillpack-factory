"""KUDÜS: gz-sikistir-ac 0.1.0 test tanımı.

Beklenenler beceri koşusundan önce sabitlendi; beceri kodu ve Python `gzip`/`zlib` modülleri kullanılmaz.

- decompress başarı vektörleri: beklenen çıktı, akışa konan bilinen özgün veridir. Girdi akışları ya bu dosyadaki
  ayrı, küçük RFC 1952/1951 yazıcısıyla (`_uye`, `_deflate`: stored ve sabit Huffman bloklar, alan alan başlık)
  kurulur ya da GNU gzip 1.12 komut satırının bir kez üretip burada Base64 olarak dondurulan çıktısıdır.
- compress başarı vektörleri: beklenen akış = sözleşmenin sabit 10 baytlık başlığı + GNU gzip 1.12 `-9 -n`
  çıktısının deflate gövdesi (GNU gzip'in kendi deflate uygulaması, zlib değil) + bu dosyadaki ayrı CRC-32 ile
  CRC/ISIZE. Karalamada aynı gövdenin sözleşmedeki zlib 1.3 çağrısıyla (düzey 9, pencere 15, bellek 8) bayt bayt
  aynı olduğu ve `gzip -dc` ile özgün veriye döndüğü sınandı (pakete girmez).
- biçim hatası vektörleri (oracle bağımsız): GNU gzip 1.12 `gzip -dc` aynı akışı çıkış 1 ile reddetti. Sözleşmeye
  özgü retler (sondaki bayt, boyut sınırı, Base64, mode) `sozlesme` oracle'ıdır.
"""

import hashlib

AD = "gz-sikistir-ac"
SURUM = "0.1.0"
GOMULU = []
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Compress data to gzip (fixed header, raw deflate level 9) or decompress one or more concatenated gzip "
            "members, rejecting trailing bytes, bad CRC or ISIZE and output over 32768 bytes.")
GOVDE = (
    "Veriyi gzip biçiminde sıkıştırır ya da gzip verisini açar. Biçim: RFC 1952 (gzip), RFC 1951 (deflate). "
    "Python 3.12 standart kütüphanesi.\n\n"
    "Girdi: `{\"mode\": \"compress\"|\"decompress\", \"data_base64\": Base64}`; iki alan zorunlu.\n\n"
    "- Base64: RFC 4648 §4 standart alfabe, `=` dolgulu, boşluk ve satır sonu yok; kanonik olmalı (çözülüp yeniden "
    "kodlanınca aynı metin). Değilse girdi geçersizdir. `\"\"` 0 bayttır.\n"
    "- Boyut: `compress` girdisi ve `decompress` çıktısı en çok 32.768 bayttır. Açılan veri bu sınırı geçtiği anda "
    "girdi geçersizdir (açma sürdürülmez).\n"
    "- `compress`: başlık sabit 10 bayt `1f 8b 08 00 00 00 00 00 02 ff` (yöntem 8, bayrak yok, MTIME 0, XFL 2, OS "
    "255 bilinmiyor); gövde ham deflate akışı (zlib, düzey 9, pencere 15, bellek düzeyi 8, varsayılan strateji, tek "
    "parça); sonra CRC-32 ve ISIZE, ikisi de küçük sonlu 4 bayt.\n"
    "- `decompress`: girdi bir ya da daha çok tam gzip akışının art arda dizilişidir; çıktı akışların açılmış "
    "içeriklerinin sırayla birleşimidir. Son akıştan sonra tek bayt bile (sıfır dolgu dahil) kalırsa, akış kesikse, "
    "sağlama (CRC) tutmazsa ya da girdi boşsa geçersizdir. Başlıkta FEXTRA, FNAME, FCOMMENT, FHCRC alanları varsa "
    "kurala göre atlanır; ayrılmış bayrak bitleri (5–7) açıksa ya da yöntem 8 değilse geçersizdir. ISIZE açılan "
    "uzunluğun 2³² ile kalanına eşit olmalıdır.\n"
    "- Çıktı: `{\"ok\":true,\"result\":{\"data_base64\": Base64}}`.\n\n"
    "Kurala uymayan tek bir alan bütün girdiyi INVALID_INPUT yapar; kısmi sonuç yoktur. Başka alan yok. "
    "Belirlenimlilik: zaman, saat dilimi, dosya adı ya da sistem bilgisi çıktıya girmez. `decompress` her ortamda "
    "aynı çıktıyı verir. `compress` gövdesinin baytları zlib kitaplığının deflate uygulamasına bağlıdır (bu ortamda "
    "zlib 1.3); başlık her ortamda aynıdır.")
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
UCLAR = ["all-byte-values", "dynamic-huffman", "fixed-huffman", "header-fields", "incompressible", "multi-block",
         "multi-member", "overlapping-match", "stored-block"]
KAPSAM = {
    "compress": "Sabit başlık + düzey 9 ham deflate + CRC-32 + ISIZE; sözleşme örneği boş girdi.",
    "decompress": "Bir ya da daha çok gzip üyesi açılır; GNU gzip ve elle kurulmuş akışlar.",
    "compress-input-size": "0 ve 32.768 baytlık compress girdisi geçerli; 32.769 bayt INVALID_INPUT.",
    "decompress-output-size": "Açılan 0 ve 32.768 bayt geçerli (tek üye ve iki üye toplamı); 32.769 bayt (tek üye, "
                              "iki üye toplamı) ve 1.000.000 baytlık bomba INVALID_INPUT.",
    "all-byte-values": "0x00–0xFF baytlarının hepsi (4 tekrar) sıkıştırılır ve açılır.",
    "dynamic-huffman": "Dinamik Huffman bloklu (BTYPE 2) GNU gzip akışı açılır.",
    "fixed-huffman": "Elle yazılmış sabit Huffman bloğu (BTYPE 1), 9 bitlik literal kodları dahil.",
    "header-fields": "FTEXT, FEXTRA, FNAME, FCOMMENT, FHCRC, MTIME, XFL ve OS alanları atlanır; içerik değişmez.",
    "incompressible": "Sıkıştırılamayan 1.000 bayt: düzey 9 stored blok seçer; sonuç bağımsız uygulamayla aynı.",
    "multi-block": "Tek üyede stored, boş stored ve sabit Huffman bloklar art arda.",
    "multi-member": "Art arda üyeler (biri boş) birleştirilir; ikinci üyenin kusuru bütün girdiyi geçersiz yapar.",
    "overlapping-match": "Uzunluğu uzaklığından büyük geri başvuru (uzunluk 6, uzaklık 3) kendi çıktısını kopyalar.",
    "stored-block": "Sıkıştırmasız blok (BTYPE 0): LEN/NLEN ve hizalı veri; bozuk NLEN INVALID_INPUT.",
}
ORNEK_GECERLI = "ornek-compress-bos"
ORNEK_GECERSIZ = "mode-zip"
OGRETI = ("gzip bir sarmalayıcıdır: 10 baytlık başlık, isteğe bağlı başlık alanları, ham deflate gövdesi ve sonda "
          "açık verinin CRC-32'si ile uzunluğu. Açarken her üye sonuna dek okunur, CRC ve uzunluk sınanır, sonra bir "
          "sonraki üyeye geçilir; son üyeden sonra hiçbir bayt kalmamalıdır. Sıkıştırmada başlık sabit tutulduğu için "
          "zaman ve dosya adı çıktıya girmez.")
KAYNAK = (
    "Görev kaynağı: Linear belgesi \"Beceri kataloğu — açık küçük LLM’ler, PDF siteleri ve arşiv uygulamaları "
    "(19 Ara 2026)\", işlev 39 (\"GZ / BZ2 / XZ sıkıştır ve aç\"; usta kararı 2026-12-19: üç ayrı paket). Biçim "
    "referansı: RFC 1952 (gzip 4.3), RFC 1951 (deflate 1.3); Base64 RFC 4648 §4.\n\n"
    "Bağımsız kıyas: decompress girdileri test tanımındaki ayrı yazıcıyla (stored ve sabit Huffman bloklar, başlık "
    "alanları, CRC-32 tablosuz bit bit) kuruldu ya da GNU gzip 1.12 komut satırıyla bir kez üretilip Base64 sabiti "
    "olarak dondu; beklenen çıktı bilinen özgün veridir. compress beklenenleri sözleşme başlığı + GNU gzip 1.12 "
    "`gzip -9 -n` deflate gövdesi (zlib'den ayrı uygulama) + CRC/ISIZE; gövdenin zlib 1.3 düzey 9 çıktısıyla bayt bayt "
    "aynı olduğu ve `gzip -dc` ile özgün veriye döndüğü karalamada sınandı. Biçim hatası vektörlerini GNU gzip 1.12 "
    "`gzip -dc` çıkış 1 ile reddetti. Sözleşmeye özgü retler (sondaki bayt ve sıfır dolgu, boyut sınırı, Base64, "
    "mode) sözleşme oracle'ıdır; GNU gzip sondaki sıfırları kabul eder.")


# ---- bağımsız yardımcılar (zlib, gzip, base64 modülleri kullanılmaz) ------------------------------------------------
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
    """CRC-32 (RFC 1952 §8): yansıtılmış polinom 0xEDB88320, başlangıç ve son XOR 0xFFFFFFFF."""
    c = 0xFFFFFFFF
    for b in veri:
        c ^= b
        for _ in range(8):
            c = (c >> 1) ^ 0xEDB88320 if c & 1 else c >> 1
    return c ^ 0xFFFFFFFF


class _Bit:
    """RFC 1951 §3.1.1: bitler bayt içinde en anlamsız bitten doldurulur."""

    def __init__(self):
        self.bitler = []

    def sayi(self, deger, n):  # başlık ve ek bitler: en anlamsız bit önce
        self.bitler += [(deger >> i) & 1 for i in range(n)]

    def kod(self, deger, n):  # Huffman kodu: en anlamlı bit önce
        self.bitler += [(deger >> i) & 1 for i in range(n - 1, -1, -1)]

    def hizala(self):
        self.bitler += [0] * (-len(self.bitler) % 8)

    def baytlar(self):
        self.hizala()
        return bytes(sum(self.bitler[i + k] << k for k in range(8)) for i in range(0, len(self.bitler), 8))


def _sabit_lit(w, v):
    """RFC 1951 §3.2.6 sabit literal/uzunluk kodları."""
    if v <= 143:
        w.kod(0x30 + v, 8)
    elif v <= 255:
        w.kod(0x190 + v - 144, 9)
    elif v <= 279:
        w.kod(v - 256, 7)
    else:
        w.kod(0xC0 + v - 280, 8)


def _deflate(bloklar):
    """bloklar: (tür, içerik); sonuncu BFINAL. stored: bayt; fixed: [bayt | (uzunluk 3–10, uzaklık 1–4)]."""
    w = _Bit()
    for i, (tur, icerik) in enumerate(bloklar):
        son = 1 if i == len(bloklar) - 1 else 0
        if tur in ("stored", "stored-nlen-bozuk"):
            w.sayi(son, 1)
            w.sayi(0, 2)
            w.hizala()
            n = len(icerik)
            nlen = n ^ (0xFFFF if tur == "stored" else 0xFFFE)
            for b in n.to_bytes(2, "little") + nlen.to_bytes(2, "little") + icerik:
                w.sayi(b, 8)
        elif tur == "btype3":
            w.sayi(son, 1)
            w.sayi(3, 2)
        else:
            w.sayi(son, 1)
            w.sayi(1, 2)
            for t in icerik:
                if isinstance(t, int):
                    _sabit_lit(w, t)
                else:
                    uzunluk, uzaklik = t
                    _sabit_lit(w, 254 + uzunluk)   # 257..264 → uzunluk 3..10, ek bit yok
                    w.kod(uzaklik - 1, 5)          # uzaklık kodu 0..3 → 1..4, ek bit yok
            _sabit_lit(w, 256)
    return w.baytlar()


def _uye(govde, acik, *, bayrak=0, mtime=0, xfl=0, os_=255, ekstra=None, ad=None, yorum=None, hcrc=False, cm=8,
         crc=None, isize=None, kimlik=b"\x1f\x8b"):
    """RFC 1952 §2.3 üye: başlık, isteğe bağlı alanlar, gövde, CRC-32, ISIZE."""
    bayrak |= (4 if ekstra is not None else 0) | (8 if ad is not None else 0) | (16 if yorum is not None else 0) \
        | (2 if hcrc else 0)
    bas = kimlik + bytes([cm, bayrak]) + mtime.to_bytes(4, "little") + bytes([xfl, os_])
    if ekstra is not None:
        bas += len(ekstra).to_bytes(2, "little") + ekstra
    if ad is not None:
        bas += ad + b"\0"
    if yorum is not None:
        bas += yorum + b"\0"
    if hcrc:
        bas += (_crc32(bas) & 0xFFFF).to_bytes(2, "little")
    c = _crc32(acik) if crc is None else crc
    n = len(acik) % 2 ** 32 if isize is None else isize
    return bas + govde + c.to_bytes(4, "little") + n.to_bytes(4, "little")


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

# ---- GNU gzip 1.12 komut satırı çıktıları, bir kez üretilip donduruldu (Base64) ------------------------------------
# GZ_GNU_FNAME: `gzip -9 -c rapor.txt` (TR içerik, MTIME 1766102400, FNAME "rapor.txt", OS 3)
# GZ_GNU_DINAMIK: `gzip -6 -n -c` ← kelimeler(1000) (BTYPE 2)
# GZ_GNU_32769 / _16384 / _16385 / _BOMBA: `gzip -9 -n -c` ← 32.769 / 16.384 / 16.385 / 1.000.000 sıfır bayt
# GZ_GNU9_*: `gzip -9 -n -c` ← abc, hello hello hello\n, TR, kelimeler(1000), metin(32768), lcg(1000), TUM
# BZ_CLI_AB: `bzip2 -9 -c` ← ab (gzip olmayan girdi)
GZ_GNU_FNAME = (
    "H4sICICVRGkCA3JhcG9yLnR4dADzTS3KSExKVEg5vCevMlFH4ej8w9sqc1IVksCUtcKRjUfmH94DEj28XOHIhiPzDs85Ou/wtMPt"
    "elwAubGy9jsAAAA="
)
GZ_GNU_DINAMIK = (
    "H4sIAAAAAAAAA21T0Q6DIAx871fwa7iwSHAzEWeyff3CXZEivlQt17v2irNP4eXy+ltCfgW3h7y7T969m5Y1uRSXqN8nBDnhCeP6"
    "9t923gOdTzG7p5+2mAwJshCbwiNskXJHSPu6Ua+WFJBAwW85HieF3OgIaM8DpUYxgiZmzMyokteaqg7Cbn5RxEVeC2ynZST6JGBo"
    "tioFyInFGV/ZF7whddf1KQsh5MRapSlTPlhtltZeRY0AEIHdNE4m5Ho5bCSHdI4YfdKwC64KyhcndehiHnYPYOcEPTRGVvPHOwiU"
    "rkOLuwcaaIo3txg+WXPsTeJ29bQbmKhCWQyT4QfQGmDVNtpTkfaHqLlhDyjvLrI+rFNA/gEu6tf86AMAAA=="
)
GZ_GNU_32769 = "H4sIAAAAAAACA+3BAQEAAACAkP6v7ggKAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAGis9rbtAYAAAA=="
GZ_GNU_16384 = "H4sIAAAAAAACA+3BMQEAAADCoPVPbQwfoAAAAAAAAAAAAAAAAAAAAIC3AYbSVKsAQAAA"
GZ_GNU_16385 = "H4sIAAAAAAACA+3BMQEAAADCoPVPbQwfoAAAAAAAAAAAAAAAAAAAAIC7AUqdctYBQAAA"
GZ_GNU_BOMBA = (
    "H4sIAAAAAAACA+3BAQEAAACCIP+vbkhAAQAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA"
    "AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA"
    "AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA"
    "AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA"
    "AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA"
    "AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA"
    "AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA"
    "AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA"
    "AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA"
    "AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA"
    "AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA"
    "AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA"
    "AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA"
    "AAAAAAAAAAAAAAAAAAAAAAAArwaey3kSQEIPAA=="
)
GZ_GNU9_ABC = "H4sIAAAAAAACA0tMSgYAwkEkNQMAAAA="
GZ_GNU9_HELLO = "H4sIAAAAAAACA8tIzcnJV8hAkFwAO3yK3xIAAAA="
GZ_GNU9_TR = (
    "H4sIAAAAAAACA/NNLcpITEpUSDm8J68yUUfh6PzD2ypzUhWSwJS1wpGNR+Yf3gMSPbxc4ciGI/MOzzk67/C0w+16XAC5sbL2OwAA"
    "AA=="
)
GZ_GNU9_KEL = (
    "H4sIAAAAAAACA21T0Q6DIAx871fwa7iwSHAzEWeyff3CXZEivlQt17v2irNP4eXy+ltCfgW3h7y7T969m5Y1uRSXqN8nBDnhCeP6"
    "9t923gOdTzG7p5+2mAwJshCbwiNskXJHSPu6Ua+WFJBAwW85HieF3OgIaM8DpUYxgiZmzMyokteaqg7Cbn5RxEVeC2ynZST6JGBo"
    "tioFyInFGV/ZF7whddf1KQsh5MRapSlTPlhtltZeRY0AEIHdNE4m5Ho5bCSHdI4YfdKwC64KyhcndehiHnYPYOcEPTRGVvPHOwiU"
    "rkOLuwcaaIo3txg+WXPsTeJ29bQbmKhCWQyT4QfQGmDVNtpTkfaHqLlhDyjvLrI+rFNA/gEu6tf86AMAAA=="
)
GZ_GNU9_M32768 = (
    "H4sIAAAAAAACA+3LsQ3CQBAAwVauAhogc0AfD1xwst7Bn/sXBK7CmmSDlWbLT66K13iv2kdXdO3VZ6054ptHzux6Ro//uTrzrOMR"
    "GwiCIAiCIAiCIAiCIAiCIAiCIAiCIAiCIAiCIAiCIAiCIAiCIAiCIAiCIAiCIAiCIAiCIAiCIAiCIAiCIAiCIAiCIAiCIAiCIAiC"
    "IAiCIAiCIAiCIAiCIAiCIAiCIAjeB/4A/sPksACAAAA="
)
GZ_GNU9_R1000 = (
    "H4sIAAAAAAACAwHoAxf80DVWxjz5oXwoU8FVjo8sc0VNNXUvQRqVJrDJgaSqdvs0CN4vnCRY18dboBF0RGP7oa2KFLVZR1JwfOAD"
    "k/I+ZE9DNAJuWJDUQ/nkFVIOEuPAkpiaeVah7SN7x8jGranpOB8xOElLouuzZ2RbwKaPo7kzOf0S7oDdV+RWy9SRDwEH1azIx7bl"
    "kzHb+NhWxDSypcpEOBraPJsj8WUBV1fJJdabfat+UrFE0o54hqsgWIicjpFAJtMunqHZzWTlty3Mu6p82AbVXnexuL1cWHJTnrW3"
    "+BDRj61e59Rk7BZplW7POoFH+fhEo+SSnlP0cn5rCnxSnbHHEFQNGQSQhCVYhCmDZfHtc7xAhFLyYhjYL2iwF3bhXzOy9yzihEjF"
    "os6G4r3/zXr+HcepMZSCXFzADMK+PNRyi+jAXGW8DXGaUOsSICfUOlG/sGpmWapYtYjQVqt8bYSHCya13ITXIsQ0K9Hktf3DJPpy"
    "4Csa0qOd3yuFFA6kK990ok59tZxu19S/NkGBQa4vJoUjt7Dz1sselWcyynL/S3qrQIEmV+6Nhx5ab2SXkiqbYkpC8gWJ9puHEz2J"
    "zpmDdbmjIK/9OZ2lwFWlNPcIzbKAbgO4/1PYsHiibiKxkT69RY6SKIjovoYePh3LWqjPwlinNNrZzSe04Sz7bRJ/NqvHGhBp8JOp"
    "g7AuDgC4CuojYQwMMIyPnP85yB1C6voilbVf0Ess0hfz7T2vrAfF1C0TtsKTDzDw6fmPDHkwnLnVinUKpDQ8vi1NgjmlQnJHOee9"
    "kNpaSdnLmJkA69z6tcK7c/hOAWpXi0kW5cVeqPmdVTms3WZyEPuP/TBu56/MtcNy0SCK85plWBHp41UBpLPUQU90K0JN01XU1txI"
    "UbcEF4nN8shxPxHzin7XHxL+0tzusXegUkiqYjYpDfh5Lwgx0SSdsnr+6ZGa3XmzdsBS5lcLvr06udgvOmHX7r7qGoliDfdApo9E"
    "q1k8oQnDooxplZMie5JYtjP5tRMjuaGRlVTC2muPqnq439QoGpJc1t3AgnrR8d2a54tfmo4CDMXQvnkdK8sH4zBD3eXde6eKu/AQ"
    "nrjwAN7CCJVDJzHjD6+5bJh38l7XjJ6PsEsWOf97PHVmJyZ42T2Hkebn3d7FrV3RJEeeZq9DByJhW/rKjZS96KsWLP/jzyGJW8af"
    "tUE/weKXlGXZwc6XzdAGvxSMfoujQ36aTFTw7rZ7uw4g2t/+1ctV4G5npGbK1kP/zlWyvd0IVwgWhRkFUBy+xNboBSzjl4Om3Pg+"
    "jFBJClCwPqdsztGYDRfNwX+PGMhXkcMoYkTTFVDdzRMglgNUS3Kh1mcAT1roAwAA"
)
GZ_GNU9_TUM = (
    "H4sIAAAAAAACA2NgZGJmYWVj5+Dk4ubh5eMXEBQSFhEVE5eQlJKWkZWTV1BUUlZRVVPX0NTS1tHV0zcwNDI2MTUzt7C0sraxtbN3"
    "cHRydnF1c/fw9PL28fXzDwgMCg4JDQuPiIyKjomNi09ITEpOSU1Lz8jMys7JzcsvKCwqLiktK6+orKquqa2rb2hsam5pbWvv6Ozq"
    "7unt658wcdLkKVOnTZ8xc9bsOXPnzV+wcNHiJUuXLV+xctXqNWvXrd+wcdPmLVu3bd+xc9fuPXv37T9w8NDhI0ePHT9x8tTpM2fP"
    "nb9w8dLlK1evXb9x89btO3fv3X/w8NHjJ0+fPX/x8tXrN2/fvf/w8dPnL1+/ff/x89fvP3///WcY9f+o/0ew/wEmTAu3AAQAAA=="
)
BZ_CLI_AB = "QlpoOTFBWSZTWemT/c0AAAABADAAIAAhAIKxdyRThQkOmT/c0A=="

BASLIK = bytes.fromhex("1f8b08000000000002ff")   # sözleşmenin sabit başlığı


def _sozlesme_akisi(gnu, acik):
    """Sözleşme başlığı + GNU gzip gövdesi + bağımsız CRC-32 ve ISIZE."""
    return BASLIK + _b64c(gnu)[10:-8] + _crc32(acik).to_bytes(4, "little") + len(acik).to_bytes(4, "little")


BOS_AKIS = _b64c("H4sIAAAAAAAC/wMAAAAAAAAAAAA=")   # sözleşmenin elle hesaplanmış örneği
_ST_AB = _uye(_deflate([("stored", b"ab")]), b"ab")
_TR_DUNYA = "dünya".encode("utf-8")

# (kimlik, tür, covers, mode, giriş baytları, beklenen baytlar, BEKLENEN_MD açıklaması)
BASARI = [
    ("ornek-compress-bos", "boundary", ["compress", "compress-input-size"], "compress", b"", BOS_AKIS,
     "Sözleşme örneği: başlık `1f 8b 08 00 00 00 00 00 02 ff` + boş deflate `03 00` (BFINAL 1, BTYPE 01, blok sonu "
     "kodu 256 = 7 sıfır bit) + CRC 0 + ISIZE 0 = 20 bayt, `H4sIAAAAAAAC/wMAAAAAAAAAAAA=`. GNU gzip `-9 -n` gövdesi de "
     "`03 00`."),
    ("compress-hello", "typical", ["compress"], "compress", b"hello hello hello\n",
     _sozlesme_akisi(GZ_GNU9_HELLO, b"hello hello hello\n"),
     "18 bayt; gövde GNU gzip `-9 -n` (11 bayt), CRC-32 ve ISIZE 18."),
    ("compress-abc", "typical", ["compress"], "compress", b"abc", _sozlesme_akisi(GZ_GNU9_ABC, b"abc"),
     "`abc`: gövde 5 bayt `4b 4c 4a 06 00`, CRC-32 0x352441C2, ISIZE 3."),
    ("compress-turkce", "typical", ["compress"], "compress", TR, _sozlesme_akisi(GZ_GNU9_TR, TR),
     "UTF-8 Türkçe metin (59 bayt) bayt dizisi olarak sıkıştırılır."),
    ("compress-kelimeler", "typical", ["compress", "dynamic-huffman"], "compress", kelimeler(1000),
     _sozlesme_akisi(GZ_GNU9_KEL, kelimeler(1000)),
     "kelimeler(1000): 1.000 bayt sözcük dizisi; gövde dinamik Huffman (BTYPE 2), 268 bayt."),
    ("compress-32768", "boundary", ["compress", "compress-input-size"], "compress", metin(32768),
     _sozlesme_akisi(GZ_GNU9_M32768, metin(32768)), "metin(32768): sınırdaki 32.768 baytlık girdi geçerli."),
    ("compress-tum-baytlar", "edge", ["all-byte-values", "compress"], "compress", TUM, _sozlesme_akisi(GZ_GNU9_TUM, TUM),
     "0x00–0xFF × 4 = 1.024 bayt."),
    ("compress-sikistirilamaz", "edge", ["compress", "incompressible"], "compress", lcg(1000),
     _sozlesme_akisi(GZ_GNU9_R1000, lcg(1000)),
     "lcg(1000) sözde rastgele 1.000 bayt: gövde tek stored blok (`01 e8 03 17 fc` + 1.000 bayt)."),
    ("decompress-dinamik-gnu", "typical", ["decompress", "dynamic-huffman"], "decompress", _b64c(GZ_GNU_DINAMIK),
     kelimeler(1000), "GNU gzip `-6 -n` akışı (286 bayt, BTYPE 2, OS 3) → kelimeler(1000)."),
    ("decompress-sozlesme-abc", "typical", ["decompress"], "decompress", _sozlesme_akisi(GZ_GNU9_ABC, b"abc"), b"abc",
     "compress-abc vektörünün beklenen akışı (23 bayt) → `abc`."),
    ("decompress-bos-uye", "boundary", ["decompress", "decompress-output-size"], "decompress", BOS_AKIS, b"",
     "Sözleşme örneğinin 20 baytlık akışı → 0 bayt, `data_base64` `\"\"`."),
    ("decompress-32768", "boundary", ["decompress-output-size", "stored-block"], "decompress",
     _uye(_deflate([("stored", metin(32768))]), metin(32768)), metin(32768),
     "Elle: tek stored blok LEN 0x8000, NLEN 0x7FFF, metin(32768) → sınırdaki 32.768 bayt geçerli."),
    ("decompress-toplam-32768", "boundary", ["decompress-output-size", "multi-member"], "decompress",
     _b64c(GZ_GNU_16384) + _b64c(GZ_GNU_16384), bytes(32768),
     "İki GNU gzip üyesi, her biri 16.384 sıfır bayt → toplam 32.768 bayt geçerli."),
    ("decompress-stored", "edge", ["decompress", "stored-block"], "decompress",
     _uye(_deflate([("stored", b"Merhaba")]), b"Merhaba"), b"Merhaba",
     "Elle: `01 07 00 f8 ff` + `Merhaba`; başlık OS 255."),
    ("decompress-sabit-huffman", "edge", ["fixed-huffman", "overlapping-match"], "decompress",
     _uye(_deflate([("fixed", [97, 98, 99, (6, 3)])]), b"abcabcabc"), b"abcabcabc",
     "Elle sabit Huffman: literal a, b, c; uzunluk kodu 260 (6) + uzaklık kodu 2 (3); blok sonu → `abcabcabc`."),
    ("decompress-cok-blok", "edge", ["fixed-huffman", "multi-block", "stored-block"], "decompress",
     _uye(_deflate([("stored", b"Merhaba "), ("stored", b""), ("fixed", list(_TR_DUNYA))]), b"Merhaba " + _TR_DUNYA),
     b"Merhaba " + _TR_DUNYA,
     "Elle tek üye: stored `Merhaba ` (BFINAL 0), boş stored (LEN 0, BFINAL 0), sabit Huffman `dünya` (0xC3 0xBC 9 "
     "bitlik kodlar, BFINAL 1)."),
    ("decompress-fname-gnu", "edge", ["decompress", "header-fields"], "decompress", _b64c(GZ_GNU_FNAME), TR,
     "GNU gzip `-9 -c rapor.txt`: bayrak 0x08, FNAME `rapor.txt`, MTIME 1766102400, OS 3 → TR metni; ad ve zaman "
     "çıktıya girmez."),
    ("decompress-baslik-alanlari", "edge", ["header-fields"], "decompress",
     _uye(_deflate([("stored", b"x")]), b"x", bayrak=1, mtime=1766102400, xfl=4, os_=3,
          ekstra=b"AP\x02\x00hi", ad=b"a.txt", yorum=b"not", hcrc=True), b"x",
     "Elle: bayrak 0x1F (FTEXT, FHCRC, FEXTRA, FNAME, FCOMMENT); XLEN 6 `41 50 02 00 68 69`, FNAME `a.txt`, FCOMMENT "
     "`not`, doğru CRC16 (başlık CRC-32'sinin düşük 16 biti); XFL 4, OS 3 → `x`."),
    ("decompress-cok-uye", "edge", ["multi-member"], "decompress",
     _b64c(GZ_GNU9_ABC) + _uye(_deflate([("stored", b"")]), b"") + _uye(_deflate([("stored", b"def")]), b"def"),
     b"abcdef", "GNU gzip üyesi `abc` + elle boş üye + elle stored `def` → `abcdef`."),
    ("decompress-tum-baytlar", "edge", ["all-byte-values", "decompress"], "decompress", _b64c(GZ_GNU9_TUM), TUM,
     "GNU gzip `-9 -n` akışı → 0x00–0xFF × 4."),
]

# Biçim hataları: GNU gzip 1.12 `gzip -dc` çıkış 1 ile reddetti (oracle bağımsız).
BICIM_HATALARI = [
    ("bos-girdi", [], b"", "Boş girdi (sözleşme örneği): GNU gzip `unexpected end of file`."),
    ("crc-bozuk", [], _uye(_deflate([("stored", b"ab")]), b"ab", crc=0), "CRC-32 alanı 0: `crc error`."),
    ("isize-bozuk", [], _uye(_deflate([("stored", b"ab")]), b"ab", isize=3), "ISIZE 3 (doğrusu 2): `length error`."),
    ("kimlik-bozuk", [], _uye(_deflate([("stored", b"ab")]), b"ab", kimlik=b"\x1f\x8c"), "ID2 0x8C: `not in gzip format`."),
    ("yontem-7", [], _uye(_deflate([("stored", b"ab")]), b"ab", cm=7), "CM 7: `unknown method 7`."),
    ("ayrilmis-bit-5", ["header-fields"], _uye(_deflate([("stored", b"ab")]), b"ab", bayrak=0x20), "FLG 0x20: reddedildi."),
    ("ayrilmis-bit-6", ["header-fields"], _uye(_deflate([("stored", b"ab")]), b"ab", bayrak=0x40), "FLG 0x40: reddedildi."),
    ("ayrilmis-bit-7", ["header-fields"], _uye(_deflate([("stored", b"ab")]), b"ab", bayrak=0x80), "FLG 0x80: reddedildi."),
    ("btype-3", [], _uye(_deflate([("btype3", b"")]), b""), "BTYPE 11 (ayrılmış): `format violated`."),
    ("stored-nlen-bozuk", ["stored-block"], _uye(_deflate([("stored-nlen-bozuk", b"ab")]), b"ab"),
     "LEN 2, NLEN 0xFFFE (doğrusu 0xFFFD): `format violated`."),
    ("uzaklik-asimi", ["fixed-huffman"], _uye(_deflate([("fixed", [97, (3, 4)])]), b"aaaa"),
     "Sabit Huffman: 1 bayt üretilmişken uzaklık 4 → çözülemez; GNU gzip `crc error` ile reddetti."),
    ("kesik-son-bayt", [], _ST_AB[:-1], "ISIZE'nin son baytı eksik: `unexpected end of file`."),
    ("yalniz-baslik", [], _ST_AB[:10], "Yalnız 10 baytlık başlık: `unexpected end of file`."),
    ("ikinci-uye-kesik", ["multi-member"], _ST_AB + b"\x1f\x8b", "Geçerli üye + `1f 8b`: ikinci üye kesik."),
    ("fname-sonlanmamis", ["header-fields"], bytes.fromhex("1f8b08080000000000ff") + b"abc",
     "FNAME bayrağı açık, ad NUL ile bitmeden girdi bitiyor."),
    ("fextra-kisa", ["header-fields"], bytes.fromhex("1f8b08040000000000ff") + b"\x10\x00ab", "XLEN 16, yalnız 2 bayt var."),
    ("ikinci-uye-crc", ["multi-member"], _ST_AB + _uye(_deflate([("stored", b"cd")]), b"cd", crc=1),
     "Birinci üye geçerli, ikinci üyenin CRC-32'si 1: kısmi sonuç yok."),
    ("zlib-sarmal", [], bytes.fromhex("789c4b4c0200012600c4"), "zlib (RFC 1950) sarmalı `ab`: `not in gzip format`."),
    ("bzip2-verisi", [], _b64c(BZ_CLI_AB), "bzip2 akışı (`BZh9`): `not in gzip format`."),
]


def _gir(mode, veri):
    return {"mode": mode, "data_base64": _b64(veri)}


def _bad(kimlik, covers, girdi, oracle="sozlesme"):
    return {"id": kimlik, "case": "invalid", "covers": covers, "oracle": oracle, "input": girdi}


def _sha(veri):
    return hashlib.sha256(veri).hexdigest()


def _md():
    s = ["# Önceden belirlenmiş beklenen sonuçlar", "",
         "Başarı vektörlerinde beklenen `data_base64` aşağıdaki baytların RFC 4648 §4 Base64'üdür. compress için "
         "beklenen = sözleşme başlığı `1f 8b 08 00 00 00 00 00 02 ff` + GNU gzip 1.12 `-9 -n` deflate gövdesi + "
         "CRC-32 + ISIZE (küçük sonlu). decompress için beklenen, akışa konan özgün veridir. Veri üreticileri: "
         "metin(n) = `Beceri Fabrikasi sikistirma denemesi; satir satir metin. ` tekrarının ilk n baytı; "
         "kelimeler(n) = 12 sözcükten LCG (x ← 1103515245x + 12345 mod 2³¹, tohum 7) ile seçilen dizinin ilk n baytı; "
         "lcg(n) = aynı LCG (tohum 20261219) ile (x >> 16) & 0xFF baytları.", "",
         "Varsayımlar: yok. Yalnız sözleşmede yazılı olan sınandı; FHCRC değerinin yanlış olması (sözleşme \"atlanır\" "
         "diyor, denetlenip denetlenmeyeceği yazılı değil) vektöre konmadı.", ""]
    for kimlik, _c, _cv, mode, giris, beklenen, aciklama in BASARI:
        s += [f"## {kimlik}", "", aciklama, "",
              f"mode `{mode}`; girdi {len(giris)} bayt (SHA-256 `{_sha(giris)}`); beklenen {len(beklenen)} bayt "
              f"(SHA-256 `{_sha(beklenen)}`).", ""]
        if len(beklenen) <= 64:
            s += [f"Beklenen bayt (onaltılık): `{beklenen.hex()}`.", ""]
    for kimlik, _cv, giris, aciklama in BICIM_HATALARI:
        s += [f"## {kimlik}", "", f"decompress, girdi {len(giris)} bayt: {aciklama} Beklenen INVALID_INPUT, çıkış 2.",
              ""]
    s += ["## Sözleşme retleri", "",
          "Geçerli akıştan sonra `00` (sözleşme örneği), `00 00 00 00` ya da `x`; açılan çıktı 32.769 bayt (tek üye, iki "
          "üye toplamı) ve 1.000.000 baytlık bomba; 32.769 baytlık compress girdisi; mode `zip`, `Compress`, `\"\"`, "
          "null, 1; eksik ya da fazla alan, yanlış tip; kanonik olmayan, boşluklu, satır sonlu, dolgusuz ya da URL "
          "alfabeli Base64 → INVALID_INPUT, çıkış 2.", ""]
    return "\n".join(s)


BEKLENEN_MD = _md()

VEKTORLER = [
    {"id": k, "case": c, "covers": cv, "oracle": k, "input": _gir(mode, giris), "expected": {"data_base64": _b64(b)}}
    for k, c, cv, mode, giris, b, _a in BASARI
] + [
    _bad(k, cv, _gir("decompress", giris), oracle=k) for k, cv, giris, _a in BICIM_HATALARI
] + [
    _bad("sondaki-00", [], _gir("decompress", _ST_AB + b"\x00")),
    _bad("sondaki-dort-sifir", [], _gir("decompress", _ST_AB + b"\x00" * 4)),
    _bad("sondaki-cop", [], _gir("decompress", _ST_AB + b"x")),
    _bad("decompress-32769", ["decompress-output-size"], _gir("decompress", _b64c(GZ_GNU_32769))),
    _bad("decompress-toplam-32769", ["decompress-output-size", "multi-member"],
         _gir("decompress", _b64c(GZ_GNU_16384) + _b64c(GZ_GNU_16385))),
    _bad("decompress-bomba", ["decompress-output-size"], _gir("decompress", _b64c(GZ_GNU_BOMBA))),
    _bad("compress-32769", ["compress-input-size"], _gir("compress", metin(32769))),
    _bad("mode-zip", [], {"mode": "zip", "data_base64": ""}),
    _bad("mode-buyuk-harf", [], {"mode": "Compress", "data_base64": "YWJj"}),
    _bad("mode-bos", [], {"mode": "", "data_base64": "YWJj"}),
    _bad("mode-null", [], {"mode": None, "data_base64": "YWJj"}),
    _bad("mode-sayi", [], {"mode": 1, "data_base64": "YWJj"}),
    _bad("mode-eksik", [], {"data_base64": "YWJj"}),
    _bad("data-eksik", [], {"mode": "compress"}),
    _bad("bos-nesne", [], {}),
    _bad("fazla-alan", [], {"mode": "compress", "data_base64": "YWJj", "level": 9}),
    _bad("data-tip", [], {"mode": "compress", "data_base64": 123}),
    _bad("b64-kanonik-degil", [], {"mode": "compress", "data_base64": "aGl="}),
    _bad("b64-kanonik-degil-decompress", [], {"mode": "decompress", "data_base64": "H4sIAAAAAAAC/wMAAAAAAAAAAAB="}),
    _bad("b64-bosluk", [], {"mode": "compress", "data_base64": "YW Jj"}),
    _bad("b64-satir-sonu", [], {"mode": "compress", "data_base64": "YWJj\n"}),
    _bad("b64-dolgusuz", [], {"mode": "compress", "data_base64": "aGk"}),
    _bad("b64-url-alfabesi", [], {"mode": "compress", "data_base64": "-_8="}),
]
