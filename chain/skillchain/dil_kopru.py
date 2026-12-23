"""Dil arayüzü, eski yerinde (usta, 23 Aralık 2026: "arayüzü eski yere aktar").

Bu dosya eski arayüzün yoludur (chain/skillchain/dil_kopru.py) ve sunucunun POST /v1/dil adresi onu çağırır. İçeriği
artık yeni modele aktarılmış arayüzdür (chain/arayuz/kopru.py): dört yuva (kök ve ek, kararlı kök, bütün, model) ve
Bilge, Loki, Erdem satırları. Eski imza korunur ki sunucu değişmeden çalışsın:

    yuvalar(katalog, mesaj, python, hafiza, dil="tr") -> tur
    goster(tur) -> {"baslik", "metin", "satirlar", "tumce", "yuvalar", "bilge", "loki", "erdem"}
    IletiCokBuyuk

katalog, python ve hafiza artık kullanılmaz: yeni arayüz dil paket kataloğuna, yürütücüye ve hafıza klasörüne
dayanmaz; becerileri doğrudan çağırır, eklenmiş katalog becerilerini Beceri Çalıştırıcısı ile çalıştırır
(egitim/araclar.py). dil yalnız "tr" olabilir (usta: "sadece türkçe").
Eski arayüzün kendisi (C çevirisi, eski dört yuva, hafıza) claude/adoring-babbage-t5q5z7 dalında durur.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from arayuz import kopru  # noqa: E402

IletiCokBuyuk = kopru.IletiCokBuyuk


def yuvalar(katalog, mesaj, python, hafiza, dil="tr", data=None):
    """Bir tur. katalog, python, hafiza eski imza içindir, kullanılmaz. data: {ad: metin} (model yuvası için)."""
    if dil != "tr":
        raise ValueError("dil")
    return kopru.yuvalar(mesaj, data=data)


def goster(tur, kural=None):
    return kopru.goster(tur)
