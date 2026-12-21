# ---------------------------------------------------------------- işlev
# Usta (21 Ara 2026 09:13): "12 arketipi ekleyelim? hepsi konuşmada değişir? bu sayede tarzda değişir? Ama eksik bir şey var? => 400 kelimelik bir paragraf oluşturmadı?" Usta (20 Ara 11:44-11:46): "madem ki" karar bağı (işlem sonucunda oluşacak durumu anlatır); "bu yüzden, dolayısıyla, öyleyse" sonuç bağı.
# İçerik kaynağı (koordinatörün notu, 21 Ara): "çalışma mekaniği" için doğrulanmış içerik zincirin kendi koşu izi ve
#   paketlerin kendi tanımlarıdır. İz: arayüzün bu turda sırayla çağırdığı paketler. Tanım: paketin SKILL.md'sindeki
#   "Tek işi:" satırı, yoksa ön bilgideki description (arayüz dosyadan okuyup verir; bu paket dosya okumaz).
# KOD (Claude'un, onay bekliyor): düşünceyi geliştirme yolu "tanık gösterme" (paragraf-kurallari.txt: gelistir tr
#   tanik-gosterme tirnak, K2, K3): her adım bir tümce: "<sıra>. adımda <paket> <yüklem>: «<tanım>»". Yüklem arayüzün
#   fiil-cekimi'ne çektirdiği sözcüktür (çalışmak, 3. tekil, geniş: "çalışır"). Aynı paket art arda gelirse bir kez yazılır;
#   tanımı olmayan adım tümce olmaz, sayılır. Tanım değiştirilmez, kısaltılmaz.


# 0.2.0 (21 Ara 09:37, usta "eşleştiricinin aday zincirleri listelemesi, paketlerin gerçekten çalıştırıldığı anlamına
#   gelmez"): adımlar yalnız yürütme kaydında "calistirildi" olan paketlerdir ve sıraları kayıttaki sıradır; tümce
#   kaydın sırasını yazar ("<kayıt sırası>. adımda"). Girdisi önceki adımların çıktısından geldiyse tümcenin sonuna kaydın
#   gösterdiği kaynak sıraları yazılır ("girdisi 5. adımın çıktısı"). Bağ bu pakette konmaz (skillpack-dil-soylem-bag).
#   Aynı paket birden çok kez çalıştıysa bir kez anlatılır: bütün sıraları ("4. ve 33. adımlarda") yazılır; kaynak
#   her çalışma için ayrı yazılır ("33. adımda 30. adımın çıktısı girdi oldu"), birleştirilmez; önermenin sırası ilk
#   çalıştığı sıradır.


def _sira(k):
    k = [f"{x}." for x in k]
    return k[0] if len(k) == 1 else ", ".join(k[:-1]) + " ve " + k[-1]


def islev_cagri(girdi):
    tumceler, tanimsiz, grup = [], [], {}
    for a in girdi["adimlar"]:
        g = grup.setdefault(a["paket"], {"paket": a["paket"], "siralar": [], "ciftler": [], "tanim": a.get("tanim")})
        g["siralar"].append(a["sira"])
        if a.get("kaynaklar"):
            g["ciftler"].append((a["sira"], sorted(a["kaynaklar"])))
    for g in sorted(grup.values(), key=lambda g: g["siralar"][0]):
        if not g["tanim"]:
            tanimsiz.append(g["paket"])
            continue
        k = sorted({x for _, ks in g["ciftler"] for x in ks})
        yer = _sira(g["siralar"]) + (" adımda" if len(g["siralar"]) == 1 else " adımlarda")
        ek = (" (" + ", ".join(f"{s}. adımda {_sira(ks)} " + ("adımın" if len(ks) == 1 else "adımların") + " çıktısı"
                                for s, ks in g["ciftler"]) + " girdi oldu)") if g["ciftler"] else ""
        tumceler.append({"sira": g["siralar"][0], "siralar": g["siralar"], "kaynaklar": k, "paket": g["paket"],
                         "tumce": f"{yer} {g['paket']} {girdi['yuklem']}{ek}: «{g['tanim'].strip()}»"})
    if not tumceler:
        return {"durum": "bilmiyorum", "neden": "adim-yok", "tanimsiz": tanimsiz}
    return {"durum": "kesin", "onermeler": tumceler, "tanimsiz": tanimsiz}
