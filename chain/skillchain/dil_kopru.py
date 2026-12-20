"""Uygulamadan gelen mesajı dil katmanına (dil-skillpack, kendi yürütücüsü bag/bagla.sh) verir.

Dil katmanı seçer: eşleştirici aday zincirleri listeler, zincir doğrulayıcı sırayı verir, yürütücü adayları
sırayla çalıştırır, doğrulayıcı zincir çağrısı geçeni bildirir. Bu modül yalnız mesajı dil katmanının örnek
biçimine koyar, yürütücüyü çağırır ve çıktısını okur; paket çağırmaz, karar vermez.

Her istek dil katmanının geçici bir kopyasında koşar; kaynak klasör ve hafızası değişmez.
Sorgu 37 dil örneğindeki biçimdedir (çıktı is-kavrami, girdiler dil ve komut, maks_derinlik 1). Canlı mesajın
beklenen cevabı olmadığından yönerge yalnız "cevap boş değil"dir; bu yüzden geçen cevap en çok zannîdir (Z).
"""
import json
import os
import re
import shutil
import subprocess
import tempfile
from pathlib import Path

SECIM = ["esle", "a", ["adaylar"], ["al", ["ad", "a"], "sira"]]
YONERGE = ["degil", ["esit", ["deger"], None]]
SORGU = {"cikti": "is-kavrami", "girdiler": {"dil": "dil-kodu", "komut": "komut"}, "kabul": "gelistirme",
         "maks_derinlik": 1, "uygulama": "dil"}
_ADAY = re.compile(r"^aday (\d+): (\S+) çıktı \(çıkış (\d+)\): (.*)$")
_SONUC = re.compile(r"^sonuç: canli (gecti|bilmiyorum)$")


def oku(dil_dizini, mesaj, python_dizini, dil="tr", sure=120):
    """Dönüş: {"durum": "gecti"|"bilmiyorum"|"hata", "paket", "deger", "paket_ciktisi", "cikis"}."""
    ornek = {"kume": "dil/anlam", "sorgu": SORGU,
             "ornek": {"girdi": {"dil": dil, "komut": mesaj}, "vektor": {"secim": SECIM, "yonerge": YONERGE}}}
    with tempfile.TemporaryDirectory(prefix="dil-") as t:
        kopya = Path(t) / "dil-skillpack"
        shutil.copytree(dil_dizini, kopya, symlinks=True)
        (kopya / "bag" / "ornekler" / "canli.json").write_text(json.dumps(ornek, ensure_ascii=False), encoding="utf-8")
        ortam = dict(os.environ, PATH=str(python_dizini) + os.pathsep + os.environ.get("PATH", ""))
        r = subprocess.run(["sh", "bag/bagla.sh", "canli"], cwd=kopya, env=ortam, capture_output=True,
                           text=True, encoding="utf-8", timeout=sure)
    satirlar = r.stdout.splitlines()
    adaylar, cikti_alani, son = [], {}, None
    for s in satirlar:
        if s.startswith("eşleştirici çıktı: "):
            try:
                for a in json.loads(s[len("eşleştirici çıktı: "):])["result"]["adaylar"]:
                    cikti_alani[a["plan"]["adim"]["paket"]] = a["plan"]["adim"]["cikti_alani"]
            except (ValueError, KeyError, TypeError):
                pass
        m = _ADAY.match(s)
        if m:
            adaylar.append((m.group(2), int(m.group(3)), m.group(4)))
        m = _SONUC.match(s)
        if m:
            son = m.group(1)
    kayit = {"cikis": r.returncode, "durum": son or "hata", "paket": None, "deger": None, "paket_ciktisi": None}
    if son == "gecti" and adaylar:
        paket, _, ham = adaylar[-1]
        cikti = json.loads(ham)
        kayit.update(paket=paket, paket_ciktisi=cikti.get("result"), deger=cikti["result"][cikti_alani[paket]])
    elif adaylar:
        paket, _, ham = adaylar[-1]
        kayit.update(paket=paket, paket_ciktisi=json.loads(ham).get("result"))
    return kayit


def divkit_girdileri(kayit):
    """Dil katmanının cevabını divkit-cevap işinin girdisine koyar: geçen en çok Z, geçmeyen B."""
    if kayit["durum"] == "gecti" and isinstance(kayit["deger"], str):
        return {"sablon": "kart", "baslik": kayit["paket"], "metin": kayit["deger"], "satirlar": None, "guven": "Z"}
    return {"sablon": "kart", "baslik": kayit["paket"] or "dil katmanı", "metin": "Bilmiyorum", "satirlar": None,
            "guven": "B"}
