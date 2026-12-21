# Önceden belirlenmiş beklenen sonuçlar

Bağımsız kıyas: git blob kimliği içeriğin SHA-1 özetidir (`blob <uzunluk>\0<içerik>`, git'in nesne biçimi). Beklenen içerik depodaki `chain/fixture/sales.csv` dosyasıdır; özeti blob kimliğiyle aynıdır. Boş blob kimliği `e69de29bb2d1d6434b8b29ae775ad8c2e48c5391` git'te sabittir.

Vektörler ağ kapalıyken koşar: `recorded_response` GitHub'ın kayıtlı yanıtıdır (test fixture'ı). Kayıtlı yanıtla alınan sonuç gerçek GitHub koşusunun yerine geçmez; o koşu ayrı kanıttır (`chain/runs/deney-api/canli.json`).

- read: blob 27dc998f6cc3278cc7951fd07ed5ae7b6b440204, kayıtlı 200 → status 200, content_text = chain/fixture/sales.csv
- empty-blob: blob e69de29bb2d1d6434b8b29ae775ad8c2e48c5391, kayıtlı 200 boş gövde → status 200, content_text ""
- missing-blob: blob 0000000000000000000000000000000000000000, kayıtlı 404 → status 404, content_text null (canlı GitHub da 404 döndü)
- mismatch, status-201, body-on-404: kayıtlı yanıt canlı yanıt kurallarına uymuyor → INVALID_INPUT
