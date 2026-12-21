# ---------------------------------------------------------------- işlev
# Usta (21 Ara 2026 09:13): "12 arketipi ekleyelim? hepsi konuşmada değişir? bu sayede tarzda değişir? Ama eksik bir şey var? => 400 kelimelik bir paragraf oluşturmadı?" Usta (20 Ara 11:44-11:46): "madem ki" karar bağı (işlem sonucunda oluşacak durumu anlatır); "bu yüzden, dolayısıyla, öyleyse" sonuç bağı.
# KURAL (paragraf-kurallari.txt, K1): giriş konuyu tanıtır ve ana düşünceyi söyler; gelişme yardımcı düşüncelerle ana
#   düşünceyi destekler; sonuç ana düşünceyi tekrar eder. Bağlar nedensellik.txt'den: "bu yüzden", "dolayısıyla",
#   "öyleyse" sonuç bağı (sag-sonuc: bağdan sonra gelen, önceki tümcenin sonucu).
# KOD (Claude'un, onay bekliyor): "Madem ki" yalnız
#   önermede karar ve durum ayrı verilmişse kurulur ("Madem ki <karar>, <durum>"). Hedef sözcük sayısına ulaşılmazsa
#   doldurulmaz: eksik sayı yazılır. Sözcük = boşlukla ayrılan parça.
# 0.2.0 (21 Ara 09:37, usta "Sistem sıralılığı nedensellikle karıştırıyor"): bağ otomatik konmaz. Her gelişme
#   öğesinin bağını söylem paketi (skillpack-dil-soylem-bag) kayıttan seçer ve öğeyle verir ("bag"); bağı olmayan
#   öğe bağsız yazılır. Sonuç tümcesine "Öyleyse" konmaz (sonuç bağı kaydın göstermediği bir çıkarımdır).


def _kucuk(s):
    return ("i" if s[0] == "İ" else "ı" if s[0] == "I" else s[0].lower()) + s[1:] if s and not s[0].isdigit() else s


def islev_cagri(girdi):
    g = girdi["gelisme"]
    if not g:
        return {"durum": "bilmiyorum", "neden": "gelisme-yok"}
    tumceler = [girdi["giris"]]
    for i, o in enumerate(g):
        if "karar" in o:
            t = f"Madem ki {_kucuk(o['karar'].rstrip('.'))}, {_kucuk(o['durum'])}"
        elif o.get("bag"):
            t = f"{o['bag']} {_kucuk(o['tumce'])}"
        else:
            t = o["tumce"]
        tumceler.append(t)
    tumceler.append(girdi["sonuc"])
    tumceler = [t if t[-1] in ".?!»" else t + "." for t in tumceler]
    tumceler = [t + "." if t.endswith("»") else t for t in tumceler]
    p = " ".join(tumceler); n = len(p.split())
    return {"durum": "kesin", "paragraf": p, "tumceler": tumceler, "sozcuk_sayisi": n, "hedef": girdi["hedef"],
            "eksik": max(0, girdi["hedef"] - n), "fazla": max(0, n - girdi["hedef"]), "bolumler": {"giris": 1, "gelisme": len(g), "sonuc": 1}}
