"""Ortak tablo yardımcıları (fabrika, sürüm 0.1.0).

Tablo sözleşmesi: {"columns": [ad, ...], "rows": [[metin, ...], ...]}. Sütun adları boş değil ve benzersiz,
her satır başlık genişliğinde. Ondalık metin: ^-?[0-9]{1,32}(\\.[0-9]{1,8})?$ ; hesap kesin (Fraction ya da
100 basamaklı Decimal bağlamı), yuvarlama yalnız açıkça istenen yerde. Bu dosya tablo paketlerinin
tool/main.py dosyasına aynen gömülür; değişirse onu gömen paketler yeni sürüm alır.
"""
import re as _re
from decimal import (ROUND_HALF_EVEN, ROUND_HALF_UP, Context, Decimal, DivisionByZero, InvalidOperation,
                     Overflow)

ONDALIK_DESENI = _re.compile(r"-?[0-9]{1,32}(?:\.[0-9]{1,8})?")
KURALLAR = {"half_up": ROUND_HALF_UP, "half_even": ROUND_HALF_EVEN}
BAGLAM = Context(prec=100, rounding=ROUND_HALF_EVEN, Emin=-999999, Emax=999999,
                 traps=[InvalidOperation, DivisionByZero, Overflow])


def tablo_ac(tablo):
    """(sütunlar, satırlar); başlık ya da satır genişliği kurala uymazsa ValueError."""
    sutunlar = list(tablo["columns"])
    if not sutunlar or len(set(sutunlar)) != len(sutunlar) or any(not ad for ad in sutunlar):
        raise ValueError("gecersiz basliklar")
    satirlar = [list(satir) for satir in tablo["rows"]]
    if any(len(satir) != len(sutunlar) for satir in satirlar):
        raise ValueError("satir genisligi")
    return sutunlar, satirlar


def sutun_yeri(sutunlar, ad):
    if ad not in sutunlar:
        raise ValueError("bilinmeyen sutun")
    return sutunlar.index(ad)


def yeni_sutun(sutunlar, ad):
    if ad in sutunlar:
        raise ValueError("sutun zaten var")


def ondalik(metin):
    if not isinstance(metin, str) or not ONDALIK_DESENI.fullmatch(metin):
        raise ValueError("ondalik degil")
    return Decimal(metin)


def ondalik_yaz(deger):
    """Decimal → metin; -0 yazılmaz, 32 tam / 8 kesir basamağını aşan sonuç ValueError."""
    if deger.is_zero():
        deger = deger.copy_abs()
    metin = format(deger, "f")
    if not ONDALIK_DESENI.fullmatch(metin):
        raise ValueError("aralik disi")
    return metin


def yuvarla(deger, basamak, kural):
    return deger.quantize(Decimal(1).scaleb(-basamak), rounding=KURALLAR[kural], context=BAGLAM)
