#!/system/bin/sh
# Telefonda (adb run-as) çalışma ortamının parçalarını tek tek dener: jq, python3, sor_leibniz.
K=/data/user/0/org.skillpack.mobil/files/zincir
export LD_LIBRARY_PATH=$(dirname "$(readlink $K/bin/jq)") PYTHONHOME=$K/python LC_ALL=C
echo 1 | $K/bin/jq -c . ; echo "jq çıkış $?"
$K/bin/jq --version
$K/bin/python3 -c "import sys, json, hashlib; print(sys.version)"; echo "python çıkış $?"
echo x | $K/leibniz-cikti/sor_leibniz /dev/null /dev/null > /dev/null; echo "sor_leibniz çıkış $?"
echo a | sha256sum; echo "sha256sum çıkış $?"
