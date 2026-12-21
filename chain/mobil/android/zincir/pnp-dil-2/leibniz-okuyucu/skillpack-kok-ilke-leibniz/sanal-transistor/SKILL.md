---
name: sanal-transistor-paketi
description: 0 ve 1'den sanal transistörler; durum ve teller bellekte tablo, işi işlemci yapar. İki parça: bağlantı (tel tablosu) ve transistör (durum, oturma); bağlayıcı paket.json. Nöron ve model yok, belirlenimli C. Sanal transistör paketi, 10 milyon transistör, bellekte devre sorulduğunda kullan.
---

# Sanal transistör paketi

| Klasör / dosya | İş |
|---|---|
| `baglanti/` | Bağlantı skillpack: teller (`bag.c`, `veri/mux6.bag`). |
| `transistor/` | Transistör skillpack: 0/1 hücreler ve oturma (`sanal.c`). |
| `paket.json` | Bağlayıcı: bağlantı `devre.bin` yazar, transistör okur. |
| `calistir.sh` | Çalıştırıcı. |
| `sonuc/` | Koşuların ham çıktıları. |

```
sh calistir.sh derle
sh calistir.sh cevir baglanti/veri/mux6.bag mux6.bin
sh calistir.sh tablo <mux6.txt> g.bin b.bin
sh calistir.sh calis mux6.bin g.bin b.bin
```
