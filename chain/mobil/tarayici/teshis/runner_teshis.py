"""Yalnız CI teşhisi (APK'ya girmez). Değişmemiş Runner'ın Android'de RUNNER_UNAVAILABLE'ı hangi satırda verdiğini yazar."""
import sys
import traceback

PY = sys.argv[1]
print("sys.platform:", sys.platform)
from skillchain import kafes, runner  # noqa: E402

print("kafes.PLATFORM:", kafes.PLATFORM, "platform_modulu:", kafes.platform_modulu())
try:
    runner.Environment(PY).check_isolation()
    print("check_isolation: tamam")
except Exception as hata:
    print("check_isolation:", repr(hata))
    for kare in traceback.extract_tb(hata.__traceback__):
        print("  ", kare.filename.split("site-packages/")[-1].split("zincir/")[-1], kare.lineno, kare.line)
with runner.Runner(runner.Catalog(), runner.Environment(PY)) as r:
    kod, govde = r.call("skillpack-eslestirici", "1.1.0",
                        "30d53b64a5b352c63bc8cfbe54c1d2e2e1f77d70fdc5f1db4b41f834a6d2651f",
                        b'{"cikti":"dil-kodu","girdiler":{"metin":"metin"},"islev":"dil-dil-tanima","kabul":"gelistirme","maks_derinlik":1,"uygulama":"dil"}')
    print("call:", kod, govde.decode("utf-8").strip(), "last_call:", r.last_call)
