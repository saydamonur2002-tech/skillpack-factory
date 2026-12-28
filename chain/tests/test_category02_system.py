"""Category 02 environment tests with synthetic proc/sys and disposable PTY."""
import json
import os
from pathlib import Path
import pty
import subprocess
import sys
import termios

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from skillchain.localsystem import SystemView, configure_serial


def write(root, relative, content):
    path = root / relative
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8")


def build_fixture(root):
    proc = root / "proc"
    sys_root = root / "sys"
    write(proc, "stat", "cpu 100 0 50 850 0 0 0 0 500 200\n")
    write(proc, "meminfo", "MemTotal: 100000 kB\nMemAvailable: 25000 kB\n")
    write(proc, "cpuinfo", "processor : 0\nmodel name : Synthetic CPU\n")
    write(proc, "mounts", "/dev/fixture1 /mnt/test\\040space ext4 rw,nodev 0 0\n")
    write(sys_root, "devices/system/cpu/online", "0-3\n")
    write(sys_root, "devices/system/node/online", "0\n")
    write(sys_root, "class/dmi/id/sys_vendor", "Fixture Vendor\n")
    write(sys_root, "class/dmi/id/product_name", "Fixture Model\n")
    base = "devices/pci0000:00/0000:00:01.0"
    write(sys_root, f"{base}/vendor", "0x1234\n")
    write(sys_root, f"{base}/device", "0x5678\n")
    write(sys_root, f"{base}/class", "0x010802\n")
    (sys_root / "bus/pci/devices").mkdir(parents=True)
    (sys_root / "bus/pci/devices/0000:00:01.0").symlink_to(sys_root / base, target_is_directory=True)
    for name, value in {"idVendor": "ABCD", "idProduct": "1234", "serial": "fixture_01",
                        "manufacturer": "Fixture USB", "product": "Fixture Serial"}.items():
        write(sys_root, f"bus/usb/devices/1-2/{name}", value + "\n")
    write(sys_root, "bus/usb/devices/1-3/idVendor", "0001\n")
    write(sys_root, "bus/usb/devices/1-3/idProduct", "0002\n")
    for name, value in {"size": "4096", "queue/logical_block_size": "512", "queue/physical_block_size": "4096",
                        "removable": "0", "ro": "1"}.items():
        write(sys_root, f"block/fixture/{name}", value + "\n")
    return proc, sys_root


def sample_fixture(view, proc):
    counters = iter(("cpu 120 0 60 920 0 0 0 0 600 400", "cpu 140 0 80 980 0 0 0 0 700 500"))
    return view.metrics(2, 50, sleeper=lambda _seconds: write(proc, "stat", next(counters)))


def test_metrics_cpu_delta_and_memory(tmp_path):
    proc, sys_root = build_fixture(tmp_path)
    view = SystemView(proc, sys_root)
    assert sample_fixture(view, proc) == {"samples": [{"cpu_percent": 30.0, "memory_bytes": 76800000},
                                                        {"cpu_percent": 40.0, "memory_bytes": 76800000}]}


def test_metrics_invalid_counter_or_request(tmp_path):
    proc, sys_root = build_fixture(tmp_path)
    view = SystemView(proc, sys_root)
    with pytest.raises(ValueError):
        view.metrics(1, 50, sleeper=lambda _: None)
    with pytest.raises(ValueError):
        view.metrics(0, 50)
    with pytest.raises(ValueError):
        view.metrics(1, 1)
    write(proc, "meminfo", "MemTotal: 100 kB\nMemAvailable: 200 kB\n")
    with pytest.raises(ValueError, match="memory counters"):
        view.metrics(1, 50, sleeper=lambda _: write(proc, "stat", "cpu 120 0 60 920 0 0 0 0"))


def test_hardware_usb_and_pci_fixture(tmp_path):
    proc, sys_root = build_fixture(tmp_path)
    view = SystemView(proc, sys_root)
    report = view.hardware()
    assert report["text"] == ("cpu_model=Synthetic CPU\ncpu_online=0-3\nnuma_online=0\npci_devices=1\n"
                              "product_name=Fixture Model\nsystem_vendor=Fixture Vendor\nusb_devices=2")
    assert report["pci"] == [{"address": "0000:00:01.0", "vendor_id": "1234", "device_id": "5678",
                             "class_id": "010802"}]
    assert report["usb"] == [{"address": "1-2", "vendor_id": "abcd", "product_id": "1234",
                              "descriptor": "abcd:1234:fixture_01", "manufacturer": "Fixture USB", "product": "Fixture Serial"},
                             {"address": "1-3", "vendor_id": "0001", "product_id": "0002",
                              "descriptor": None, "manufacturer": None, "product": None}]


def test_disk_inventory_is_readonly(tmp_path):
    proc, sys_root = build_fixture(tmp_path)
    result = SystemView(proc, sys_root).disks()
    assert result == {"disks": [{"name": "fixture", "sectors_512": 4096, "bytes": 2097152,
                                 "logical_sector_bytes": 512, "physical_sector_bytes": 4096,
                                 "removable": False, "read_only": True}],
                      "mounts": [{"source": "/dev/fixture1", "target": "/mnt/test space", "filesystem": "ext4",
                                  "options": ["rw", "nodev"]}]}
    assert (sys_root / "block/fixture/size").read_text() == "4096\n"


def test_sysfs_symlink_outside_fixture_rejected(tmp_path):
    proc, sys_root = build_fixture(tmp_path)
    outside = tmp_path / "outside"
    outside.write_text("secret fixture")
    attribute = sys_root / "class/dmi/id/product_name"
    attribute.unlink()
    attribute.symlink_to(outside)
    with pytest.raises(ValueError, match="escapes"):
        SystemView(proc, sys_root).hardware()


def test_serial_configure_disposable_pty(tmp_path):
    master, slave = pty.openpty()
    try:
        assert configure_serial(os.ttyname(slave), 115200) == {"baud": 115200, "data_bits": 8,
                                                              "parity": "none", "stop_bits": 1}
        actual = termios.tcgetattr(slave)
        assert actual[4:6] == [termios.B115200, termios.B115200]
        assert actual[2] & termios.CSIZE == termios.CS8
        assert not actual[3] & (termios.ICANON | termios.ECHO)
        with pytest.raises(ValueError):
            configure_serial(os.ttyname(slave), 12345)
    finally:
        os.close(slave)
        os.close(master)
    path = tmp_path / "regular-file"
    path.write_bytes(b"fixture")
    with pytest.raises(ValueError):
        configure_serial(path, 9600)
    assert path.read_bytes() == b"fixture"


def test_system_cli_fixture(tmp_path):
    proc, sys_root = build_fixture(tmp_path)
    env = {**os.environ, "PYTHONPATH": str(Path(__file__).resolve().parents[1])}
    completed = subprocess.run([sys.executable, "-m", "skillchain.localsystem", "--proc-root", str(proc),
                                "--sys-root", str(sys_root), "disk-inventory"], input="{}", text=True,
                               capture_output=True, env=env, check=True)
    assert json.loads(completed.stdout)["result"] == SystemView(proc, sys_root).disks()
