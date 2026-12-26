# PDF imza ve OCR yerel wheel tarifleri

İşlev paketleri, doğrulanmış sabit native wheel'lerden çalışır. Katalogdaki wheel'ler kilitli SHA-256 ile çevrimdışı fabrika önbelleğine yeniden alınabilir. Bu dizin native bağlayıcı kaynaklarını ve wheel üretim tarifini içerir. Kaynak sürümleri, model özetleri, lisanslar ve native ikili özetleri wheel içindeki `SOURCE-PROVENANCE.json` dosyasındadır.

- `rsa_sign.c`: OpenSSL 3.5.4 statik `libcrypto` ile eşleşen PKCS#8 RSA özel anahtarı ve X.509 sertifikası için SHA-256 PKCS#1 v1.5 imzası. Anahtar çağrının belleğinde işlenir. OpenSSL konfigürasyon dosyası yüklenmez. Apache-2.0 ve özgün MIT bağlayıcı lisansları.
- `ocr.cpp`: Tesseract 5.5.1 ve Leptonica 1.85.0 statik kaynak derlemesi. LSTM-only; `tessdata_fast` 4.1.0 `eng`/`tur` modelleri gerçek OCR ve sözcük kutuları verir. Apache-2.0, BSD-2-Clause ve MIT.

Ubuntu Linux x86-64, Python 3.12 ve GCC ile kaynakları `build-root/sources/{openssl,leptonica,tesseract,tessdata_fast}` altında `build_wheels.py` içindeki kesin commit'lere getir. `native/` altında bu bağlayıcıları ve `build_wheels.py` dosyasını kullan. CMake 3.31.6, GCC/G++ ve make ile derleme aşağıdaki kısıtlarla yapılır.

```sh
# ROOT: build-root'un mutlak yolu
cd "$ROOT/sources/openssl"
SOURCE_DATE_EPOCH=1759235860 ./Configure linux-x86_64 no-shared no-tests no-module no-legacy no-zlib no-comp no-ssl3 no-seed -fPIC -O1
SOURCE_DATE_EPOCH=1759235860 make -j2 build_libs
cd "$ROOT"
cmake -S sources/leptonica -B leptonica-build -DCMAKE_BUILD_TYPE=Release -DCMAKE_C_FLAGS_RELEASE='-O1 -DNDEBUG' -DCMAKE_POSITION_INDEPENDENT_CODE=ON -DCMAKE_INSTALL_PREFIX="$ROOT/prefix" -DBUILD_SHARED_LIBS=OFF -DBUILD_PROG=OFF -DSW_BUILD=OFF -DENABLE_ZLIB=OFF -DENABLE_PNG=OFF -DENABLE_GIF=OFF -DENABLE_JPEG=OFF -DENABLE_TIFF=OFF -DENABLE_WEBP=OFF -DENABLE_OPENJPEG=OFF
cmake --build leptonica-build --parallel 2
cmake --install leptonica-build
cmake -S sources/tesseract -B tesseract-build -DCMAKE_BUILD_TYPE=Release -DCMAKE_CXX_FLAGS_RELEASE="-O1 -DNDEBUG -ffile-prefix-map=$ROOT=." -DCMAKE_POSITION_INDEPENDENT_CODE=ON -DCMAKE_INSTALL_PREFIX="$ROOT/prefix" -DCMAKE_PREFIX_PATH="$ROOT/prefix" -DBUILD_SHARED_LIBS=OFF -DSW_BUILD=OFF -DOPENMP_BUILD=OFF -DGRAPHICS_DISABLED=ON -DDISABLED_LEGACY_ENGINE=ON -DENABLE_LTO=OFF -DENABLE_NATIVE=OFF -DBUILD_TRAINING_TOOLS=OFF -DBUILD_TESTS=OFF -DUSE_SYSTEM_ICU=OFF -DDISABLE_TIFF=ON -DDISABLE_ARCHIVE=ON -DDISABLE_CURL=ON -DINSTALL_CONFIGS=OFF
cmake --build tesseract-build --parallel 2
cmake --install tesseract-build
inc=$(python -c 'import sysconfig; print(sysconfig.get_path("include"))')
gcc -O2 -fPIC -shared -I"$inc" -Isources/openssl/include native/rsa_sign.c sources/openssl/libcrypto.a -Wl,--exclude-libs,ALL -Wl,-z,relro,-z,now -pthread -ldl -lm -o native/skillpack_rsa.cpython-312-x86_64-linux-gnu.so
g++ -std=c++17 -O2 -fPIC -shared -I"$inc" -I"$ROOT/prefix/include" native/ocr.cpp prefix/lib/libtesseract.a prefix/lib/libleptonica.a -Wl,--exclude-libs,ALL -Wl,-z,relro,-z,now -pthread -lm -o native/_native.cpython-312-x86_64-linux-gnu.so
strip --strip-unneeded native/skillpack_rsa.cpython-312-x86_64-linux-gnu.so native/_native.cpython-312-x86_64-linux-gnu.so
python native/build_wheels.py rsa --root "$ROOT" --output-dir "$ROOT/wheels"
python native/build_wheels.py ocr --root "$ROOT" --output-dir "$ROOT/wheels"
```

Derleme çıktısı değişirse yeni wheel dağıtım sürümü ve bağımlılık kilidi gereklidir; mevcut arşiv kimliği değiştirilmez. İzin dışı optional bileşenler derleme kapsamından çıkarılmıştır. Test oracle'ı PDF için OpenSSL CLI, OCR için aynı sabit Tesseract kaynak sürümünden gerçek CLI ve ayrı beklenen sonuçlardır.
