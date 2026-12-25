# grist-ortak-fabrika: Grist hesap kodu ortak pakette

92 Grist Skillpack'i (sürüm 3.0.0) hesap kodunu ortak `grist-ortak` 1.0.0 dağıtımından alır; paketlerde kopyası yoktur.
Başlangıç: `claude/admiring-mccarthy-81acp4` dalı, `grist-ana-fabrika/` (92 paket 2.2.0, commit `d5075209`); o dal ve
paketleri değişmedi. Kaynak: https://github.com/gristlabs/grist-core commit `feea36f89ac0a73d72fe7e2e952f8122e7408fc6`,
Apache-2.0.

Fabrika ana daldandır (commit `51de297084385f06539ac3acdff49ad9db761a39`): `chain/fabrika/{uret.py,hat.py,tablo.py,sema.py,ROLLER.md}`,
`chain/skillchain/sozlesme.py`, `chain/sarmalayici/ana.py` ve `chain/catalog/sales-csv-read-0.1.1.zip` bu klasöre kopyalandı
(fabrika yollarını kendi konumundan çözer). 3.0.0 bayt bayt aynı kopyayla üretildi; 3.1.0 için `uret.py` üç satır değişti. Runner ana daldaki `chain/skillchain/runner.py`.

| Yol | İçerik |
| --- | --- |
| `ortak-paket/` | `grist_ortak.py`: 92 işlevin kullandığı tanımlar; her blok, başlığındaki kaynak dosyanın o satırlarının değiştirilmemiş kopyası. `pyproject.toml` (paketleme bilgisi), Grist `LICENSE.txt` ve `NOTICE.txt`. |
| `bagimlilik/` | Çalışma zamanı bağımlılıklarının tek yeri: yedi eski arşiv ve `grist_ortak-1.0.0-py3-none-any.whl`, `SHA256SUMS`, `requirements.txt`, ağsız kurulum betiği `ortam.sh`. |
| `kaynak/grist-core/` | Sabit kaynak baytları (GitHub'daki commit ile karşılaştırıldı, aynı). |
| `chain/fabrika/beceriler/<ad>/` | Tanım dosyaları. `tanim.py` içinde `EK_BAGIMLILIK` ortak paketi bildirir; `perform.py` işlevi `grist_ortak` modülünden alır. Vektörler, şemalar ve beklenen değerler 2.2.0 ile aynıdır. |
| `chain/fabrika/lisanslar/grist-core-LICENSE.txt` | Fabrikanın `EK_BAGIMLILIK` için okuduğu lisans metni (Grist `LICENSE.txt`, aynı baytlar). |
| `chain/fabrika/kayit/<ad>/` | Fabrikanın kilit ve hüküm kayıtları. |
| `chain/catalog/` | Üretilen 92 arşiv. |
| `kanit/` | Ham hakem ve Runner çıktıları. |

## Sonuç (25 Aralık 2026)

- Önce yalnız `grist-sum`: hakem PASS 9/9, pytest 9 geçti; Runner iki koşu 10/10, iki koşu aynı (`kanit/grist-sum.*`).
- Sonra öteki 91: hakem 92/92 PASS (592 vektör), her pakette pytest geçti (`kanit/fabrika.txt`, `chain/fabrika/kayit/`).
- Runner iki koşu, 92 paket, 684 çağrı: hepsinde çıkış kodu beklenenle ve yanıt doğrudan çağrıyla aynı; iki koşu bayt bayt
  aynı (`kanit/runner-1.txt`, `kanit/runner-2.txt`). Yanıtlar 2.2.0 koşusundaki yanıtlarla 92 pakette aynı.
- `uret.py --denetle` 92 arşivi yeniden kurdu, 92'si aynı.
- Boyut: 92 arşiv toplam 6 998 058 bayt (2.2.0) → 6 969 735 bayt (3.0.0); `grist-sum` 96 593 → 95 017 bayt. Ortak wheel
  20 588 bayt, bir kez. `tool/main.py` toplamı 1 828 743 → 1 727 408 bayt. Arşivin büyük kısmı değişmemiş kaynak kanıtı
  (`references/upstream/`, standart §4.2) ve sarmalayıcıdır; bunlar aynı kaldı.
- İmza ve usta onayı yok; künyelerde `usta_onayi` `pending`.

## 3.1.0: uyumsuzluk düzeltmeleri (25 Aralık 2026)

92 paket 3.1.0 olarak yeniden üretildi; 3.0.0 arşivleri katalogda duruyor. `perform.py` dosyaları, ortak paket, vektörler,
şemalar ve beklenen değerler değişmedi. Hakem 92/92 PASS (592 vektör, pytest geçti); Runner iki koşu 684/684 çağrı
beklenenle aynı, iki koşu bayt bayt aynı, yanıtlar 3.0.0 ile 92 pakette aynı (`kanit/3.1.0/`). `uret.py --denetle` 92/92 aynı.
92 arşiv toplam 6 961 731 bayt.

| Nokta | Standart | Durum |
| --- | --- | --- |
| `SOURCE.md` "(pypdf kurulu ortamda)" | §2 `SOURCE.md`, §7.1 yeniden çalıştırma komutu | Giderildi: `UPSTREAM["oracle_ortami"]`. |
| `implementation.kind` `upstream_adapted` | §3, §4.3 | Giderildi: `UPSTREAM["tur"]` = `upstream_direct`; dağıtım ile commit bağı `SOURCE.md` içinde. |
| Test bağımlılıkları ağdan | §3 çevrimdışı doğrulama | Giderildi: beş test arşivi `bagimlilik/` içinde, `requirements-test.txt`; iki ortam da yalnız bu klasörden, ağsız kuruldu. |
| `from grist_ortak import …` satırı, modül başlıkları, `pyproject.toml` | Standart ihlali değil (§4.5 değişiklik bildirimi başlıkla karşılanır) | Duruyor; kaldırılırsa paket kodu ortak yerden alamaz. |
| Fabrika dosyalarının klasördeki kopyası | Standart ihlali değil | Duruyor. `uret.py` kopyası artık ana daldan üç satır farklı (`kanit/uret-oneri.diff`); öteki dosyalar bayt bayt aynı. |

Ana dal için öneri `kanit/uret-oneri.diff` içindedir (ana dala uygulanmadı). Yeni üç anahtar verilmezse üretici eski metni
yazar: düzeltilmiş `uret.py` ana daldaki 367 beceriyi `--denetle` ile bayt bayt aynı kurdu.

Standarda hâlâ uymayanlar: işçi Python'u 3.12.3, künye 3.12.14 yazıyor (§3; Runner yalnız ana.alt sürümü denetler);
dış denetim raporu `<ad>-<sürüm>.validation.json` ve SP01–SP09 kapı koşusu yok, Agent Skills doğrulayıcısı çalıştırılmadı
(§8, §8.1); sonuç sonlu değilse ya da 2^53−1'i aşarsa sarmalayıcı `INTERNAL_ERROR` yerine hata iziyle çıkar (§5.2;
`sarmalayici/ana.py`, değiştirilmedi); usta onayı ve imza yok (SP09). `denetim.producer_version` 0.2.0 kaldı, oysa
klasördeki üretici ana daldaki 0.2.0'dan üç satır farklı.

## Yeniden çalıştırma

```sh
(cd ortak-paket && SOURCE_DATE_EPOCH=315532800 uv build --wheel)        # wheel özeti bagimlilik/SHA256SUMS ile aynı
uv venv --python python3.12 /home/py312g1 && sh bagimlilik/ortam.sh /home/py312g1/bin/python          # işçi, ağsız
uv venv --python python3.12 /home/py312g1-hakem && sh bagimlilik/ortam.sh /home/py312g1-hakem/bin/python
(cd bagimlilik && unshare --net -- uv pip install --python /home/py312g1-hakem/bin/python --offline --no-index \
  --no-deps --require-hashes --find-links . -r requirements-test.txt)                                  # hakem, ağsız
(cd chain && /home/py312g1-hakem/bin/python fabrika/hat.py hakem grist-sum)
/home/py312g1-hakem/bin/python kosu.py grist-sum 3.1.0 --isci /home/py312g1/bin/python --katalog chain/catalog   # kök kullanıcıyla
```

`kosu.py` eski daldaki `grist/kosu.py` dosyasının değiştirilmemiş kopyasıdır (commit `d5075209`); bu klasörden çalışınca
depo kökündeki `chain/skillchain` Runner'ını kullanır.
