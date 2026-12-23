---
name: skillpack-kosu-kaydedici
description: "Bir paket koşusunun adımlarını (paket adı, sürümü, arşiv özeti, girdisi, çıkış kodu, yanıtı) verildiği sırayla tek bir koşu kaydına yazar. Runner'dan geçen bir koşunun girdi ve çıktı değerleriyle kaydı gerektiğinde seçilir; bağ kurmaz, karşılaştırmaz, yeniden koşmaz."
---

# skillpack-kosu-kaydedici

## Görev

Verilen adımlardan koşu kaydı üretir. Saat, rastgele değer, ağ yoktur; aynı adımlar bayt bayt aynı kaydı verir.

## Girdi ve çıktı

- Girdi şeması: [schema/input.schema.json](schema/input.schema.json)
- Çıktı şeması: [schema/output.schema.json](schema/output.schema.json)
- `adimlar`: en az bir adım. Her adım: `paket`, `surum`, `arsiv_sha256` (64 hane), `girdi` (pakete verilen nesne), `cikis` (çıkış kodu, 0–255), `yanit` (paketin yanıt zarfı).
- Sonuç: `adim_sayisi` ve `adimlar`; her adımda `sira`, `paket`, `surum`, `arsiv_sha256`, `girdi`, `cikis`, `sonuc`, `cikti`.

## Kodun yaptığı

1. Adımlar veriliş sırasıyla numaralanır (`sira` 1'den başlar).
2. Yanıt ok=true ise `sonuc` "gecti", `cikti` yanıtın result değeri.
3. Yanıt ok=false ise `sonuc` hata kodu, `cikti` null. Başarısız adım kayıttan düşmez.
4. Çıkış kodu ile yanıt çelişiyorsa kayıt yazılmaz (INVALID_INPUT).
5. Bağ kurma, değer karşılaştırma, yeniden koşma yoktur. Paket koşuyu kendisi izlemez; adımları çağıran verir.

## Kapsam kimlikleri

- input_partitions: gecen-adim (bütün adımlar geçti), hatali-adim (en az bir adım hata verdi).
- boundaries: adim-sayisi (en az 1; boş liste reddedilir).
- known_edge_cases: duz-sonuc (result nesne değil), yinelenen-paket (aynı paket iki kez).
- Doğruluk düzeyi kismi: geçerli vektörler elle hesaba dayanır (tests/oracle/elle-hesap.md); geçersiz girdi vektörleri sözleşmeyle sınanır.

## Kullanım

Geçerli çağrı (vektör `gecen-adimlar`):

```sh
printf '%s' '{"adimlar": [{"paket": "oku", "surum": "0.1.0", "arsiv_sha256": "aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa", "girdi": {"metin": "x"}, "cikis": 0, "yanit": {"ok": true, "result": {"satir": 1}}}, {"paket": "yaz", "surum": "0.2.0", "arsiv_sha256": "bbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbb", "girdi": {"satir": 1}, "cikis": 0, "yanit": {"ok": true, "result": {"tamam": true}}}]}' | python3 -B tool/main.py; echo "çıkış $?"
```

Çıktı: `{"ok":true,"result":{"adim_sayisi":2,"adimlar":[{"arsiv_sha256":"aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa","cikis":0,"cikti":{"satir":1},"girdi":{"metin":"x"},"paket":"oku","sira":1,"sonuc":"gecti","surum":"0.1.0"},{"arsiv_sha256":"bbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbb","cikis":0,"cikti":{"tamam":true},"girdi":{"satir":1},"paket":"yaz","sira":2,"sonuc":"gecti","surum":"0.2.0"}]}}`, çıkış 0.

Geçersiz çağrı (vektör `bos-liste`): `{"adimlar": []}` -> `INVALID_INPUT`, çıkış 2.

## Hatalar

`INPUT_TOO_LARGE` (65.536 bayt), `INVALID_JSON`, `INVALID_INPUT` (şema dışı, çıkış kodu ile yanıt çelişkisi, hata kodu olmayan hata yanıtı), `INTERNAL_ERROR` (kayıt 65.536 baytı aşarsa).
