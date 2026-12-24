"""Ustanın kendi tümceleri data arşivine kayıt olarak yazılır (usta, 24 Aralık 2026: "arşive iktisat/ekonomi kat.
Ana cümle=>… Yaz=>ve iktşsat metinlerini ekle. Kural=>…").

Her bölüm için: ustanın yazdığı metin harfi harfine ("aynen"), yalnız yazımı düzeltilmiş hali ("yazim": harf ve
kesme imi; söz eklenmez, çıkarılmaz, değiştirilmez) ve yazım halinden kurulan hafıza kayıtları. Kural da harfi
harfine durur. Dosya adı "00-" ile başlar: hafızada ustanın tümceleri öteki kaynaklardan önce gelir.

    python3 egitim/usta_data.py      -> egitim/arsiv/data/00-usta-<bölüm>.json
"""
import json
import sys
from pathlib import Path

BURASI = Path(__file__).resolve().parent
sys.path.insert(0, str(BURASI.parent))
from egitim import kaynakca  # noqa: E402

BOLUMLER = {
    "iktisat": {
        "aynen": ["Ekonominin uüzde 99 varsayım modellemesidir.", "Yüzde yüzü tutmaz", "Yüzde 1 i kalır.",
                  "Ki daha yaşanmadıgı için o da tuttu sayılmaz"],
        "yazim": ["Ekonominin yüzde 99 varsayım modellemesidir.", "Yüzde yüzü tutmaz.", "Yüzde 1'i kalır.",
                  "Ki daha yaşanmadığı için o da tuttu sayılmaz."],
        "kural": ["çelişki durumu bakıs açısı ve zamansal koşullar ili değişmektedir."],
        "kural_yazim": ["Çelişki durumu bakış açısı ve zamansal koşullar ile değişmektedir."],
    },
}


def kur():
    for bolum, b in BOLUMLER.items():
        tumceler = [{"kademe": "", "ders": bolum, "kod": "usta:%s.%d" % (bolum, n), "tumce": t}
                    for n, t in enumerate(b["yazim"], 1)]
        veri = kaynakca.kur(tumceler, "usta")
        yazi = {t["kod"]: t["tumce"] for t in tumceler}      # kod ile eşlenir (sıra ile değil)
        for v in veri:      # ustanın tümcesi atılmaz: parçalarından kurulamıyorsa olduğu gibi durur
            if not v["kurulan"]:
                v.update(kurulan=yazi[v["kod"]], ham=yazi[v["kod"]], kurulamadi=True)
        yol = kaynakca.DATA / ("00-usta-" + bolum + ".json")
        yol.parent.mkdir(parents=True, exist_ok=True)
        yol.write_text(json.dumps({
            "aciklama": "Ustanın kendi tümceleri (24 Aralık 2026), bölüm: " + bolum + ". 'aynen' harfi harfinedir; "
                        "'yazim' yalnız yazımı düzeltilmiş halidir; kayıtlar 'yazim'dan kurulur.",
            "ana_cumle": {"aynen": b["aynen"], "yazim": b["yazim"]},
            "kural": {"aynen": b["kural"], "yazim": b["kural_yazim"]},
            "tumceler": veri}, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
        print(yol.name, len(veri), "tümce;", sum(1 for v in veri if v["kurulan"]), "kurulabildi")
        for v in veri:
            print("   ", v["kurulan"], "|", v["kokler"])


def metin_ekle(dosya, bolum, kaynak_adi):
    """Ustanın kendi uzun metnini arşive öğretir (usta, 24 Aralık 2026: "Ona drive de yazan felsefi ve sosyolojik
    metinlerimi ögret ve sor"). dosya: metnin düz yazı hali (Drive'dan okunan belge); "# n. başlık" satırları parça
    ayırır. Metin değiştirilmez: yalnız belge biçim imleri (ters bölü, #, *, liste imi) atılır ve tümcelere bölünür.
    Kayıtların kaynağı "usta-metin"dir: bunlar ana cümle değildir, konu sorulunca Ulak öteki kayıtlar gibi seçer.
    Parçalarından kurulamayan tümce atılmaz; ustanın yazdığı gibi durur ("kurulamadi": true).
    -> egitim/arsiv/data/01-usta-<bolum>.json"""
    import re
    ham = Path(dosya).read_text(encoding="utf-8")
    parcalar, simdi = [], None
    for satir in ham.splitlines():
        m = re.match(r"^# (\d+)\\?\. (.*)$", satir)
        if m:
            simdi = {"no": int(m.group(1)), "baslik": m.group(2).strip(), "satirlar": []}
            parcalar.append(simdi)
        elif simdi is not None:
            s = re.sub(r"\\([^A-Za-z0-9\s])", r"\1", satir)                 # belge kaçış imi: \. \- \~ ...
            s = re.sub(r"^\s*(?:#+|[*\-•]|\d+[.)])\s+", "", s).replace("**", "").replace("__", "").strip()
            simdi["satirlar"].append(s)
    tumceler, kunye = [], {}
    for pr in parcalar:
        kunye[str(pr["no"])] = pr["baslik"]
        for n, t in enumerate(kaynakca.tumcelere_bol("\n".join(pr["satirlar"])), 1):
            tumceler.append({"kademe": "", "ders": bolum, "kod": "usta:%s.%d.%d" % (bolum, pr["no"], n), "tumce": t})
    veri = kaynakca.kur(tumceler, "usta-metin")
    kurulan = sum(1 for v in veri if v["kurulan"])
    yazi = {t["kod"]: t["tumce"] for t in tumceler}      # kayıt ile tümce KOD ile eşlenir: sözü olmayan satır kayıt
    for v in veri:                                          # üretmez, sıra ile eşlemek yazıları kaydırır
        if not v["kurulan"]:
            v.update(kurulan=yazi[v["kod"]], ham=yazi[v["kod"]], kurulamadi=True)
    yol = kaynakca.DATA / ("01-usta-" + bolum + ".json")
    yol.write_text(json.dumps({
        "aciklama": "Ustanın kendi metni: " + kaynak_adi + ". Metin değiştirilmedi; yalnız belge biçim imleri atıldı. "
                    "Kayıtların kaynağı 'usta-metin'dir (ana cümle değil; Ulak seçer).",
        "parcalar": kunye, "tumceler": veri}, ensure_ascii=False, separators=(",", ":")) + "\n", encoding="utf-8")
    print(yol.name, len(parcalar), "parça;", len(veri), "tümce;", kurulan, "parçalarından kuruldu,", len(veri) - kurulan,
          "yazıldığı gibi duruyor")


if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "metin":
        metin_ekle(sys.argv[2], sys.argv[3], sys.argv[4])
    else:
        kur()
