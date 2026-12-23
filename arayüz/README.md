# arayüz

Dil arayüzü: sembolik dili (C) gündelik dile çevirir, çeviriyi paragraf metni olarak yazar.

Bu klasör arayüzün dosyalarının kopyasıdır (23 Aralık 2026). Çalışan kopya `chain/skillchain` ve `chain/sunucu`
altındadır; sunucu ve testler oradan okur. Bu klasördeki dosyalar tek başına çalışmaz: `dil_kopru.py` yürütücüyü
(`chain/skillchain/yurutucu.py`) ve dört yuva paketini (`chain/dil/katalog`) kullanır.

| Dosya | Kaynağı | İşi |
|---|---|---|
| `dil_kopru.py` | `chain/skillchain/dil_kopru.py` | İletiyi dört yuvaya verir, cevabı gösterir |
| `kod_dil.py` | `chain/skillchain/kod_dil.py` | C metnini ayrıştırır ve çevirir |
| `dil_adim/` | `chain/skillchain/dil_adim/` | Rol atama, çekim planı, tümce dizme betikleri ve beceri metinleri; persona sözü |
| `sunucu/kod-bag.json` | `chain/sunucu/kod-bag.json` | Sembol -> söz tablosu |
| `sunucu/dil-aktarma.json` | `chain/sunucu/dil-aktarma.json` | Yuvalar, yerler, 29 cevap kuralı |
| `sunucu/assets/diller/` | `chain/sunucu/assets/diller/` | Dil kümeleri (tr, en) |

Usta onayı yok. Çıkan tümceler yalnız yazıdır; arayüz kodu çalıştırmaz.
