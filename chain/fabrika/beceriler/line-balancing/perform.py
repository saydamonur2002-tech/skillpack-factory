_LB_SABIT_ADLAR = ("station", "station_load", "station_idle")


def _lb_istek_denetle(request, alanlar):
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


def _lb_ad(deger):
    if not isinstance(deger, str) or not deger:
        raise ValueError("sutun adi")
    return deger


def _lb_yaz(deger):
    """Kesin Decimal → en kısa biçim (sondaki kesir sıfırları ve boş nokta atılır, -0 yazılmaz)."""
    metin = ondalik_yaz(deger)
    if "." in metin:
        metin = metin.rstrip("0").rstrip(".")
    return metin


def perform(request):
    _lb_istek_denetle(request, ("table", "task_column", "time_column", "predecessors_column", "takt"))
    takt = ondalik(request["takt"])
    if takt <= 0:
        raise ValueError("takt pozitif degil")
    gorev_adi = _lb_ad(request["task_column"])
    sure_adi = _lb_ad(request["time_column"])
    oncul_adi = _lb_ad(request["predecessors_column"])
    if len({gorev_adi, sure_adi, oncul_adi}) != 3:
        raise ValueError("sutun adlari ayni")
    if gorev_adi in _LB_SABIT_ADLAR:
        raise ValueError("gorev sutunu sabit adla ayni")
    sutunlar, satirlar = tablo_ac(request["table"])
    g_yer = sutun_yeri(sutunlar, gorev_adi)
    s_yer = sutun_yeri(sutunlar, sure_adi)
    o_yer = sutun_yeri(sutunlar, oncul_adi)

    adlar, sureler = [], []
    sira_no = {}
    for satir in satirlar:
        ad = satir[g_yer]
        if ad == "" or ad in sira_no:
            raise ValueError("gorev adi bos ya da yinelenmis")
        sure = ondalik(satir[s_yer])
        if sure <= 0:
            raise ValueError("sure pozitif degil")
        if sure > takt:
            raise ValueError("sure takttan buyuk")
        sira_no[ad] = len(adlar)
        adlar.append(ad)
        sureler.append(sure)

    onculler = []  # her görev için öncül sıra numaraları (yinelenen ad bir kez)
    for i, satir in enumerate(satirlar):
        hucre = satir[o_yer]
        liste = []
        if hucre != "":
            for parca in hucre.split(";"):
                if parca == "" or parca not in sira_no or sira_no[parca] == i:
                    raise ValueError("gecersiz oncul")
                j = sira_no[parca]
                if j not in liste:
                    liste.append(j)
        onculler.append(liste)

    # Döngü denetimi (Kahn; özyinelemesiz)
    ardillar = [[] for _ in adlar]
    giris = [len(liste) for liste in onculler]
    for i, liste in enumerate(onculler):
        for j in liste:
            ardillar[j].append(i)
    kuyruk = [i for i in range(len(adlar)) if giris[i] == 0]
    k = 0
    while k < len(kuyruk):
        for a in ardillar[kuyruk[k]]:
            giris[a] -= 1
            if giris[a] == 0:
                kuyruk.append(a)
        k += 1
    if len(kuyruk) != len(adlar):
        raise ValueError("oncul dongusu")

    aday = sorted(range(len(adlar)), key=lambda i: -sureler[i])  # sorted kararlıdır: eşitlikte tablo sırası
    atandi = [False] * len(adlar)
    atamalar = []  # (görev, istasyon)
    yukler = []
    istasyon, yuk, kalan_sayi = 1, Decimal(0), len(adlar)
    while kalan_sayi:
        secilen = None
        bos = BAGLAM.subtract(takt, yuk)
        for i in aday:
            if not atandi[i] and all(atandi[j] for j in onculler[i]) and sureler[i] <= bos:
                secilen = i
                break
        if secilen is None:
            if not atamalar or atamalar[-1][1] != istasyon:
                raise ValueError("atanamayan gorev")  # olmaması gerekir: süre ≤ takt, döngü yok
            yukler.append(yuk)
            istasyon, yuk = istasyon + 1, Decimal(0)
            continue
        atandi[secilen] = True
        kalan_sayi -= 1
        yuk = BAGLAM.add(yuk, sureler[secilen])
        atamalar.append((secilen, istasyon))
    if atamalar:
        yukler.append(yuk)

    yeni = []
    for i, ist in atamalar:
        y = yukler[ist - 1]
        yeni.append([adlar[i], str(ist), _lb_yaz(y), _lb_yaz(BAGLAM.subtract(takt, y))])
    return {"table": {"columns": [gorev_adi] + list(_LB_SABIT_ADLAR), "rows": yeni}}
