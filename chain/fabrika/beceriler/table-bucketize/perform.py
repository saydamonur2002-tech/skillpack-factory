from bisect import bisect_right as _bisect_right_tb


def _tb_istek_denetle(request, alanlar):
    """Şemanın da denetlediği biçim koşulları; perform doğrudan çağrıldığında da ValueError versin diye."""
    if not isinstance(request, dict) or set(request) != set(alanlar):
        raise ValueError("istek alanlari")
    tablo = request["table"]
    if not isinstance(tablo, dict) or set(tablo) != {"columns", "rows"}:
        raise ValueError("tablo alanlari")
    if not isinstance(tablo["columns"], list) or not all(isinstance(ad, str) for ad in tablo["columns"]):
        raise ValueError("tablo basliklari")
    if not isinstance(tablo["rows"], list) or not all(
            isinstance(satir, list) and all(isinstance(h, str) for h in satir) for satir in tablo["rows"]):
        raise ValueError("tablo satirlari")


def _tb_ad(deger):
    if not isinstance(deger, str) or not deger:
        raise ValueError("sutun adi")
    return deger


def perform(request):
    _tb_istek_denetle(request, ("table", "column", "breaks", "labels", "output_column"))
    sinir_metinleri, etiketler = request["breaks"], request["labels"]
    if not isinstance(sinir_metinleri, list) or not sinir_metinleri:
        raise ValueError("breaks en az bir oge")
    sinirlar = [ondalik(metin) for metin in sinir_metinleri]  # satır olmasa da doğrulanır
    if any(not onceki < sonraki for onceki, sonraki in zip(sinirlar, sinirlar[1:])):
        raise ValueError("breaks kesin artan degil")
    if not isinstance(etiketler, list) or len(etiketler) != len(sinirlar) + 1:
        raise ValueError("labels sayisi")
    if any(not isinstance(e, str) or not e for e in etiketler) or len(set(etiketler)) != len(etiketler):
        raise ValueError("labels bos ya da yinelenen")
    sutunlar, satirlar = tablo_ac(request["table"])
    d_yer = sutun_yeri(sutunlar, _tb_ad(request["column"]))
    cikti_adi = _tb_ad(request["output_column"])
    yeni_sutun(sutunlar, cikti_adi)
    yeni = []
    for satir in satirlar:
        x = ondalik(satir[d_yer])
        # x'ten küçük ya da eşit sınır sayısı = etiket sırası (alt sınır dahil, üst sınır hariç).
        yeni.append(satir + [etiketler[_bisect_right_tb(sinirlar, x)]])
    return {"table": {"columns": sutunlar + [cikti_adi], "rows": yeni}}
