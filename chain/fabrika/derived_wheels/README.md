# Türetilmiş çevrimdışı wheel profilleri

Bu iki üretim tarifi kesin upstream PyPI wheel adını ve SHA-256 özetini doğrular. Kaynak Python kodu, yerel ikili dosya ve model verileri bayt düzeyinde korunur. Yeni dağıtım kimliği ve metadata değişiklikleri ZIP içindeki `SKILLPACK-PROVENANCE.json` dosyasında açıklanır. Lisans metinleri korunur. Üretim sonunda sabit çıktı SHA-256 özeti doğrulanır.

- Zeyrek 1.1.0: upstream belgelerindeki saf Python çalışma modu, zorunlu Rust hızlandırıcı metadata'sı kaldırılır. Model ve kaynak verileri değişmez.
- PocketSphinx 5.0.4: PCM Decoder çevrimdışı profili, yalnız mikrofon için kullanılan sounddevice metadata'sı kaldırılır. Orijinal lisans metnine ek olarak içindeki tam bileşen lisansları ve yerleşik akustik model bildirimi ayrı dosyalara alınır.

Tarifleri orijinal sabit wheel ile çalıştır:

```sh
python chain/fabrika/derived_wheels/zeyrek_python_profile.py <upstream-wheel> --output-dir <wheel-cache>
python chain/fabrika/derived_wheels/pocketsphinx_offline_profile.py <upstream-wheel> --output-dir <wheel-cache>
```

Katalogda kabul edilen arşiv varsa fabrika kilitteki SHA-256 özetiyle eşleşen wheel'i çevrimdışı önbelleğe geri alabilir. Runner kendi paket yerel dağıtımını denetler.
