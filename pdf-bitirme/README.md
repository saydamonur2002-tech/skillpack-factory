# PDF becerileri: bitirme kaydı (25 Aralık 2026)

Katalogdaki 11 PDF paketi (`chain/catalog/pdf-*-0.1.0.zip`, kaynak pypdf 6.17.0, BSD-3-Clause) yeniden üretilmedi ve
değiştirilmedi; yalnız pypdf kurulu ortamda denendi. Ana dal, fabrika ve paket kodu değişmedi. İmza ve usta onayı yok.

Ortam: `requirements-runtime.txt` + `requirements-pdf.txt` (`--require-hashes`, pypdf 6.17.0 özeti kilitli) + pytest 8.4.2.

| Adım | Sonuç | Kanıt |
| --- | --- | --- |
| Fabrikanın testi (`tests/test_fabrika.py`, hakem) | 11/11 geçti; hüküm kayıtlı hükümlerle aynı | `kanit/test_fabrika-pdf.log` |
| Runner, iki koşu | 353/353 çağrı (342 vektör + 11 bozuk JSON), iki koşu bayt bayt aynı | `kanit/runner-1.txt`, `runner-2.txt` |
| Gerçek iş: iki PDF'i birleştir, sayfa numarası ekle | Çalıştı; 3 + 1 sayfa → 4 sayfa, numaralar 1–4; iki koşunun çıktısı aynı özet | `is/`, `kanit/is-run-log-*.json` |

Gerçek iş depodaki yürütücüyle koştu, yeni betik yazılmadı:

```
cd chain && $PY -m skillchain.execute ../pdf-bitirme/is/pdf-birlestir-numarala.plan.json --out <dizin> --worker-python $PY
```

`is/girdi-1.pdf` ve `girdi-2.pdf`, `pdf-birlestir` paketinin kendi örneğindeki (`ornek-two-documents`) iki belgedir;
`is/birlesik-numarali.pdf` yürütücünün yazdığı çıktıdır.

## Standarda uymayan ya da eksik kalan yerler

- Depoda bağımlılık klasörü yok; pypdf PyPI'den, `requirements-pdf.txt` içindeki kilitli özetle kuruldu. pytest 8.4.2 ve
  onun bağımlılıkları özet denetimi olmadan kuruldu; künyedeki test bağımlılığı özetleriyle karşılaştırılmadı.
- Yürütücünün komut satırı girdileri yalnız metindir ve `bind` iki girdiden dizi kuramaz; bu yüzden iki PDF planın
  `params.pdfs` alanına Base64 olarak yazıldı, çalışma anında dosyadan verilmedi.
- Beceri girdisi en çok 65.536 bayttır (standart §5); Base64 ile yaklaşık 48 KB'tan büyük PDF işlenemez.
- Lisans ve güvenlik kapısı GECTI; PDF paketlerinde açık kritik/yüksek bulgu yok. Açık kalan: 51 orta (pypdf lisans ve
  kaynak dosyalarındaki e-posta deseni) ve 11 düşük bağımlılık bulgusu.
- Paket boyutları 208–968 KB; yaklaşık 420 KB'ı değişmemiş pypdf kaynak kanıtıdır (`references/upstream/`).
- Standardın §8 bağımsız doğrulayıcısı ve Agent Skills doğrulayıcısı çalıştırılmadı; künyelerde `usta_onayi: pending`.
