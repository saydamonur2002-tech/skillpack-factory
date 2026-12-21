# İş kuralı

Kural sürümü `0.2.0`.

Tek iş: verilen depo ve blob kimliği için blob içeriğini okumak. Ana makine sabit, yalnız GET, yönlendirme yok, en çok 200000 bayt. Kayıtlı yanıt verilirse ağa çıkılmaz, aynı kurallar kayıtlı yanıta uygulanır.

İlk örnek `read`. Diğer durumlar [tests/vectors.json](tests/vectors.json) içinde.
