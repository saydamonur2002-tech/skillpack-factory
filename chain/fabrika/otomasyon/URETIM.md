# SkillPack — çalıştırılabilir otomasyon paketi

Bu Linux x86_64 paketi kabulü tamamlanmış 221 otomasyon işini mevcut
Skillchain HTTP sunucusuna kaydeder. Her iş kimliği (`sp03-1-10` vb.) bir
planı, plan da tam sürüm ve SHA-256 özetiyle mevcut beceri arşivlerini seçer.
Yeni beceri kodu veya reçete tasarlanmaz. Reçetesiz 20 görev çalıştırılmaz.

## İçerik

- `plans/`: 221 kabul edilmiş plan
- `catalog/`: yalnız bu planların kullandığı, özeti doğrulanan beceri arşivleri
- `skillchain/`, `schema/`: mevcut Runner, yürütücü, sunucu, kafes ve şema
- `sunucu/isler.json`: 221 izinli işin sunucu kataloğu
- `evidence/`: üretim, tam Runner kabulü, HTTP API kabulü ve kapsam raporu
- `SHA256SUMS.json`: paketteki dosyaların özetleri (kendisi hariç)

## Çalıştırma

Linux x86_64, cgroup pids/memory, unshare ve mevcut Runner'ın kafes
gereksinimleri gerekir. Python 3.12 ortamı herkesçe okunabilir `/home`
altında olmalıdır; işçi `nobody` olarak çalıştırılır. Örnek kurulum:

```sh
sudo python3.12 -m venv /home/skillpack-py312
sudo /home/skillpack-py312/bin/python -m pip install --require-hashes --no-deps -r requirements-runtime.txt
PY=/home/skillpack-py312/bin/python
mkdir -p "$HOME/.local/share/skillpack"
chmod 700 "$HOME/.local/share/skillpack"
"$PY" -m skillchain.sunucu anahtar-ekle --kimlikler "$HOME/.local/share/skillpack/kimlik.json" \
  --ad operator --kapsam kosu:baslat --kapsam kosu:oku
sudo "$PY" -m skillchain.sunucu calistir --kimlikler "$HOME/.local/share/skillpack/kimlik.json" \
  --isler sunucu/isler.json --veri "$HOME/.local/share/skillpack/runs" \
  --worker-python "$PY" --adres 127.0.0.1 --port 8765
```

Sunucu yalnız geri döngü adresinde açılır, TLS yoktur. İnternete açmayın.
Kafes kabulü geçmezse işçi çalışmaz. Anahtarın düz değerini paylaşmayın
veya Git'e koymayın. Başka terminalden sağlık ve izinli iş/girdi şemalarını
okuyabilirsiniz:

```sh
curl -s http://127.0.0.1:8765/v1/saglik
curl -s -H "Authorization: Bearer $ANAHTAR" http://127.0.0.1:8765/v1/isler
```

Gerçek iş başlatmak için `POST /v1/kosular` çağrısına izinli iş kimliğini
ve girdi şemasına uygun `girdiler` nesnesini verin; koşu kimliğinden
durum ve sonuç alınır. Paket kendi kendine kişisel veri işlemez.
Kurulum ve süreç başlatma hedef Linux makinesinde yapılır; GitHub Actions
geçici ortamdır, sürekli hizmet veya Tauri/Temporal dağıtımı değildir.
SP09/Usta yayın onayı bu paketin kapsamına girmez.
