# hesap-makinesi-fabrika: dört işlem, Windows Hesap Makinesi açık kaynağındaki Ratpack'ten

Dört tek işlik Skillpack (sürüm 1.0.0): `ratpack-add`, `ratpack-subtract`, `ratpack-multiply`, `ratpack-divide`.
Kaynak: https://github.com/microsoft/calculator commit `e6b8a4e94b5a3e8c29d82372366b72fbf4bfdb5c`, MIT, `src/CalcManager/Ratpack/`
(`addrat`, `subrat`, `mulrat`, `divrat`; metin için `StringToRat`, `RatToString`, `ChangeConstants`).

Hesap kodu C++'tır ve kaynak satırı değişmeden derlenir; paketler onu ortak `ratpack-ortak` 1.0.0 dağıtımından `ctypes` ile yükler.
C/C++ köprü kodu yoktur; dış süreç başlatılmaz. Çalıştığı işlemci: linux-x86_64 (g++ 13.3.0 ile derlendi).

Fabrika ana daldandır (commit `51de297084385f06539ac3acdff49ad9db761a39`): `chain/fabrika/{uret.py,hat.py,tablo.py,sema.py,ROLLER.md}`,
`chain/skillchain/{__init__.py,sozlesme.py}`, `chain/sarmalayici/ana.py`, `chain/catalog/sales-csv-read-0.1.1.zip` bayt bayt aynı kopyalandı.
Runner ana daldaki `chain/skillchain/runner.py`.

| Yol | İçerik |
| --- | --- |
| `ortak-paket/` | `derle.sh` (derleme komutu), `wheel_yaz.py` (wheel'i belirlenimli yazar; hesap kodu içermez), kaynak `LICENSE`. |
| `bagimlilik/` | `ratpack_ortak-1.0.0-py3-none-linux_x86_64.whl` (48 057 bayt, SHA-256 `d8a96ad6…`; içinde `libratpack.so` 128 552 bayt, boş `__init__.py`, lisans) ve sarmalayıcının yedi eski arşivi; `SHA256SUMS`, `requirements.txt`, `ortam.sh`. Toplam 677 510 bayt. |
| `kaynak/calculator/` | Sabit commit'ten kaynak kanıtı: `rat.cpp`, `ratpak.h`, `CalculatorManagerTest.cpp`, `LICENSE`. |
| `chain/fabrika/beceriler/ratpack-*/` | Tanım dosyaları. `perform.py` köprüdür: kitaplığı yükler, g++ sembol adlarıyla çağırır. |
| `chain/fabrika/kayit/ratpack-*/` | Kilit ve hüküm. |
| `chain/catalog/` | Dört arşiv, her biri yaklaşık 153 KB (98 KB'ı değişmemiş kaynak kanıtı). |
| `kosu.py`, `kanit/` | Runner sürücüsü; ham kaynak kıyası, hakem ve Runner çıktıları. |

## Sonuç (25 Aralık 2026)

| Paket | Hakem | pytest | Runner (iki koşu) | Örnekler (deponun testinden) |
| --- | --- | --- | --- | --- |
| `ratpack-add` | PASS 9/9 | 9 geçti | 10/10, aynı | 1+2=3, 4+3=7, 4+4=8, 50+10=60 |
| `ratpack-subtract` | PASS 6/6 | 6 geçti | 7/7, aynı | 54−8=46 |
| `ratpack-multiply` | PASS 9/9 | 9 geçti | 10/10, aynı | −3×3=−9, 6×0.06=0.36, 20×2=40, 24×4=96 |
| `ratpack-divide` | PASS 8/8 | 8 geçti | 9/9, aynı | 1.5÷1.5=1; 1÷0 ve 0÷0 `INVALID_INPUT` |

`uret.py --denetle` dört arşivi yeniden kurdu, dördü aynı. Ortak kitaplık iki derlemede aynı özeti verdi.

Bölmenin ilk hakem koşusu çöktü (`kanit/ratpack-divide.fabrika-1-cokme.txt`): hakem geçersiz örnekleri şemadan geçirmeden doğrudan
`perform`'a verir, `divrat` sıfır bölende C++ istisnası atar (`terminate called after throwing an instance of 'unsigned int'`, çıkış 134).
Düzeltme: `ratpack-divide/perform.py` içine bölen sıfırsa `ValueError` veren iki satırlık girdi kuralı. Öteki üç pakette yok.

## Standarda uymayanlar ve açık noktalar

1. `SOURCE.md` içinde "(pypdf kurulu ortamda)" yazıyor (`uret.py` sabiti); §7.1 yeniden çalıştırma komutu için yanlış. Doğrusu aynı dosyanın son paragrafında.
2. §1 "Python 3 ile çalışan işlev paketleri" der; giriş `tool/main.py` Python'dur ama hesap derlenmiş C++ kitaplığındadır ve yalnız linux-x86_64'te çalışır.
3. Kaynak g++ 13 ile bayraksız derlenmez (`support.cpp:139: error: 'log2' was not declared in this scope`, `'ceil' was not declared`); `-include cmath` ve `-fPIC` bayrakları eklendi, kaynak değişmedi.
4. Köprü g++ sembol adlarına ve libstdc++'ın `std::wstring` bellek düzenine dayanır; `StringToRat` ve `RatToString` çağrıları ve işaret ayırma köprüdedir. Başka derleyici ya da libstdc++ sürümünde yeniden sınanmalıdır.
5. Kitaplığa derleyicinin başlık şablonlarından ve başlangıç kodundan giren parçalar GPL-3.0 + GCC Runtime Library Exception kapsamındadır; §4.4 listesinde ayrı bir kayıt değildir. `libstdc++` gömülmedi, ortamdan bağlanır; künyede bağımlılık olarak yazılamadı (Python paketi değil).
6. Bölme örneği dolaylıdır: testte iki sayılı ondalık bölmenin sonucunu doğrudan veren örnek yok; satır 498'deki ifadenin bölme adımı kullanıldı. Çıkarmada tek örnek var.
7. Sıfır bölen Runner'da şemada reddedilir (işçi açılmaz); paketin kendi kuralı yalnız hakemin doğrudan çağrısında çalışır.
8. Künyede `implementation.kind` `upstream_adapted` (`uret.py` sabiti); künye Python `3.12.14` der, koşular 3.12.3 ile yapıldı; kaynak kanıtı 15 Ratpack dosyasından yalnız ikisini taşır.
9. Fabrikanın hakemi §8.1 dış raporunu ve Agent Skills doğrulamasını üretmez; imza ve usta onayı yok (`usta_onayi` `pending`).

## Yeniden çalıştırma

```sh
sh ortak-paket/derle.sh <calculator commit çıkarımı> bagimlilik                               # ortak wheel; özet SHA256SUMS ile aynı
uv venv --python python3.12 /home/py312rp && sh bagimlilik/ortam.sh /home/py312rp/bin/python   # işçi ortamı, ağsız
cd chain && python fabrika/hat.py hakem ratpack-add       # hakem ortamı: işçi ortamı + künyedeki pytest ve bağımlılıkları
python kosu.py ratpack-add 1.0.0 --isci /home/py312rp/bin/python                               # Runner, kök kullanıcıyla
```
