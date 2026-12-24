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
        for v, t in zip(veri, b["yazim"]):      # ustanın tümcesi atılmaz: parçalarından kurulamıyorsa olduğu gibi durur
            if not v["kurulan"]:
                v.update(kurulan=t, ham=t, kurulamadi=True)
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


if __name__ == "__main__":
    kur()
