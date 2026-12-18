import re as _dora_re
from datetime import date as _dora_tarih
from fractions import Fraction as _DoraKesir

_DORA_ALANLAR = ("table", "deployed_at_column", "committed_at_column", "status_column", "restored_at_column",
                 "status_labels", "period_start", "period_end", "decimals")
_DORA_CIKTI = ["deployment_frequency", "lead_time_minutes", "change_failure_rate", "time_to_restore_minutes"]
_DORA_ZAMAN = _dora_re.compile(r"[0-9]{4}-[0-9]{2}-[0-9]{2} [0-9]{2}:[0-9]{2}")
_DORA_GUN = _dora_re.compile(r"[0-9]{4}-[0-9]{2}-[0-9]{2}")
_DORA_BOSLUK = " \t\n\r"


def _dora_istek_denetle(request):
    """Şemanın da denetlediği biçim koşulları; perform doğrudan çağrıldığında da ValueError versin diye."""
    if not isinstance(request, dict) or set(request) != set(_DORA_ALANLAR):
        raise ValueError("istek alanlari")
    tablo = request["table"]
    if not isinstance(tablo, dict) or set(tablo) != {"columns", "rows"}:
        raise ValueError("tablo alanlari")
    if not isinstance(tablo["columns"], list) or not all(isinstance(ad, str) for ad in tablo["columns"]):
        raise ValueError("tablo basliklari")
    if not isinstance(tablo["rows"], list) or not all(
            isinstance(satir, list) and all(isinstance(h, str) for h in satir) for satir in tablo["rows"]):
        raise ValueError("tablo satirlari")


def _dora_metin(deger):
    """Boş olmayan ve boşluk (U+0020, sekme, LF, CR) dışı en az bir karakter içeren metin."""
    if not isinstance(deger, str) or not deger.strip(_DORA_BOSLUK):
        raise ValueError("bos ya da yalniz bosluk")
    return deger


def _dora_gun(metin):
    """YYYY-MM-DD → date (yıl 0001–9999, geçerli Gregoryen gün)."""
    if not isinstance(metin, str) or not _DORA_GUN.fullmatch(metin):
        raise ValueError("tarih degil")
    return _dora_tarih(int(metin[0:4]), int(metin[5:7]), int(metin[8:10]))  # yıl 0, olmayan gün → ValueError


def _dora_zaman(metin):
    """YYYY-MM-DD HH:MM → (mutlak dakika, tarih)."""
    if not _DORA_ZAMAN.fullmatch(metin):
        raise ValueError("zaman degil")
    gun = _dora_gun(metin[0:10])
    saat, dakika = int(metin[11:13]), int(metin[14:16])
    if saat > 23 or dakika > 59:
        raise ValueError("saat ya da dakika disi")
    return gun.toordinal() * 1440 + saat * 60 + dakika, gun


def _dora_ortanca(degerler):
    sirali = sorted(degerler)
    n = len(sirali)
    if n % 2:
        return _DoraKesir(sirali[n // 2])
    return _DoraKesir(sirali[n // 2 - 1] + sirali[n // 2], 2)


def _dora_yaz(deger, basamak):
    """Kesin değer (≥ 0) → `basamak` kesir basamağı, half_up; basamak 0 ise nokta yok."""
    olcek = 10 ** basamak
    birim = (deger * olcek + _DoraKesir(1, 2)).__floor__()
    tam, kesir = divmod(birim, olcek)
    metin = f"{tam}.{kesir:0{basamak}d}" if basamak else str(tam)
    if not ONDALIK_DESENI.fullmatch(metin):
        raise ValueError("aralik disi")
    return metin


def perform(request):
    _dora_istek_denetle(request)
    sutunlar, satirlar = tablo_ac(request["table"])
    adlar = [_dora_metin(request[alan]) for alan in _DORA_ALANLAR[1:5]]
    if len(set(adlar)) != 4:
        raise ValueError("sutun adlari ayni")
    d_yer, c_yer, s_yer, r_yer = (sutun_yeri(sutunlar, ad) for ad in adlar)

    etiketler = request["status_labels"]
    if not isinstance(etiketler, dict) or set(etiketler) != {"failed", "succeeded"}:
        raise ValueError("etiket alanlari")
    basarisiz, basarili = _dora_metin(etiketler["failed"]), _dora_metin(etiketler["succeeded"])
    if basarisiz == basarili:
        raise ValueError("etiketler ayni")

    bas, son = _dora_gun(request["period_start"]), _dora_gun(request["period_end"])
    if son < bas:
        raise ValueError("ters donem")
    gun_sayisi = son.toordinal() - bas.toordinal() + 1

    basamak = request["decimals"]
    if isinstance(basamak, bool) or not isinstance(basamak, int) or not 0 <= basamak <= 8:
        raise ValueError("gecersiz decimals")

    sureler, donusler = [], []
    for satir in satirlar:  # her satır denetlenir; dönem dışı olan sonra yok sayılır
        dagitim, dagitim_gunu = _dora_zaman(satir[d_yer])
        commit, _ = _dora_zaman(satir[c_yer])
        if commit > dagitim:
            raise ValueError("commit dagitimdan sonra")
        durum, geri = satir[s_yer], satir[r_yer]
        if durum == basarisiz:
            geri_gelme, _ = _dora_zaman(geri)
            if geri_gelme < dagitim:
                raise ValueError("geri gelme dagitimdan once")
            donus = geri_gelme - dagitim
        elif durum == basarili:
            if geri != "":
                raise ValueError("basarili satirda geri gelme")
            donus = None
        else:
            raise ValueError("bilinmeyen durum")
        if bas <= dagitim_gunu <= son:
            sureler.append(dagitim - commit)
            if donus is not None:
                donusler.append(donus)

    n, f = len(sureler), len(donusler)
    if n == 0:
        satir = [_dora_yaz(_DoraKesir(0), basamak), "", "", ""]
    else:
        satir = [_dora_yaz(_DoraKesir(n, gun_sayisi), basamak),
                 _dora_yaz(_dora_ortanca(sureler), basamak),
                 _dora_yaz(_DoraKesir(f, n), basamak),
                 _dora_yaz(_dora_ortanca(donusler), basamak) if f else ""]
    return {"table": {"columns": list(_DORA_CIKTI), "rows": [satir]}}
