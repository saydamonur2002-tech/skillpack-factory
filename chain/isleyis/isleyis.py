"""Çalışma mekaniği (ustanın dokuz sayfası, skillchain/dil_adim/isleyis.SKILL.md) betik olarak.

Bu betik yeni kural, sayı, sözcük ya da varsayılan cevap içermez. Yalnız sayfalardaki sırayı kurar ve her adımda
depoda zaten duran aleti çağırır:
  Sayfa 9: "Girdi => komuttur."
  Sayfa 8: "Q => ne istiyor? => 4 vektör-beceri"        -> dört beceri paketi, aynı anda (dil_kopru.yuvalar)
  Sayfa 8: "K => ne yapmalıyım? => Leibniz + Q"          -> Leibniz eşlemesi (leibniz.gundelik_c)
  Sayfa 8: "V => nasıl sıralanacak? => Q + K = çıktı"    -> arayüzün birleştirmesi (dil_kopru.goster)
  Sayfa 9: "Anlam => çıktıdır."
Kullanım (chain klasöründen): PYTHONPATH=. python isleyis/isleyis.py <hafıza klasörü> "<komut>" ..."""
import sys
from pathlib import Path

from skillchain import dil_kopru


def calistir(komut, hafiza, python="/usr/local/bin/python3.13"):
    tur = dil_kopru.yuvalar(None, komut, python, hafiza)        # Q (ve içinde K)
    return dil_kopru.goster(tur)["satirlar"]                     # V: çıktı


if __name__ == "__main__":
    klasor = Path(sys.argv[1])
    klasor.mkdir(parents=True, exist_ok=True)
    for komut in sys.argv[2:]:
        print("KOMUT:", komut)
        for satir in calistir(komut, klasor):
            print("   ", satir)
