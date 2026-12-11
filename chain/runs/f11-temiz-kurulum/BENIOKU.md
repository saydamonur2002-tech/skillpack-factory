# F11 temiz kurulum denemesi (11 Aralık 2026, 13:42 UTC)

DEMO.md'nin "Kurulum", "İlk senaryo", "Bütün senaryolar" ve "Sürüm" bölümleri yazıldığı gibi `temiz.sh`
içinde koşturuldu. Ortam: aynı bulut makinesi (Linux x86_64, kök, cgroup v1), ama

- boş bir kabukta (`env -i`; yalnız HOME, PATH, dil ve vekil/sertifika değişkenleri; `PY` ve `GITHUB_TOKEN` yok),
- `/home/skillpack-factory` altına GitHub'dan yeni klon (dal `f11-prototip`, commit 5d907d0),
- önceki `/home/py312` silinip yeniden kuruldu (`UV_NO_CACHE=1`).

Dosyalar: `kurulum.log` (bütün komutlar ve çıktıları), `surum.json` (`demo.py surum`), `demo-ilk/`
(`calistir aylik-satis`), `demo-hepsi/` (`calistir --hepsi`: 3 eşleşti, `github-satis` atlandı).

Sınır: farklı bir dağıtım, cgroup v2 ya da projeye yabancı bir kişinin elinde denenmedi.
