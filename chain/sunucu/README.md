# F8 — Sunucu ve izolasyon

Tehdit modeli ve izin varsayılanları: [TEHDIT_MODELI.md](TEHDIT_MODELI.md). Standarda kural eklenmedi, plan şeması değişmedi.

## Kafes (PAT-45)

`skillchain/kafes.py`, Runner'ın her işçiyi çalıştırdığı yerdir. Linux ad alanları (mount, pid, ipc, uts, net),
`pivot_root` ile boş kök, salt okunur paket ve çalışma zamanı görünümü, 16 MiB `noexec` `/tmp` ve `/ev`,
`nobody` kullanıcısı, boş yetki kümesi, `no_new_privs`, seccomp süzgeci ve cgroup v1 ya da v2 (`pids`, `memory`) sınırları.
Runner her paket hazırlığında zararsız kontrol programıyla 19 denetimi ölçer; biri tutmazsa `RUNNER_UNAVAILABLE`
döner ve işçi başlamaz. Gereksinim: Linux, kök yetkisi, `unshare` (util-linux), cgroup v1 ya da v2 `pids` ve `memory`, x86_64.

## Sunucu (PAT-42)

`skillchain/sunucu.py`, yalnız standart kütüphaneyle yazılmış, yalnız geri döngü adresinde dinleyen HTTP API'dir.
İstek yalnız `isler.json`'daki iş kimliğini seçer; her iş plan dosyası ve SHA-256 özetiyle sabittir.

| Uç | Kapsam | Ne yapar |
| --- | --- | --- |
| `GET /v1/saglik` | — | Sunucu ayakta mı, yalıtım ölçümü geçti mi |
| `GET /v1/kimlik` | anahtar | Anahtarın kimlik adı ve kapsamları |
| `GET /v1/isler` | `kosu:oku` | İzinli işler ve girdi adları |
| `POST /v1/kosular` | `kosu:baslat` | `{"is": "...", "girdiler": {...}}` ile koşu başlatır, `202` ve koşu kimliği |
| `GET /v1/kosular/<id>` | `kosu:oku` | Durum: `kuyrukta`, `calisiyor`, `tamam`, `hata`, `iptal` |
| `GET /v1/kosular/<id>/sonuc` | `kosu:oku` | Sonuç dosyası (base64) ve SHA-256 |
| `POST /v1/kosular/<id>/iptal` | `kosu:baslat` | Koşuyu iptal eder |

Hatalar `{"hata": {"kod", "mesaj"}}` biçimindedir: anahtar yok `401`, kapsam yok `403`, başkasının koşusu `404`,
bozuk gövde `400`, girdi şemaya uymuyor `422`, kuyruk dolu `429`, yalıtım ölçümü geçmedi `503`.

```
cd chain
PY=/home/claude/venv312/bin/python                    # F5'te onaylı runtime bağımlılıkları kurulu ortam
python3 -m skillchain.sunucu anahtar-ekle --kimlikler /guvenli/kimlikler.json --ad demo \
        --kapsam kosu:baslat --kapsam kosu:oku        # anahtar bir kez yazılır; dosyada yalnız özeti durur
sudo python3 -m skillchain.sunucu calistir --kimlikler /guvenli/kimlikler.json \
        --isler sunucu/isler.json --veri /guvenli/kosular --worker-python $PY
curl -s -H "Authorization: Bearer $ANAHTAR" -H 'Content-Type: application/json' \
     -d '{"is":"satis-aylik-xlsx","girdiler":{"csv":"..."}}' http://127.0.0.1:8765/v1/kosular
```

`--adres` geri döngü dışında bir değer alırsa sunucu başlamaz. TLS yok; ağa açmak bu prototipte yasak.

## Testler ve kanıt

```
SKILLCHAIN_WORKER_PYTHON=$PY $PY tests/test_f8.py      # 25 test (ölçüm, kaçış, kabul kapısı, sunucu)
SKILLCHAIN_WORKER_PYTHON=$PY $PY tests/f8_kanit.py     # runs/f8-* kanıt dosyalarını yeniden üretir
```

| Kanıt | İçerik |
| --- | --- |
| `runs/f8-yalitim/olcum.json` | Eski önekin (yalnız ağ + `nobody`) açıkları ile yeni kafesin 19 denetimi. |
| `runs/f8-kacis/kacis.json` | Yalnız testte kurulan `f8-kacis-denemesi` paketinin 22 kaçış denemesi ve kaynak sınırı koşuları. |
| `runs/f8-sunucu-demo/` | Sağlık, yetkisiz istek, yetkili koşu, durum ve sonuç; XLSX F6 tam koşusuyla bayt bayt aynı (bc9bdcf2…). |
