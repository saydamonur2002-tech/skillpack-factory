"""Real isolated Runner acceptance for explicit system views and serial settings."""
import json
import os
from pathlib import Path
import pty
import sys
import tempfile
import termios

CHAIN = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(CHAIN))
from skillchain.localsystem import SystemView, configure_serial
from skillchain.runner import Catalog, Environment, Runner
from skillchain.sozlesme import jcs
from test_category02_system import build_fixture, sample_fixture

PINS = {
    "system-metrics-summarize": "0466ec65d6ad9c68c956b7b1c3c778b2efd7c355acb1fe133600716a63ac6027",
    "hardware-report-parse": "b0ca01c4e0b694f7baac3d8431b333cec6445814256d368470d9769000b740b3",
    "peripheral-descriptor-parse": "84142001c671cb64eca7026f438b5608990124b2fa1cf8f261c72c6219bf2a5d",
}


def call(runner, name, request):
    code, output = runner.call(name, "0.1.0", PINS[name], jcs(request))
    body = json.loads(output)
    assert code == 0 and body["ok"], (name, code, body)
    return body["result"]


def main():
    with tempfile.TemporaryDirectory(prefix="skillpack-category02-system-") as folder:
        proc, sys_root = build_fixture(Path(folder))
        view = SystemView(proc, sys_root)
        with Runner(Catalog(CHAIN / "catalog"), Environment(sys.executable)) as runner:
            samples = sample_fixture(view, proc)
            metrics = call(runner, "system-metrics-summarize", samples)
            assert metrics == {"cpu_mean": "35.000", "cpu_max": "40.000", "memory_peak_bytes": 76800000}

            hardware = view.hardware()
            parsed = call(runner, "hardware-report-parse", {"text": hardware["text"]})
            assert parsed == {"fields": {"cpu_model": "Synthetic CPU", "cpu_online": "0-3", "numa_online": "0",
                                          "pci_devices": "1", "product_name": "Fixture Model",
                                          "system_vendor": "Fixture Vendor", "usb_devices": "2"}}
            assert hardware["pci"][0]["device_id"] == "5678"
            descriptor = view.usb_devices()["devices"][0]["descriptor"]
            parsed = call(runner, "peripheral-descriptor-parse", {"descriptor": descriptor})
            assert parsed == {"vendor_id": "abcd", "product_id": "1234", "serial": "fixture_01"}

            # Disposable PTY represents the caller's explicitly chosen serial device.
            master, slave = pty.openpty()
            try:
                configure_serial(os.ttyname(slave), 19200, 8, "none", 1)
                assert termios.tcgetattr(slave)[4:6] == [termios.B19200, termios.B19200]
            finally:
                os.close(slave)
                os.close(master)
            assert view.disks()["disks"][0]["bytes"] == 2097152
    print("Category 02: CPU/memory metrics, hardware report, USB descriptor and serial settings chains PASS")


if __name__ == "__main__":
    main()
