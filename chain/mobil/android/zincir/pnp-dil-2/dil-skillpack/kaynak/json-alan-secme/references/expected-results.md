# Beklenen sonuçlar

Bağımsız başvuru: jq 1.7'nin C uygulaması (https://github.com/jqlang/jq, `jq-1.7` etiketi, commit `11c528d04d76c9b9553781aa76b073e4f40da008`; kaynak arşivi jq-1.7.tar.gz sha256 `402a0d6975d946e6f4e484d1a84320414a0ff8eb6cf49d2c11d144d4d344db62`, decNumber'sız derlendi). Beklenenler beceri koşusundan önce, her ifade için ayrı süreçte `jq -c '<tanımlar> <ifade>'` çağrısına `veri` stdin'den verilerek alındı.

Eşleme: stdout'un ilk satırı varsa `deger` (jq'nun çıkış kodu ne olursa olsun); stdout boş ve çıkış 0 ise `bos`; stdout boş ve çıkış 3 (derleme hatası) ya da 5 (çalışma hatası) ise `hata`/`jq-hatasi`.

## ic-ice-alan

İç içe nesne ve dizi yolu.

- `.a.b[1].c` → jq çıkış 0, sonuç `{"deger": "d", "durum": "deger"}`

## nesne-kurma

Seçilen alanlardan yeni nesne.

- `{tumce:.ds.tumce,tur:"selam",arketip:.persona}` → jq çıkış 0, sonuç `{"deger": {"arketip": "bilge", "tumce": "Merhaba.", "tur": "selam"}, "durum": "deger"}`

## cok-ifade

Üç ifade aynı veri üzerinde.

- `.selam.selam` → jq çıkış 0, sonuç `{"deger": true, "durum": "deger"}`
- `.mesaj` → jq çıkış 0, sonuç `{"deger": "merhaba", "durum": "deger"}`
- `{m:.mesaj}` → jq çıkış 0, sonuç `{"deger": {"m": "merhaba"}, "durum": "deger"}`

## secme-suzme

select, map, add, if, //.

- `[.k[] | select(.n > 2) | .ad]` → jq çıkış 0, sonuç `{"deger": ["y", "z"], "durum": "deger"}`
- `.k | map(.n) | add` → jq çıkış 0, sonuç `{"deger": 15, "durum": "deger"}`
- `if (.k | length) > 2 then "cok" else "az" end` → jq çıkış 0, sonuç `{"deger": "cok", "durum": "deger"}`
- `.yok // "varsayilan"` → jq çıkış 0, sonuç `{"deger": "varsayilan", "durum": "deger"}`

## ifade-sayisi-1

Tek ifade (alt sınır).

- `length` → jq çıkış 0, sonuç `{"deger": 3, "durum": "deger"}`

## ifade-sayisi-16

16 ifade (üst sınır).

- `.[0]` → jq çıkış 0, sonuç `{"deger": 0, "durum": "deger"}`
- `.[1]` → jq çıkış 0, sonuç `{"deger": 1, "durum": "deger"}`
- `.[2]` → jq çıkış 0, sonuç `{"deger": 2, "durum": "deger"}`
- `.[3]` → jq çıkış 0, sonuç `{"deger": 3, "durum": "deger"}`
- `.[4]` → jq çıkış 0, sonuç `{"deger": 4, "durum": "deger"}`
- `.[5]` → jq çıkış 0, sonuç `{"deger": 5, "durum": "deger"}`
- `.[6]` → jq çıkış 0, sonuç `{"deger": 6, "durum": "deger"}`
- `.[7]` → jq çıkış 0, sonuç `{"deger": 7, "durum": "deger"}`
- `.[8]` → jq çıkış 0, sonuç `{"deger": 8, "durum": "deger"}`
- `.[9]` → jq çıkış 0, sonuç `{"deger": 9, "durum": "deger"}`
- `.[10]` → jq çıkış 0, sonuç `{"deger": 10, "durum": "deger"}`
- `.[11]` → jq çıkış 0, sonuç `{"deger": 11, "durum": "deger"}`
- `.[12]` → jq çıkış 0, sonuç `{"deger": 12, "durum": "deger"}`
- `.[13]` → jq çıkış 0, sonuç `{"deger": 13, "durum": "deger"}`
- `.[14]` → jq çıkış 0, sonuç `{"deger": 14, "durum": "deger"}`
- `.[15]` → jq çıkış 0, sonuç `{"deger": 15, "durum": "deger"}`

## ifade-uzunlugu-8192

8192 karakterlik ifade: 8181 x içeren dize sabiti ve ` | length`.

- `"xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx … xx" | length` → jq çıkış 0, sonuç `{"deger": 8181, "durum": "deger"}`

## tam-sayi-ust

2^53 - 1 değeri döner.

- `.n` → jq çıkış 0, sonuç `{"deger": 9007199254740991, "durum": "deger"}`
- `.n - 1` → jq çıkış 0, sonuç `{"deger": 9007199254740990, "durum": "deger"}`

## olmayan-alan

Olmayan alan null'dır, hata değildir.

- `.yok` → jq çıkış 0, sonuç `{"deger": null, "durum": "deger"}`
- `.yok.alt` → jq çıkış 0, sonuç `{"deger": null, "durum": "deger"}`
- `.a?` → jq çıkış 0, sonuç `{"deger": 1, "durum": "deger"}`

## bos-cikti

Çıktı vermeyen ifadeler.

- `empty` → jq çıkış 0, sonuç `{"durum": "bos"}`
- `.k[]` → jq çıkış 0, sonuç `{"durum": "bos"}`
- `.k[] | select(.x)` → jq çıkış 0, sonuç `{"durum": "bos"}`

## cok-cikti

Birden çok çıktıda yalnız ilki.

- `.k[]` → jq çıkış 0, sonuç `{"deger": 7, "durum": "deger"}`
- `1, 2` → jq çıkış 0, sonuç `{"deger": 1, "durum": "deger"}`
- `.k[0], error("x")` → jq çıkış 5, sonuç `{"deger": 7, "durum": "deger"}`

## derleme-hatasi

Geçersiz ifadeler ötekileri etkilemez.

- `.a |` → jq çıkış 3, sonuç `{"durum": "hata", "neden": "jq-hatasi"}`
- `bilinmeyen_islev` → jq çıkış 3, sonuç `{"durum": "hata", "neden": "jq-hatasi"}`
- `$tanimsiz` → jq çıkış 3, sonuç `{"durum": "hata", "neden": "jq-hatasi"}`
- `.a` → jq çıkış 0, sonuç `{"deger": null, "durum": "deger"}`

## calisma-hatasi

Çalışma hataları ötekileri etkilemez.

- `.a.b` → jq çıkış 5, sonuç `{"durum": "hata", "neden": "jq-hatasi"}`
- `.a | fromjson` → jq çıkış 5, sonuç `{"durum": "hata", "neden": "jq-hatasi"}`
- `.n / 0` → jq çıkış 5, sonuç `{"durum": "hata", "neden": "jq-hatasi"}`
- `error("dur")` → jq çıkış 5, sonuç `{"durum": "hata", "neden": "jq-hatasi"}`
- `.n` → jq çıkış 0, sonuç `{"deger": 1, "durum": "deger"}`

## unicode

ASCII dışı anahtar ve değer; tırnaksız ASCII dışı alan adı jq dilinde geçersizdir.

- `.["söz"]` → jq çıkış 0, sonuç `{"deger": "dosyayı sil 😀", "durum": "deger"}`
- `."çğ" | join("-")` → jq çıkış 0, sonuç `{"deger": "ı-İ", "durum": "deger"}`
- `.["söz"] | length` → jq çıkış 0, sonuç `{"deger": 13, "durum": "deger"}`
- `.["söz"] | ascii_downcase | split(" ")` → jq çıkış 0, sonuç `{"deger": ["dosyayı", "sil", "😀"], "durum": "deger"}`
- `.söz` → jq çıkış 3, sonuç `{"durum": "hata", "neden": "jq-hatasi"}`

## sayi-yazimi

Kayan noktalı sonuçlar; nan null olur.

- `.x * 2` → jq çıkış 0, sonuç `{"deger": 3, "durum": "deger"}`
- `.y / 2` → jq çıkış 0, sonuç `{"deger": 1, "durum": "deger"}`
- `.x + .y` → jq çıkış 0, sonuç `{"deger": 3.5, "durum": "deger"}`
- `nan` → jq çıkış 0, sonuç `{"deger": null, "durum": "deger"}`
- `[.x, .y] | add / 3` → jq çıkış 0, sonuç `{"deger": 1.1666666666666667, "durum": "deger"}`
