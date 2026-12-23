"""Adaptif kural yazıcı.

Usta, 23 Aralık 2026: "dil modeli işi yapar.o kaydeder.ve eşlestirme işinde otonom yapar"; "Adaptif kural yazıcı
diyelim. Basit tut.kural yax.=>o kaydetsin".

İşi dil modeli yapar (dil_kopru.yuvalar ve goster). Yazıcı, yapılan her iş için bir kural yazar ve kaydeder:
komut -> çıktı. Aynı komut yeniden gelirse yazıcı kuralı kendi başına eşleştirir; model çağrılmaz.
Kayıt yeri: hafıza klasöründe kural-yazici/kurallar.json. Yazıcı işi yapmaz, kuralı değiştirmez, kural uydurmaz.
Datayla kurulan cevabın kuralı datasıyla birlikte yazılır (tarih); data değişince kural eşleşmez, iş yeniden yapılır."""
import datetime
import json
from pathlib import Path

from . import dil_kopru

DOSYA = "kural-yazici/kurallar.json"   # alt klasör: hafıza klasörünün kökündeki .json dosyaları küme hafızası sayılır


def _oku(hafiza):
    p = Path(hafiza) / DOSYA
    return json.loads(p.read_text(encoding="utf-8")) if p.is_file() else {}


def cevap(komut, hafiza, python="/usr/local/bin/python3.13", katalog=None, dil="tr"):
    """Komut -> çıktı satırları. Kural varsa kuraldan (son satır bunu söyler); yoksa model yapar, yazıcı kuralı yazar."""
    kurallar = _oku(hafiza)
    bugun = datetime.date.today().isoformat()
    k = kurallar.get(komut)
    if k is not None and k.get("data") in (None, bugun):
        return k["cikti"] + ["adaptif kural yazıcı: kuraldan; iş yeniden yapılmadı"]
    tur = dil_kopru.yuvalar(katalog, komut, python, hafiza, dil)
    cikti = dil_kopru.goster(tur)["satirlar"]
    kural = json.loads(dil_kopru.AKTARMA.read_text(encoding="utf-8"))
    pc = {y["ad"]: ((tur["yuvalar"].get(y["cikti"]) or {}).get("paket_ciktisi") or {}) for y in kural["eslestirme"]["yuvalar"]}
    datali = not tur.get("kod") and dil_kopru.data_cevap(tur, pc) is not None
    kurallar = _oku(hafiza)
    kurallar[komut] = {"cikti": cikti, "data": bugun if datali else None}
    (Path(hafiza) / DOSYA).parent.mkdir(parents=True, exist_ok=True)
    (Path(hafiza) / DOSYA).write_text(json.dumps(kurallar, ensure_ascii=False, sort_keys=True, indent=1) + "\n", encoding="utf-8")
    return cikti + ["adaptif kural yazıcı: kural yazıldı"]
