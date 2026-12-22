---
name: skillpack-json-alan-secme
description: "Bir JSON değerinden jq ifadeleriyle alan seçer: her ifadenin ilk çıktısını verir; bir verinin alanları okunacak, süzülecek ya da seçilen alanlardan yeni bir JSON kurulacaksa seçilir."
---

# skillpack-json-alan-secme

Onay bekliyor (usta onayı yok).

Tek işi: verilen JSON değeri üzerinde verilen jq ifadelerini hesaplayıp her birinin ilk çıktısını vermek.

## Girdi

- `veri`: ifadelerin girdisi olan JSON değeri (her tür).
- `ifadeler`: 1-16 jq ifadesi, her biri 1-8192 karakter. Her ifade aynı `veri` üzerinde, ötekilerden bağımsız hesaplanır; biri hata verirse ötekiler etkilenmez.
- `tanimlar`: isteğe bağlı, en çok 8192 karakter. Her ifadenin önüne bir boşlukla eklenen jq tanımları (`def ad: ...;`).

## Çıktı

`sonuclar`: ifadelerle aynı sırada ve aynı sayıda.

- `{"durum":"deger","deger":...}`: ifadenin ilk çıktısı. İfade birden çok çıktı verse de gerisi hesaplanmaz.
- `{"durum":"bos"}`: ifade çıktı vermedi.
- `{"durum":"hata","neden":...}`: `jq-hatasi` (ifade jq dilinde geçerli değil, tanımsız ad kullanıyor ya da hesap sırasında hata verdi; ikisi ayırt edilmez), `kapsam-disi` (aşağıdaki adlardan biri geçiyor), `sayi-siniri` (sonuçta mutlak değeri 2^53 - 1'i aşan tam sayı var).

Birim yoktur. Metin UTF-8'dir. jq'nun hata iletisi yanıta konmaz.

## Kural

İfadeyi purejq 0.3.1 hesaplar (jq dilinin saf Python uygulaması; kaynağı pakette, değiştirilmedi). Bu pakette jq dilini yorumlayan başka kod yoktur. Sonuç jq'nun kendi JSON yazımından geçer: `nan` null olur, sonsuz en büyük çift duyarlıklı sayıya döner, tam değerli kayan sayı tam sayı yazılır.

Kapsam dışı adlar (sonucu çağrıdan çağrıya değişebilir ya da işlevin dışına dokunur): `now`, `localtime`, `gmtime`, `mktime`, `strftime`, `strflocaltime`, `strptime`, `todate`, `fromdate`, `date`, `todateiso8601`, `fromdateiso8601`, `dateadd`, `datesub`, `env`, `$ENV`, `input`, `inputs`, `input_line_number`, `input_filename`, `debug`, `stderr`, `halt`, `halt_error`, `builtins`. Bu adlardan biri çağrı ya da tanım olarak geçen ifade hesaplanmaz.

## Önkoşullar

Python 3.13.18. Ek dağıtım gerekmez. Ağ kullanılmaz, dosya yazılmaz.

[Girdi şeması](schema/input.schema.json) ve [çıktı şeması](schema/output.schema.json).

Hata davranışı: şemaya ya da yukarıdaki koşullara uymayan girdi `INVALID_INPUT` döndürür, çıkış kodu 2. Bozuk JSON `INVALID_JSON`, 65536 baytı aşan girdi `INPUT_TOO_LARGE` (çıkış 2). Beklenmeyen iç hata `INTERNAL_ERROR`, çıkış 3. Sınırlar künyenin `limits` alanında.

## Örnekler

Geçerli çağrı, `ornek-alan` vektörü. Çıkış kodu 0.

```sh
printf '%s' '{"ifadeler":[".ad"],"veri":{"ad":"kitap","sayi":3}}' | python -B tool/main.py
echo "$?"
```

Geçersiz çağrı, `ifade-yok` vektörü. `INVALID_INPUT`, çıkış kodu 2.

```sh
printf '%s' '{"ifadeler":[],"veri":{}}' | python -B tool/main.py
echo "$?"
```

## Kapsam kimlikleri

- `alan-yolu`: Alan ve dizi yoluyla seçme. Vektör: ornek-alan, ic-ice-alan, cok-ifade, secme-suzme.
- `cok-ifade`: Aynı veri üzerinde birden çok ifade. Vektör: cok-ifade.
- `nesne-kurma`: Seçilen alanlardan yeni nesne ya da dizi kurma. Vektör: nesne-kurma, secme-suzme.
- `tanimli`: `tanimlar` verilir, ifadeler tanımları kullanır. Vektör: tanimli.
- `ifade-sayisi`: `ifadeler` 1-16 öğe; 0 ve 17 geçersiz. Vektör: ifade-sayisi-1, ifade-sayisi-16.
- `ifade-uzunlugu`: Bir ifade 1-8192 karakter; boş ve 8193 geçersiz. Vektör: ifade-uzunlugu-8192.
- `tam-sayi-siniri`: Sonuçtaki tam sayılar mutlak değerce en çok 2^53 - 1; aşan sonuç `sayi-siniri`. Vektör: tam-sayi-ust, tam-sayi-asim.
- `bos-cikti`: Çıktı vermeyen ifade `bos` döner. Vektör: bos-cikti.
- `calisma-hatasi`: Hesap sırasındaki jq hatası `jq-hatasi` döner, öteki ifadeler etkilenmez. Vektör: calisma-hatasi.
- `cok-cikti`: Birden çok çıktıdan yalnız ilki döner; sonraki çıktıların hatası sonucu değiştirmez. Vektör: cok-cikti.
- `derleme-hatasi`: Geçersiz ifade ya da tanımsız ad `jq-hatasi` döner. Vektör: derleme-hatasi.
- `kapsam-disi`: Saat, ortam, girdi akışı, stderr ve çıkış adları hesaplanmaz. Vektör: kapsam-disi.
- `olmayan-alan`: Olmayan alan hata değil, null değeridir. Vektör: olmayan-alan.
- `sayi-yazimi`: Sayılar jq'nun yazımıyla döner; `nan` null olur. Vektör: sayi-yazimi.
- `unicode`: ASCII dışı anahtar ve değerler; tırnaksız ASCII dışı alan adı jq dilinde geçersizdir. Vektör: unicode.
- `gecersiz`: Şemaya uymayan girdi `INVALID_INPUT` döndürür. Vektör: ek-alan, ifade-17, ifade-8193, ifade-bos, ifade-metin-degil, ifade-yok, tanimlar-metin-degil, veri-eksik.
- `cagri`: Çağrı sözleşmesi sınırları (65.536 bayt girdi, tek JSON nesnesi); tests/test_contract.py.

Bağımsız kıyası olmayan sınıflar: `kapsam-disi` ve `tam-sayi-siniri` aşımı bu paketin kendi kurallarıdır (sözleşme vektörü); `tanimli` ve ilk örnek purejq'nun doğrudan çağrısıyla kıyaslandı. jq'dan bilinen farklar: jq tanımsız adı derlemede yakalar, purejq ancak o ad hesaplanırken; bu yüzden hesaplanmayan dalda tanımsız ad olan ifade (`if true then 1 else tanimsiz end`) jq 1.7'de hata, burada 1 verir. `ltrimstr` dize olmayan girdide jq 1.7'de girdiyi aynen verir, purejq'da hata verir.
