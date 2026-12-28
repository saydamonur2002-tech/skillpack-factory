"""Explicit Linux system/device environment operations, outside Skill Runner.

Procfs and sysfs reads use fixed attributes under caller-selected roots. Serial
configuration requires a separately supplied character-device path.
"""
import argparse
import json
import os
from pathlib import Path
import re
import stat
import sys
import termios
import time
import tty

_MAX_TEXT = 1024 * 1024
_HEX4 = re.compile(r"[0-9a-fA-F]{4}")
_SERIAL = re.compile(r"[A-Za-z0-9_-]{1,64}")
_MOUNT_ESCAPE = re.compile(r"\\(040|011|012|134)")


def _integer(value, lower, upper):
    if type(value) is not int or not lower <= value <= upper:
        raise ValueError("invalid integer parameter")
    return value


class SystemView:
    """Read only fixed attributes from explicit Linux procfs/sysfs roots."""

    def __init__(self, proc_root, sys_root):
        self.proc = Path(proc_root).resolve(strict=True)
        self.sys = Path(sys_root).resolve(strict=True)
        if not self.proc.is_dir() or not self.sys.is_dir():
            raise ValueError("system roots must be directories")

    @staticmethod
    def _path(root, relative):
        path = (root / relative).resolve(strict=True)
        if not path.is_relative_to(root):
            raise ValueError("system attribute escapes its root")
        return path

    def _read(self, root, relative, *, limit=_MAX_TEXT, optional=False):
        try:
            path = self._path(root, relative)
            with path.open("rb") as source:
                data = source.read(limit + 1)
        except (FileNotFoundError, PermissionError):
            if optional:
                return None
            raise
        if len(data) > limit:
            raise ValueError("system attribute exceeds read limit")
        return data.decode("utf-8").strip()

    def _entries(self, root, relative):
        try:
            directory = self._path(root, relative)
            return sorted(item.name for item in directory.iterdir())
        except FileNotFoundError:
            return []

    def _cpu(self):
        first = self._read(self.proc, "stat").splitlines()[0].split()
        if first[0] != "cpu" or len(first) < 9:
            raise ValueError("invalid aggregate CPU stat")
        times = [int(item) for item in first[1:9]]
        if any(value < 0 for value in times):
            raise ValueError("negative CPU time")
        # guest and guest_nice are already included in user and nice.
        return times

    def _memory(self):
        values = {}
        for line in self._read(self.proc, "meminfo").splitlines():
            name, sep, value = line.partition(":")
            if sep and name in {"MemTotal", "MemAvailable"}:
                fields = value.split()
                if len(fields) != 2 or fields[1] != "kB":
                    raise ValueError("invalid memory unit")
                values[name] = int(fields[0]) * 1024
        total, available = values["MemTotal"], values["MemAvailable"]
        if not 0 <= available <= total <= 9007199254740991:
            raise ValueError("invalid memory counters")
        return total - available

    def metrics(self, count=1, interval_ms=1000, *, sleeper=time.sleep):
        """Collect CPU delta and used memory samples for system-metrics-summarize."""
        _integer(count, 1, 100)
        _integer(interval_ms, 50, 5000)
        before = self._cpu()
        samples = []
        for _ in range(count):
            sleeper(interval_ms / 1000)
            after = self._cpu()
            delta = [new - old for old, new in zip(before, after)]
            total = sum(delta)
            if total <= 0 or any(value < 0 for value in delta):
                raise ValueError("CPU counters did not advance monotonically")
            idle = delta[3] + delta[4]
            samples.append({"cpu_percent": 100 * (total - idle) / total,
                            "memory_bytes": self._memory()})
            before = after
        return {"samples": samples}

    @staticmethod
    def _hex_id(value, width):
        if value is None:
            return None
        value = value.removeprefix("0x")
        if not re.fullmatch(r"[0-9a-fA-F]{" + str(width) + "}", value):
            raise ValueError("invalid hardware identifier")
        return value.lower()

    def pci_devices(self):
        devices = []
        for address in self._entries(self.sys, "bus/pci/devices"):
            if not re.fullmatch(r"[0-9a-fA-F]{4}:[0-9a-fA-F]{2}:[0-9a-fA-F]{2}\.[0-7]", address):
                continue
            base = f"bus/pci/devices/{address}"
            devices.append({"address": address.lower(),
                            "vendor_id": self._hex_id(self._read(self.sys, f"{base}/vendor"), 4),
                            "device_id": self._hex_id(self._read(self.sys, f"{base}/device"), 4),
                            "class_id": self._hex_id(self._read(self.sys, f"{base}/class"), 6)})
        return devices

    def usb_devices(self):
        devices = []
        for address in self._entries(self.sys, "bus/usb/devices"):
            if not re.fullmatch(r"(?:usb[0-9]+|[0-9]+-[0-9]+(?:\.[0-9]+)*)", address):
                continue
            base = f"bus/usb/devices/{address}"
            vendor = self._hex_id(self._read(self.sys, f"{base}/idVendor", optional=True), 4)
            product = self._hex_id(self._read(self.sys, f"{base}/idProduct", optional=True), 4)
            if vendor is None or product is None:
                continue
            serial = self._read(self.sys, f"{base}/serial", optional=True, limit=256)
            descriptor = f"{vendor}:{product}:{serial}" if serial and _SERIAL.fullmatch(serial) else None
            devices.append({"address": address, "vendor_id": vendor, "product_id": product,
                            "descriptor": descriptor,
                            "manufacturer": self._read(self.sys, f"{base}/manufacturer", optional=True, limit=256),
                            "product": self._read(self.sys, f"{base}/product", optional=True, limit=256)})
        return {"devices": devices}

    def hardware(self):
        """Read CPU/NUMA/DMI metadata and device IDs; prepare key=value report."""
        fields = {}
        cpu = self._read(self.proc, "cpuinfo", optional=True)
        if cpu:
            for line in cpu.splitlines():
                name, _, value = line.partition(":")
                if name.strip() in {"model name", "Hardware", "Processor"} and value.strip():
                    fields["cpu_model"] = value.strip()
                    break
        for key, relative in {"cpu_online": "devices/system/cpu/online",
                              "numa_online": "devices/system/node/online",
                              "system_vendor": "class/dmi/id/sys_vendor",
                              "product_name": "class/dmi/id/product_name",
                              "board_name": "class/dmi/id/board_name"}.items():
            value = self._read(self.sys, relative, optional=True, limit=4096)
            if value is not None:
                fields[key] = value.replace("\r", " ").replace("\n", " ")[:256]
        pci = self.pci_devices()
        usb = self.usb_devices()["devices"]
        fields["pci_devices"] = str(len(pci))
        fields["usb_devices"] = str(len(usb))
        text = "\n".join(f"{key}={value[:256]}" for key, value in sorted(fields.items()))
        return {"text": text, "pci": pci, "usb": usb}

    @staticmethod
    def _mount_field(value):
        return _MOUNT_ESCAPE.sub(lambda match: chr(int(match.group(1), 8)), value)

    def disks(self):
        """Read Linux /sys/block capacity/sector attributes and /proc/mounts."""
        disks = []
        for name in self._entries(self.sys, "block"):
            if not re.fullmatch(r"[A-Za-z0-9_.!-]+", name):
                continue
            base = f"block/{name}"
            sectors = int(self._read(self.sys, f"{base}/size"))
            sector_bytes = int(self._read(self.sys, f"{base}/queue/logical_block_size"))
            physical = int(self._read(self.sys, f"{base}/queue/physical_block_size"))
            removable = self._read(self.sys, f"{base}/removable")
            read_only = self._read(self.sys, f"{base}/ro")
            if sectors < 0 or sector_bytes <= 0 or physical <= 0 or removable not in {"0", "1"} or read_only not in {"0", "1"}:
                raise ValueError("invalid block device counters")
            disks.append({"name": name, "sectors_512": sectors, "bytes": sectors * 512,
                          "logical_sector_bytes": sector_bytes, "physical_sector_bytes": physical,
                          "removable": removable == "1", "read_only": read_only == "1"})
        mounts = []
        for line in self._read(self.proc, "mounts").splitlines():
            fields = line.split()
            if len(fields) != 6:
                raise ValueError("invalid mount entry")
            source, target, filesystem, options = map(self._mount_field, fields[:4])
            mounts.append({"source": source, "target": target, "filesystem": filesystem, "options": options.split(",")})
        return {"disks": disks, "mounts": mounts}


_BAUD = {rate: getattr(termios, f"B{rate}") for rate in (1200, 2400, 4800, 9600, 19200, 38400, 57600, 115200)}


def configure_serial(device, baud, data_bits=8, parity="none", stop_bits=1):
    """Apply explicit termios settings to an authorized Linux serial/TTY device."""
    if (type(baud) is not int or baud not in _BAUD or type(data_bits) is not int
            or data_bits not in (7, 8) or parity not in {"none", "even", "odd"}
            or type(stop_bits) is not int or stop_bits not in (1, 2)):
        raise ValueError("unsupported serial settings")
    path = Path(device).resolve(strict=True)
    fd = os.open(path, os.O_RDWR | os.O_NOCTTY | os.O_NONBLOCK | os.O_CLOEXEC | os.O_NOFOLLOW)
    try:
        if not stat.S_ISCHR(os.fstat(fd).st_mode) or not os.isatty(fd):
            raise ValueError("device is not a TTY character device")
        previous = termios.tcgetattr(fd)
        configured = termios.tcgetattr(fd)
        tty.cfmakeraw(configured)
        mask = termios.CSIZE | termios.PARENB | termios.PARODD | termios.CSTOPB
        configured[2] &= ~mask
        configured[2] |= termios.CS8 if data_bits == 8 else termios.CS7
        if parity != "none":
            configured[2] |= termios.PARENB
            if parity == "odd":
                configured[2] |= termios.PARODD
        if stop_bits == 2:
            configured[2] |= termios.CSTOPB
        configured[2] |= termios.CLOCAL | termios.CREAD
        configured[4] = configured[5] = _BAUD[baud]
        termios.tcsetattr(fd, termios.TCSANOW, configured)
        actual = termios.tcgetattr(fd)
        if actual[2] & mask != configured[2] & mask or actual[4:6] != configured[4:6]:
            termios.tcsetattr(fd, termios.TCSANOW, previous)
            raise ValueError("device did not accept requested serial settings")
    finally:
        os.close(fd)
    return {"baud": baud, "data_bits": data_bits, "parity": parity, "stop_bits": stop_bits}


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--proc-root", type=Path, default=Path("/proc"))
    parser.add_argument("--sys-root", type=Path, default=Path("/sys"))
    parser.add_argument("--device", type=Path, help="explicit serial device for peripheral-configure")
    parser.add_argument("operation", choices=["system-metrics-read", "hardware-probe", "peripheral-inventory",
                                               "disk-inventory", "peripheral-configure"])
    args = parser.parse_args(argv)
    try:
        request = json.load(sys.stdin)
        if not isinstance(request, dict):
            raise ValueError("request must be an object")
        if args.operation == "peripheral-configure":
            if args.device is None or not {"baud"} <= set(request) <= {"baud", "data_bits", "parity", "stop_bits"}:
                raise ValueError("invalid peripheral request")
            result = configure_serial(args.device, **request)
        else:
            view = SystemView(args.proc_root, args.sys_root)
            if args.operation == "system-metrics-read":
                if not set(request) <= {"count", "interval_ms"}:
                    raise ValueError("invalid metric request")
                result = view.metrics(**request)
            else:
                if request:
                    raise ValueError("unexpected system request fields")
                method = {"hardware-probe": view.hardware, "peripheral-inventory": view.usb_devices,
                          "disk-inventory": view.disks}[args.operation]
                result = method()
    except (OSError, ValueError, TypeError, KeyError, IndexError, termios.error):
        print('{"ok":false,"error":"operation_failed"}')
        return 2
    print(json.dumps({"ok": True, "result": result}, ensure_ascii=False, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
