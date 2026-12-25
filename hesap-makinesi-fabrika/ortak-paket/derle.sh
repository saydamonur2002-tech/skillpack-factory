#!/bin/sh
# Ratpack'i (calculator deposu, commit e6b8a4e94b5a3e8c29d82372366b72fbf4bfdb5c, src/CalcManager/Ratpack) kaynak değişmeden derler
# ve ratpack_ortak wheel'ini kurar. Kullanım: sh derle.sh <commit çıkarımının kökü> <çıktı dizini>
# -include cmath: support.cpp log2 ve ceil kullanır ama <cmath> eklemez (g++ 13'te hata); -fPIC: paylaşımlı kitaplık.
set -eu
BURASI="$(cd "$(dirname "$0")" && pwd)"
KAYNAK="$1/src/CalcManager"
CIKTI="$(mkdir -p "$2" && cd "$2" && pwd)"
GECICI="$(mktemp -d)"
(cd "$KAYNAK" && g++ -std=c++17 -O2 -fPIC -shared -include cmath -I. -o "$GECICI/libratpack.so" Ratpack/*.cpp)
python3 -I -B "$BURASI/wheel_yaz.py" "$GECICI/libratpack.so" "$BURASI/LICENSE" "$CIKTI"
rm -rf "$GECICI"
