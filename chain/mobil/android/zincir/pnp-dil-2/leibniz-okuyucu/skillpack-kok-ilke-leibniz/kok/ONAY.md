# Usta onayı

- Durum: **ONAYLANDI**
- Onaylayan: usta (paket sahibi)
- Tarih: 2026-12-10
- Ustanın kuralı: "Şimdilik standart İngilizce."
- Onay sözü: "onay ve imza kaşe mühür"

## Kapsam

Onaylanan: standart İngilizce okuyucu ve onun kullandığı kök beceri çekirdeği.

| Dosya | İçerik |
|---|---|
| `src/dil_en.h` | İngilizce dilbilgisi ve işler (üret, doğrula, kapı) |
| `src/sor_en.c` | İngilizce sual programı |
| `src/kok_beceri.h` | Çekirdek: bölme, EBOB, asal çarpan ve doğrulayıcıları |

Onay dışında (hâlâ `onay bekliyor`): Türkçe okuyucu (`src/sual.h`, `src/sor.c`) ve `hafiza/` dosyaları.

## Mühür

`ONAY.sha256`, onaylanan üç dosyanın SHA-256 özetidir. `sh muhur.sh` denetler; dosyalardan biri
değişirse mühür bozulur ve yeniden onay gerekir.

    cb65576082ba46898a4553f00857947a1b7e020a14f52f993b5d47b5037bd989  src/dil_en.h
    13841d7565bf97856e32f537026f2cb3fff697bcef6b1531d04198c305e2a29c  src/sor_en.c
    bff609a75ae1d7aa60c87f556fb3179b0ad0a8f9a80d900a1710e27e84147700  src/kok_beceri.h

Not: Mühür bir özettir; dosyanın değişmediğini gösterir. Onayı kimin verdiğini kanıtlayan
kriptografik bir imza değildir. Onay, ustanın 2026-12-10 tarihli sözüne dayanır.
