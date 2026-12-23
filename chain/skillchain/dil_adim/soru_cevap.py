"""Dil arayüzünün adımı: soru-cevap. Bu satırdan ve aşağıdaki içe aktarma satırlarından sonrası
origin/claude/android-tarifname-apk dalındaki chain/mobil/android/zincir/pnp-dil-2/dil-skillpack/kaynak/soru-cevap/islev.py
dosyasından alınmıştır (23 Ara 2026). Kullanıcı 23 Ara: "Evet, ikisini de kaldır": "yalnız evet/hayır sorusu" sınırı
ve "buyruk kayıtta varsa cevap evet" kuralı betikten çıkarıldı; yerlerine kural konmadı. Çıkarılan satırlar: kaynak
betiğin 5-8. satırlarındaki açıklama, 9. satır (ZAMAN) ve 15-31. satırlar (kişi, zaman ve kayıt denetimi, evet dalı). KOK: betiğin dil kümesini okuduğu klasör (sunucu/assets/diller)."""
import json
from pathlib import Path

KOK = Path(__file__).resolve().parent.parent.parent / "sunucu"

# ---------------------------------------------------------------- işlev
# Usta (21 Ara 2026): "Eksik olan şey persona <jung>"; "Arayüze => arketiplere göre informal dil referansı verecez? gündelik informal kalıplar?"; "12 arketip"; "Ve en önemlisi? informal dil? sohbet buyruğu olması gerek?"; "İnformal kalıpları? deterministik? şemaya <personaya> çevir => gerisi sende".
# Usta (21 Ara, görev): "6. Doğrulanmış bağlam üzerinden konuşma sürekliliğini sürdür"; "Tahmin yürütülmeyecek";
#   "Belirsizlik durumunda açıklama istenecek." Koordinatörün notu: soru (evet/hayır ya da bilmiyorum, doğrulanmış bağlamdan).
# KOD (Claude'un, onay bekliyor): cevap bilmiyorum: ağaç "bilmek" eylemi, nesnesiz, 1. tekil, şimdiki, olumsuz.
#   Buyruğun kayıtta olması işin yapıldığını göstermez; kayıttan "evet" cevabı kurulmaz.
BILMIYORUM = {"eylemler": [{"kavram": "bilmek"}], "nesne": None, "ilgi": [],
              "kip": {"kisi": "1t", "zaman": "simdiki", "olumsuz": True}}


def islev_cagri(girdi):
    return {"durum": "kesin", "cevap": "bilmiyorum", "agac": BILMIYORUM, "persona_yuvasi": None}
