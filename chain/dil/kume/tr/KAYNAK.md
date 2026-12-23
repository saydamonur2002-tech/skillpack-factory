# Türkçe küme verisi: kaynak ve lisans

Usta (23 Aralık 2026): "Evet, bağla", "basit küme mimarisi unutma". Bu klasördeki iki dosya dışarıdan veri olarak alındı.

| Dosya | Kaynak | Lisans | Kullanım |
|---|---|---|---|
| `master-dictionary.dict` | Zemberek-NLP, Ahmet A. Akın ve katkıda bulunanlar. https://github.com/ahmetaa/zemberek-nlp (`morphology/src/main/resources/tr/master-dictionary.dict`) | Apache License 2.0 | Kök sözlüğü; kümeler bundan kurulur. Dosya değiştirilmedi. |
| `massive-tr-TR-test.jsonl` | MASSIVE 1.1, tr-TR. FitzGerald ve ark., "MASSIVE: A 1M-Example Multilingual Natural Language Understanding Dataset with 51 Typologically-Diverse Languages", Amazon, 2022. Alınan kopya: https://github.com/hussam-0412/massive-slot-filling (`data/raw/massive/tr-TR.jsonl`) | CC BY 4.0 | Yalnız sınav. Küçültüldü: yalnız test bölümü (2.974 satır) ve yalnız id, scenario, intent, utt alanları. Kümelere girmez. |

Apache-2.0 metni: https://www.apache.org/licenses/LICENSE-2.0 . CC BY 4.0 metni: https://creativecommons.org/licenses/by/4.0/ .

Kümeler (`kume-*.json`) `kur.py` ile sözlükten üretilir; elle yazılmaz.
