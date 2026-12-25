# grist-ortak-fabrika: Grist hesap kodu ortak pakette

92 Grist Skillpack'i (sürüm 3.0.0) hesap kodunu ortak `grist-ortak` 1.0.0 dağıtımından alır; paketlerde kopyası yoktur.
Başlangıç: `claude/admiring-mccarthy-81acp4` dalı, `grist-ana-fabrika/` (92 paket 2.2.0, commit `d5075209`); o dal ve
paketleri değişmedi. Kaynak: https://github.com/gristlabs/grist-core commit `feea36f89ac0a73d72fe7e2e952f8122e7408fc6`,
Apache-2.0.

Fabrika ana daldandır (commit `51de297084385f06539ac3acdff49ad9db761a39`): `chain/fabrika/{uret.py,hat.py,tablo.py,sema.py,ROLLER.md}`,
`chain/skillchain/sozlesme.py`, `chain/sarmalayici/ana.py` ve `chain/catalog/sales-csv-read-0.1.1.zip` bu klasöre bayt bayt
aynı kopyalandı (fabrika yollarını kendi konumundan çözer); kod değişmedi. Runner ana daldaki `chain/skillchain/runner.py`.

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

## Fabrikanın sabit metinlerinden gelenler

1. `SOURCE.md` içinde "Yeniden çalıştırma: … (pypdf kurulu ortamda)" yazıyor (`uret.py` sabiti). Grist için yanlıştır; aynı
   dosyanın son paragrafı doğrusunu yazar.
2. Künyede `implementation.kind` `upstream_adapted` (`uret.py` sabiti).

## Yeniden çalıştırma

```sh
(cd ortak-paket && SOURCE_DATE_EPOCH=315532800 uv build --wheel)        # wheel özeti bagimlilik/SHA256SUMS ile aynı
uv venv --python python3.12 /home/py312go && sh bagimlilik/ortam.sh /home/py312go/bin/python   # işçi ortamı, ağsız
cd chain && python fabrika/hat.py hakem grist-sum                       # hakem; bu ortamda ayrıca künyedeki pytest kurulu
```

Runner çağrısı: eski daldaki `grist/kosu.py` (ana daldaki `chain/skillchain` ile, `--katalog chain/catalog`,
`--isci /home/py312go/bin/python`), kök kullanıcıyla. Hakem ortamına pytest ve dört bağımlılığı künyedeki sürüm ve
özetlerle PyPI'dan kuruldu; işçi ortamı yalnız `bagimlilik/` klasöründen kuruldu.
