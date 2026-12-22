# İş kuralı

Kural sürümü `0.1.0`.

Beceri ifadeyi kendisi yorumlamaz; purejq'ya verir ve ilk çıktıyı alır. Öğrenilecek olan girdi ve çıktının biçimidir: `.ad` bir alanı seçer, `.a.b[1].c` iç içe yolu izler, `{tumce:.ds.tumce}` seçilen alandan yeni nesne kurar. Olmayan alan null'dır (`.yok`), hata değildir. `empty` ya da boş dizinin öğeleri (`.k[]`) çıktı vermez: `bos`. Metin olmayan değerde alan aramak (`.a.b`, `a` bir dize ise) çalışma hatasıdır.

İlk örnek `ornek-alan`. Diğer sınırlar ve beklenen sonuçlar [tests/vectors.json](tests/vectors.json) içinde vektör kimlikleriyle kayıtlı.
