"""KUDÜS: bz2-sikistir-ac 0.1.0 test tanımı.

Beklenenler beceri koşusundan önce sabitlendi; beceri kodu ve Python `bz2` modülü kullanılmaz.

- decompress başarı vektörleri: beklenen çıktı, akışa konan bilinen özgün veridir. Girdi akışları ya bu dosyadaki
  ayrı, küçük bzip2 1.0 yazıcısıyla (`_bz2`: BWT, MTF/RLE2, iki eş Huffman tablosu, bzip2 CRC-32; bir ya da daha
  çok blok) kurulur ya da bzip2 1.0.8 komut satırının bir kez üretip burada Base64 olarak dondurulan çıktısıdır.
- compress: boş girdinin 14 baytlık akışı sözleşmedeki elle hesaplı örnektir (bağımsız). Boş olmayan girdilerin
  beklenen baytları sözleşmenin tanımladığı libbzip2 1.0.8 çağrısının (`BZh9`) çıktısıdır: oracle `sozlesme`.
  Bağımsız bir bzip2 kodlayıcısı yok; karalamada bu baytların `bzip2 -9 -c` ile aynı olduğu ve `bzip2 -dc` ile
  özgün veriye döndüğü sınandı (aynı kitaplık, bağımsız kanıt sayılmaz).
- geçersiz vektörlerin hepsi `sozlesme` oracle'ıdır.
"""

import hashlib

AD = "bz2-sikistir-ac"
SURUM = "0.1.0"
GOMULU = []
DOGRULUK = "kismi"
ACIKLAMA = ("Compress data to a single bzip2 stream at block size level 9 or decompress one or more concatenated "
            "bzip2 streams, rejecting trailing bytes, bad CRCs and output over 32768 bytes.")
GOVDE = (
    "Veriyi bzip2 biçiminde sıkıştırır ya da bzip2 verisini açar. Biçim: bzip2 1.0 biçimi (Julian Seward). Python "
    "3.12 standart kütüphanesi.\n\n"
    "Girdi: `{\"mode\": \"compress\"|\"decompress\", \"data_base64\": Base64}`; iki alan zorunlu.\n\n"
    "- Base64: RFC 4648 §4 standart alfabe, `=` dolgulu, boşluk ve satır sonu yok; kanonik olmalı (çözülüp yeniden "
    "kodlanınca aynı metin). Değilse girdi geçersizdir. `\"\"` 0 bayttır.\n"
    "- Boyut: `compress` girdisi ve `decompress` çıktısı en çok 32.768 bayttır. Açılan veri bu sınırı geçtiği anda "
    "girdi geçersizdir (açma sürdürülmez).\n"
    "- `compress`: tek bzip2 akışı, blok boyutu düzeyi 9 (`BZh9`), libbzip2 ile (Python `bz2.compress(veri, 9)`).\n"
    "- `decompress`: girdi bir ya da daha çok tam bzip2 akışının art arda dizilişidir; çıktı akışların açılmış "
    "içeriklerinin sırayla birleşimidir. Son akıştan sonra tek bayt bile (sıfır dolgu dahil) kalırsa, akış kesikse, "
    "sağlama (CRC) tutmazsa ya da girdi boşsa geçersizdir.\n"
    "- Çıktı: `{\"ok\":true,\"result\":{\"data_base64\": Base64}}`.\n\n"
    "Kurala uymayan tek bir alan bütün girdiyi INVALID_INPUT yapar; kısmi sonuç yoktur. Başka alan yok. "
    "Belirlenimlilik: zaman, saat dilimi, dosya adı ya da sistem bilgisi çıktıya girmez. `decompress` her ortamda "
    "aynı çıktıyı verir. `compress` baytları libbzip2’ye bağlıdır (bu ortamda 1.0.8; biçim 1.0 sürümünden beri "
    "değişmedi).")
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
UCLAR = ["all-byte-values", "block-size-level", "byte-runs", "empty-stream", "multi-block", "multi-stream"]
KAPSAM = {
    "compress": "Tek akış `BZh9`; sözleşme örneği boş girdi (14 bayt).",
    "decompress": "Bir ya da daha çok bzip2 akışı açılır; elle kurulmuş ve bzip2 1.0.8 akışları.",
    "compress-input-size": "0 ve 32.768 baytlık compress girdisi geçerli; 32.769 bayt INVALID_INPUT.",
    "decompress-output-size": "Açılan 0 ve 32.768 bayt geçerli (tek akış ve iki akış toplamı); 32.769 bayt (tek akış, "
                              "iki akış toplamı) ve 1.000.000 baytlık bomba INVALID_INPUT.",
    "all-byte-values": "0x00–0xFF baytlarının hepsi: elle kurulmuş 256 sembollü blok açılır; compress 1.024 bayt.",
    "block-size-level": "`BZh1` akışı ve `BZh9` + `BZh1` art arda açılır; düzey karakteri `0` INVALID_INPUT.",
    "byte-runs": "4–255 baytlık koşular (RLE1) ve 300 baytlık koşu sıkıştırılır ve açılır.",
    "empty-stream": "Bloksuz 14 baytlık akış `\"\"` verir; çok akışın ortasında da yer alabilir.",
    "multi-block": "Elle kurulmuş, iki bloklu tek akış: birleşik CRC iki bloktan hesaplanır.",
    "multi-stream": "Art arda akışlar birleştirilir; ikinci akışın kusuru bütün girdiyi geçersiz yapar.",
}
KAPSANMAYAN = (
    "Kapsanmayan (doğruluk düzeyi `kismi`): boş girdi dışındaki compress başarı vektörlerinin beklenen baytları "
    "sözleşmenin tanımladığı libbzip2 1.0.8 çağrısından alınmıştır (oracle `contract`); bağımsız bir bzip2 "
    "kodlayıcısıyla bayt kıyası yapılamadı. Bu vektörler `compress`, `compress-input-size`, `all-byte-values` ve "
    "`byte-runs` kimliklerinde sözleşme kıyasıdır; aynı kimliklerin decompress yönü bağımsızdır. Geçersiz "
    "vektörler sözleşme kıyasıdır (bağımsız bir bzip2 çözücüsü yok).")
ORNEK_GECERLI = "ornek-compress-bos"
ORNEK_GECERSIZ = "mode-zip"
OGRETI = ("bzip2 veriyi bloklara böler; her blokta Burrows–Wheeler dönüşümü, öne taşıma ve sıfır koşusu kodlaması, "
          "sonra Huffman kodlaması yapılır. Her blok kendi CRC'sini, akış sonu da blok CRC'lerinden döndürülerek "
          "birleştirilmiş CRC'yi taşır. Açarken her akış sonuna dek okunur ve sağlamalar sınanır, son akıştan sonra "
          "hiçbir bayt kalmamalıdır.")
KAYNAK = (
    "Görev kaynağı: Linear belgesi \"Beceri kataloğu — açık küçük LLM’ler, PDF siteleri ve arşiv uygulamaları "
    "(19 Ara 2026)\", işlev 39 (\"GZ / BZ2 / XZ sıkıştır ve aç\"; usta kararı 2026-12-19: üç ayrı paket). Biçim "
    "referansı: bzip2 1.0 biçimi (Julian Seward, bzip2 1.0.8 kaynak belgeleri); Base64 RFC 4648 §4.\n\n"
    "Bağımsız kıyas: decompress girdileri test tanımındaki ayrı bzip2 yazıcısıyla (BWT, MTF/RLE2, iki eş kanonik "
    "Huffman tablosu, bzip2 CRC-32 bit bit, bir ya da iki blok) kuruldu ya da bzip2 1.0.8 komut satırıyla bir kez "
    "üretilip Base64 sabiti olarak dondu; beklenen çıktı bilinen özgün veridir. Boş compress akışı sözleşmedeki "
    "elle hesaplı örnektir (`BZh9` + `17 72 45 38 50 90` + CRC 0). Diğer compress beklenenleri sözleşme kıyasıdır "
    "(libbzip2 1.0.8 `BZh9`; `bzip2 -9 -c` ile aynı ve `bzip2 -dc` ile özgün veriye dönüyor).")


# ---- bağımsız yardımcılar (bz2, base64 modülleri kullanılmaz) -------------------------------------------------------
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


def _crc_bz(veri):
    """bzip2 CRC-32: polinom 0x04C11DB7, yansıtmasız (en anlamlı bit önce), başlangıç ve son XOR 0xFFFFFFFF."""
    c = 0xFFFFFFFF
    for b in veri:
        c ^= b << 24
        for _ in range(8):
            c = ((c << 1) ^ 0x04C11DB7) & 0xFFFFFFFF if c & 0x80000000 else (c << 1) & 0xFFFFFFFF
    return c ^ 0xFFFFFFFF


class _Bit:
    """bzip2 bit akışı: en anlamlı bit önce."""

    def __init__(self):
        self.bitler = []

    def yaz(self, deger, n):
        self.bitler += [(deger >> i) & 1 for i in range(n - 1, -1, -1)]

    def baytlar(self):
        b = self.bitler + [0] * (-len(self.bitler) % 8)
        return bytes(sum(b[i + k] << (7 - k) for k in range(8)) for i in range(0, len(b), 8))


def _blok(w, veri, crc):
    """Bir blok: 4'lü bayt koşusu olmayan ve periyodik olmayan veri (RLE1 gerekmez, BWT başlangıcı tek)."""
    n = len(veri)
    assert n and not any(veri[i:i + 4] == veri[i:i + 1] * 4 for i in range(n))
    assert len({veri[i:] + veri[:i] for i in range(n)}) == n
    donus = sorted(range(n), key=lambda i: veri[i:] + veri[:i])
    son = bytes(veri[(i - 1) % n] for i in donus)          # BWT son sütunu
    orig = donus.index(0)
    kullanilan = sorted(set(veri))
    liste, semboller, sifir = list(kullanilan), [], 0

    def sifir_kos(k):                                       # RUNA = 0, RUNB = 1 (iki tabanlı birebir)
        z = k - 1
        while True:
            semboller.append(1 if z & 1 else 0)
            if z < 2:
                break
            z = (z - 2) // 2

    for b in son:                                           # öne taşıma; MTF değeri j → sembol j + 1
        j = liste.index(b)
        if j == 0:
            sifir += 1
            continue
        if sifir:
            sifir_kos(sifir)
            sifir = 0
        semboller.append(j + 1)
        liste.insert(0, liste.pop(j))
    if sifir:
        sifir_kos(sifir)
    alfabe = len(kullanilan) + 2
    semboller.append(alfabe - 1)                            # EOB
    k = (alfabe - 1).bit_length()                           # tam kanonik kod: kısa = 2^k − alfabe sembol k − 1 bit
    kisa = 2 ** k - alfabe
    uzunluk = [k - 1] * kisa + [k] * (alfabe - kisa)
    kod, v = {}, 0
    for L in range(1, 21):
        for s in range(alfabe):
            if uzunluk[s] == L:
                kod[s] = (v, L)
                v += 1
        v <<= 1
    w.yaz(0x314159265359, 48)
    w.yaz(crc, 32)
    w.yaz(0, 1)                                             # rastgeleleştirilmemiş
    w.yaz(orig, 24)
    gruplar = sorted({b >> 4 for b in kullanilan})
    w.yaz(sum(1 << (15 - g) for g in gruplar), 16)
    for g in gruplar:
        w.yaz(sum(1 << (15 - (b & 15)) for b in kullanilan if b >> 4 == g), 16)
    secici = (len(semboller) + 49) // 50
    w.yaz(2, 3)                                             # 2 tablo
    w.yaz(secici, 15)
    for _ in range(secici):
        w.yaz(0, 1)                                         # her seçici tablo 0 (MTF 0)
    for _ in range(2):
        cur = uzunluk[0]
        w.yaz(cur, 5)
        for s in range(alfabe):
            while cur < uzunluk[s]:
                w.yaz(0b10, 2)
                cur += 1
            while cur > uzunluk[s]:
                w.yaz(0b11, 2)
                cur -= 1
            w.yaz(0, 1)
    for s in semboller:
        w.yaz(*kod[s])


def _bz2(bloklar, duzey=9, blok_crc=None, birlesik_crc=None):
    """Elle bzip2 akışı: bloklar, akış sonu imzası `17 72 45 38 50 90`, birleşik CRC, bayta dolgu."""
    w = _Bit()
    birlesik = 0
    for i, veri in enumerate(bloklar):
        crc = _crc_bz(veri)
        birlesik = (((birlesik << 1) | (birlesik >> 31)) & 0xFFFFFFFF) ^ crc
        _blok(w, veri, crc if blok_crc is None or i != len(bloklar) - 1 else blok_crc)
    w.yaz(0x177245385090, 48)
    w.yaz(birlesik if birlesik_crc is None else birlesik_crc, 32)
    return b"BZh" + bytes([48 + duzey]) + w.baytlar()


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


def kosu():
    return b"a" * 300 + b"bbbb" + b"c" * 3 + b"d" * 255 + b"e" * 256 + b"son\n"


TUM = bytes(range(256)) * 4
TR = "Merhaba dünya, şöyle böyle; ığüşöç İĞÜŞÖÇ.\n".encode("utf-8")
ELLE = b"Kudus testi: bzip2 elle\n"

# ---- bzip2 1.0.8 komut satırı çıktıları, bir kez üretilip donduruldu (Base64) --------------------------------------
# BZ_CLI_METIN: `bzip2 -9 -c` ← kelimeler(1000); _TR ← TR; _KOSU ← kosu(); _L1: `bzip2 -1 -c` ← metin(3000)
# BZ_CLI_AB: `-9` ← ab; BZ_CLI_CD: `-1` ← cd; BZ_CLI_ABC / _HELLO / _TUM / _M32768: `-9` ← abc, hello hello hello\n,
# TUM, metin(32768); BZ_CLI_Z32769 / _Z16384 / _Z16385 / _BOMBA: `-9` ← 32.769 / 16.384 / 16.385 / 1.000.000 sıfır
BZ_CLI_METIN = (
    "QlpoOTFBWSZTWfjfu+AAANFRgAAQQAA7b58wMAFCwhFT/I0NVDRo0CFKmRkNAAUpUj0ekaaJocvnb4546OoXUq+ouEGLjCY3I3KC"
    "aTa0U9kBTcl2jFXMiRhOy1dkRcF5bQi5EGGdRkFGgUaB3Q7qRbOuVDyCzTjcV4qzlXPTTptma4UwVRU3hTyDwHBUj7VlXTJcU8Bu"
    "j0HNPBew/EeZbjvmZMxeqXVDaT2PkvlOS7ayszMZi6S5p/I2k5l9FpGpby1bsHFNkbU6h2p3G8uB9o1O8UUGI/lN+dJVUEklERKa"
    "6rQcKWRSWgGBk0bI9RD+LuSKcKEh8b93wA=="
)
BZ_CLI_TR = (
    "QlpoOTFBWSZTWSM8bs8AAATd/AAQQAUACAACNkUQIACAAQWAgGEEDgAgAFRQADQADQanqmmajRjSA9Jo/VOkR6wSSzjsKCaxDSsw"
    "u7GCDkQXDxhC9ix+GxBNP4u5IpwoSBGeN2eA"
)
BZ_CLI_KOSU = "QlpoOTFBWSZTWYn6CCcAAAPRgMAQACA+AYgAAAggACI01NoJhA0DQi0zaiIEzQsVjO/9OI8LuSKcKEhE/QQTgA=="
BZ_CLI_L1 = (
    "QlpoMTFBWSZTWe/Pf+QAAOudgEABAAgRAD4rHAAwANsBQ00wACaqTSDTTT0gUqUaYEwYJbyWcl0JfiX2S6JYks1J+ScJPyTVScJN"
    "JPKT6k4SaSaSfFJ0k4kmEmEnapOUnUk3ScpOaTNJskxUmEnaTZJmpOkm6TZJlJtSZqT2k/i7kinChId+e/8g"
)
BZ_CLI_AB = "QlpoOTFBWSZTWemT/c0AAAABADAAIAAhAIKxdyRThQkOmT/c0A=="
BZ_CLI_CD = "QlpoMTFBWSZTWVPnLnAAAAABAAwAIAAhAIKxdyRThQkFPnLnAA=="
BZ_CLI_ABC = "QlpoOTFBWSZTWWSMu3MAAAABADgAIAAhmBmEYXckU4UJBkjLtzA="
BZ_CLI_HELLO = "QlpoOTFBWSZTWeW18wkAAARRAAAQQAACRKAAIbUYDAKQacKjC7kinChIctr5hIA="
BZ_CLI_TUM = (
    "QlpoOTFBWSZTWeWjwewAAAH/////////////////////////////////////////////wAIcAAEmAAmAAJgAAAAAAAAAAAAAAAAA"
    "AAAAAAAAAAAAAAAAAAAAkwAEwABMAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAEmAAmAAJgAAAAAAAAAAAAAAAAAAAAAAAAAA"
    "AAAAAAAAAAAFVVQEwEwAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAD+kBIEQMghBT/iDEHIQQkhRCyGH/kNIcQ8iBESJETI"
    "oRUixFyMEZI0RsjhHSPEfJASEkRIySElJMSclBKSVErJYS0lxLyYExJkTMmhNSbE3JwTknROyeE9J8T8oBQShFDKIUUoxRykFJKU"
    "UsphTSnFPKgVEqRUyqFVKsVcrBWStFbK4V0rxXywFhLEWMshZSzFnLQWktRay2FtLcW8uBcS5FzLoXUuxdy8F5L0XsvhfS/F/MAY"
    "EwRgzCGFMMYcxBiTFGLMYY0xxjzIGRMkZMyhlTLGXMwZkzRmzOGdM8Z80BoTRGjNIaU0xpzUGpNUas1hrTXGvNgbE2RszaG1Nsbc"
    "3BuTdG7N4b03xvzgHBOEcM4hxTjHHOQck5RyzmHNOcc86B0TpHTOodU6x1zsHZO0ds7h3TvHfPAeE8R4zyHlPMec9B6T1HrPYe09"
    "x7z4HxPkfM+h9T7H3Pwfk/R+z+H9P8LuSKcKEhy0eD2A"
)
BZ_CLI_M32768 = (
    "QlpoOTFBWSZTWfCgTywACzmdgEABAAgRAD4rHAAwAVgAUNNMABQ00wACaqEg00xGIFXXAFXoCrKBV4Aq0BV1AqwBV5gKugKtwKug"
    "Ku4CrcCrsCryBV9Aq3Aq7Aq7Aq+IFXIFW8BVgCrAFX4gVcAVcwFWwFXAFXECrUCrIFWICrAFX4CrIFWoCrkCrYCrIFWgKswKtQFX"
    "sCr+LuSKcKEh4UCeWA=="
)
BZ_CLI_Z32769 = "QlpoOTFBWSZTWTVvbbcAAEBAgMAAAAIACCAAMMwFU2pAKOA8XckU4UJA1b223A=="
BZ_CLI_Z16384 = "QlpoOTFBWSZTWWFLKtUAACBIAMAAAAQACCAAMMwFU2pAUcDxdyRThQkGFLKtUA=="
BZ_CLI_Z16385 = "QlpoOTFBWSZTWVK5TmsAACBIAMAAAAIACCAAMMwFU2pAUcDxdyRThQkFK5TmsA=="
BZ_CLI_BOMBA = "QlpoOTFBWSZTWXnTnkgAB6jAQMAAAAIACCAAMMwJqmmVJDapSQ8XckU4UJB5055I"

BOS_AKIS = _b64c("QlpoORdyRThQkAAAAAA=")   # sözleşmenin elle hesaplanmış örneği
GZ_BOS = _b64c("H4sIAAAAAAAC/wMAAAAAAAAAAAA=")
_AB = _b64c(BZ_CLI_AB)
_CD = _b64c(BZ_CLI_CD)
_ABC_AKIS = _b64c(BZ_CLI_ABC)


def _bayt_cevir(veri, konum):
    return veri[:konum] + bytes([veri[konum] ^ 0x01]) + veri[konum + 1:]


# (kimlik, tür, covers, mode, giriş baytları, beklenen baytlar, oracle, BEKLENEN_MD açıklaması)
BASARI = [
    ("ornek-compress-bos", "boundary", ["compress", "compress-input-size"], "compress", b"", BOS_AKIS, "ornek-compress-bos",
     "Sözleşme örneği: `BZh9` + akış sonu imzası `17 72 45 38 50 90` + birleşik CRC 0 = 14 bayt, "
     "`QlpoORdyRThQkAAAAAA=`. Bloksuz akış; elle hesaplı."),
    ("compress-hello", "typical", ["compress"], "compress", b"hello hello hello\n", _b64c(BZ_CLI_HELLO), "sozlesme", ""),
    ("compress-abc", "typical", ["compress"], "compress", b"abc", _ABC_AKIS, "sozlesme", ""),
    ("compress-turkce", "typical", ["compress"], "compress", TR, _b64c(BZ_CLI_TR), "sozlesme", ""),
    ("compress-kelimeler", "typical", ["compress"], "compress", kelimeler(1000), _b64c(BZ_CLI_METIN), "sozlesme", ""),
    ("compress-32768", "boundary", ["compress", "compress-input-size"], "compress", metin(32768), _b64c(BZ_CLI_M32768),
     "sozlesme", ""),
    ("compress-tum-baytlar", "edge", ["all-byte-values", "compress"], "compress", TUM, _b64c(BZ_CLI_TUM), "sozlesme", ""),
    ("compress-kosular", "edge", ["byte-runs", "compress"], "compress", kosu(), _b64c(BZ_CLI_KOSU), "sozlesme", ""),
    ("decompress-elle", "typical", ["decompress"], "decompress", _bz2([ELLE]), ELLE, "decompress-elle",
     "Elle tek blok `BZh9`: veri `Kudus testi: bzip2 elle\\n` (24 bayt, 15 ayrı bayt, alfabe 17), BWT + MTF/RLE2, iki "
     "eş tablo (tam kanonik kod: 15 sembol 4 bit, 2 sembol 5 bit), blok CRC = birleşik CRC."),
    ("decompress-kelimeler", "typical", ["decompress"], "decompress", _b64c(BZ_CLI_METIN), kelimeler(1000),
     "decompress-kelimeler", "bzip2 1.0.8 `-9` akışı (250 bayt) → kelimeler(1000)."),
    ("decompress-sozlesme-abc", "typical", ["decompress"], "decompress", _ABC_AKIS, b"abc", "decompress-sozlesme-abc",
     "compress-abc vektörünün beklenen akışı (38 bayt) → `abc`."),
    ("decompress-bos-akis", "boundary", ["decompress-output-size", "empty-stream"], "decompress", BOS_AKIS, b"",
     "decompress-bos-akis", "Sözleşme örneğinin 14 baytlık bloksuz akışı → 0 bayt, `data_base64` `\"\"`."),
    ("decompress-32768", "boundary", ["decompress", "decompress-output-size"], "decompress", _b64c(BZ_CLI_M32768),
     metin(32768), "decompress-32768", "bzip2 1.0.8 `-9` akışı (163 bayt) → metin(32768): sınırdaki 32.768 bayt geçerli."),
    ("decompress-toplam-32768", "boundary", ["decompress-output-size", "multi-stream"], "decompress",
     _b64c(BZ_CLI_Z16384) * 2, bytes(32768), "decompress-toplam-32768",
     "İki akış, her biri 16.384 sıfır bayt → toplam 32.768 bayt geçerli."),
    ("decompress-duzey-1", "edge", ["block-size-level"], "decompress", _b64c(BZ_CLI_L1), metin(3000),
     "decompress-duzey-1", "`BZh1` (bzip2 -1) akışı → metin(3000)."),
    ("decompress-kosular", "edge", ["byte-runs"], "decompress", _b64c(BZ_CLI_KOSU), kosu(), "decompress-kosular",
     "bzip2 `-9` akışı → 300 × a, bbbb, ccc, 255 × d, 256 × e, `son\\n` (822 bayt; 255 baytı aşan koşu iki RLE1 koşusuna bölünür)."),
    ("decompress-cok-akis", "edge", ["block-size-level", "empty-stream", "multi-stream"], "decompress",
     _AB + BOS_AKIS + _CD, b"abcd", "decompress-cok-akis",
     "`BZh9` akışı `ab` + bloksuz 14 baytlık akış + `BZh1` akışı `cd` → `abcd`."),
    ("decompress-cok-blok", "edge", ["multi-block"], "decompress", _bz2([b"ilk blok: Kudus\n", b"ikinci blok: hakem\n"]),
     b"ilk blok: Kudus\nikinci blok: hakem\n", "decompress-cok-blok",
     "Elle tek akış, iki blok (bit hizasız ardışık); birleşik CRC = rotl1(CRC₁) ⊕ CRC₂."),
    ("decompress-elle-tum-baytlar", "edge", ["all-byte-values"], "decompress", _bz2([bytes(range(256))]),
     bytes(range(256)), "decompress-elle-tum-baytlar",
     "Elle tek blok: 0x00–0xFF (256 ayrı bayt, 16 dolu eşlem grubu, alfabe 258; 254 sembol 8 bit, 4 sembol 9 bit)."),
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
         "decompress için akışa konan özgün veri, boş compress için sözleşmenin elle hesaplı 14 baytlık akışı. Veri "
         "üreticileri: metin(n) = `Beceri Fabrikasi sikistirma denemesi; satir satir metin. ` tekrarının ilk n baytı; "
         "kelimeler(n) = 12 sözcükten LCG (x ← 1103515245x + 12345 mod 2³¹, tohum 7) ile seçilen dizinin ilk n baytı.",
         "",
         "Elle akış tarifi: `BZh` + düzey; her blok `31 41 59 26 53 59` + blok CRC + rastgele biti 0 + 24 bit "
         "origPtr + 16 bitlik grup eşlemi + dolu grupların 16 bitlik eşlemleri + 3 bit tablo sayısı (2) + 15 bit "
         "seçici sayısı ⌈sembol/50⌉ + seçiciler (tek 0 biti) + iki eş uzunluk tablosu (5 bit başlangıç, ±1 adımları) + "
         "semboller; sonda `17 72 45 38 50 90` + birleşik CRC + bayta sıfır dolgu. CRC: polinom 0x04C11DB7, "
         "yansıtmasız, başlangıç/son XOR 0xFFFFFFFF.", "",
         "Varsayımlar: yok. Sözleşme kıyası vektörleri (compress, boş girdi dışında) bu belgede yoktur; beklenenleri "
         "libbzip2 1.0.8 `BZh9` çıktısıdır.", ""]
    for kimlik, _c, _cv, mode, giris, beklenen, oracle, aciklama in BASARI:
        if oracle == "sozlesme":
            continue
        s += [f"## {kimlik}", "", aciklama, "",
              f"mode `{mode}`; girdi {len(giris)} bayt (SHA-256 `{_sha(giris)}`); beklenen {len(beklenen)} bayt "
              f"(SHA-256 `{_sha(beklenen)}`).", ""]
        if len(beklenen) <= 64:
            s += [f"Beklenen bayt (onaltılık): `{beklenen.hex()}`.", ""]
    s += ["## Sözleşme retleri", "",
          "Boş girdi; geçerli akıştan sonra `00` (sözleşme örneği), `00 00 00 00`, `x` ya da yarım `BZ`/`BZh9`; "
          "kesik akış; blok CRC ya da birleşik CRC tutmuyor; düzey karakteri `0`; `BZh` imzası bozuk; gzip verisi; "
          "açılan çıktı 32.769 bayt (tek akış, iki akış toplamı) ve 1.000.000 baytlık bomba; 32.769 baytlık compress "
          "girdisi; mode ve Base64 kural dışı → INVALID_INPUT, çıkış 2.", ""]
    return "\n".join(s)


BEKLENEN_MD = _md()

VEKTORLER = [
    {"id": k, "case": c, "covers": cv, "oracle": o, "input": _gir(mode, giris), "expected": {"data_base64": _b64(b)}}
    for k, c, cv, mode, giris, b, o, _a in BASARI
] + [
    _bad("bos-girdi", [], {"mode": "decompress", "data_base64": ""}),
    _bad("sondaki-00", [], _gir("decompress", _ABC_AKIS + b"\x00")),
    _bad("sondaki-dort-sifir", [], _gir("decompress", _ABC_AKIS + b"\x00" * 4)),
    _bad("sondaki-cop", [], _gir("decompress", _ABC_AKIS + b"x")),
    _bad("bos-akis-sonrasi-00", ["empty-stream"], _gir("decompress", BOS_AKIS + b"\x00")),
    _bad("kesik-son-bayt", [], _gir("decompress", _ABC_AKIS[:-1])),
    _bad("kesik-yarida", [], _gir("decompress", _ABC_AKIS[:20])),
    _bad("yalniz-baslik", [], _gir("decompress", b"BZh9")),
    _bad("kesik-imza", [], _gir("decompress", b"BZh9\x17\x72\x45")),
    _bad("ikinci-akis-yarim-imza", ["multi-stream"], _gir("decompress", _ABC_AKIS + b"BZ")),
    _bad("ikinci-akis-yalniz-baslik", ["multi-stream"], _gir("decompress", _ABC_AKIS + b"BZh9")),
    _bad("blok-crc-bozuk", [], _gir("decompress", _bayt_cevir(_ABC_AKIS, 10))),
    _bad("blok-crc-bozuk-elle", [], _gir("decompress", _bz2([ELLE], blok_crc=_crc_bz(ELLE) ^ 1))),
    _bad("birlesik-crc-bozuk-elle", [], _gir("decompress", _bz2([ELLE], birlesik_crc=_crc_bz(ELLE) ^ 1))),
    _bad("birlesik-crc-bozuk-bos", ["empty-stream"], _gir("decompress", BOS_AKIS[:-1] + b"\x01")),
    _bad("ikinci-blok-crc-bozuk", ["multi-block"],
         _gir("decompress", _bz2([b"ilk blok: Kudus\n", b"ikinci blok: hakem\n"], blok_crc=1))),
    _bad("ikinci-akis-crc-bozuk", ["multi-stream"], _gir("decompress", _AB + _bayt_cevir(_CD, 10))),
    _bad("duzey-0", ["block-size-level"], _gir("decompress", b"BZh0" + BOS_AKIS[4:])),
    _bad("imza-bozuk", [], _gir("decompress", b"BZx9" + BOS_AKIS[4:])),
    _bad("gzip-verisi", [], _gir("decompress", GZ_BOS)),
    _bad("decompress-32769", ["decompress-output-size"], _gir("decompress", _b64c(BZ_CLI_Z32769))),
    _bad("decompress-toplam-32769", ["decompress-output-size", "multi-stream"],
         _gir("decompress", _b64c(BZ_CLI_Z16384) + _b64c(BZ_CLI_Z16385))),
    _bad("decompress-bomba", ["decompress-output-size"], _gir("decompress", _b64c(BZ_CLI_BOMBA))),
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
    _bad("b64-kanonik-degil-decompress", [], {"mode": "decompress", "data_base64": "QlpoORdyRThQkAAAAAB="}),
    _bad("b64-bosluk", [], {"mode": "compress", "data_base64": "YW Jj"}),
    _bad("b64-satir-sonu", [], {"mode": "compress", "data_base64": "YWJj\n"}),
    _bad("b64-dolgusuz", [], {"mode": "compress", "data_base64": "aGk"}),
    _bad("b64-url-alfabesi", [], {"mode": "compress", "data_base64": "-_8="}),
]
