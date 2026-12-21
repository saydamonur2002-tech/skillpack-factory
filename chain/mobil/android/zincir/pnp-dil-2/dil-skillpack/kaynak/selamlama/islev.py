# ---------------------------------------------------------------- işlev
# Usta (21 Ara 2026): "Eksik olan şey persona <jung>"; "Arayüze => arketiplere göre informal dil referansı verecez? gündelik informal kalıplar?"; "12 arketip"; "Ve en önemlisi? informal dil? sohbet buyruğu olması gerek?"; "İnformal kalıpları? deterministik? şemaya <personaya> çevir => gerisi sende".
# KAYNAK: Amazon MASSIVE 1.1 (CC BY 4.0, Copyright Amazon.com Inc. or its affiliates), 1.1/data/tr-TR.jsonl, intent
#   general_greet (28 ifade). Sözcük = ifadenin ilk sözcüğü (asistan adı "olly" atıldı); sayı = ilk sözcük olma sayısı.
# SEÇİM (Claude'un, onay bekliyor): ilk sözcük olarak en az 2 kez geçen ve UD Turkish-BOUN'da çoğunlukla sıfat,
#   belirteç ya da fiil olmayan sözcükler ("iyi" bu yüzden yok). "iyi günler", "iyi akşamlar" tanınmaz.
SELAM = {"hey": 5, "merhaba": 4, "selam": 3, "naber": 2, "nasılsın": 2, "günaydın": 2}
IM = " \t\n.,!?;:'\"()"


def islev_cagri(girdi):
    if girdi["dil"] != "tr":
        return {"durum": "bilmiyorum", "neden": "dil-kapsam-disi"}
    t = girdi["tumce"].replace("I", "ı").replace("İ", "i").lower()
    s = [w.strip(IM) for w in t.split()]
    s = [w for w in s if w and w != "olly"]
    if not s:
        return {"durum": "bilmiyorum", "neden": "bos"}
    return {"durum": "kesin", "selam": s[0] in SELAM, "ifade": s[0] if s[0] in SELAM else None}
