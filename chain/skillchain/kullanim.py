"""Sürecin kendi kaynak kullanımı, işletim sisteminden bağımsız (F0 / PAT-150 kaynak eşiği).

Linux ve macOS'ta getrusage; Windows'ta GetProcessTimes ve GetProcessMemoryInfo. Bellek her yerde
KB'dir (macOS getrusage'ın ru_maxrss değeri bayttır, burada KB'ye çevrilir).
"""

import os
import sys


def maxrss_kb(ru_maxrss):
    return ru_maxrss // 1024 if sys.platform == "darwin" else ru_maxrss


def kendi():
    """(işlemci_ms, en_yüksek_bellek_kb) bu süreç için."""
    if os.name != "nt":
        import resource
        ru = resource.getrusage(resource.RUSAGE_SELF)
        return round((ru.ru_utime + ru.ru_stime) * 1000), maxrss_kb(ru.ru_maxrss)
    import ctypes
    from ctypes import wintypes as w
    k32 = ctypes.WinDLL("kernel32", use_last_error=True)
    k32.GetCurrentProcess.restype = w.HANDLE
    k32.GetProcessTimes.argtypes = [w.HANDLE] + [ctypes.POINTER(w.FILETIME)] * 4
    k32.GetProcessTimes.restype = w.BOOL
    h = k32.GetCurrentProcess()
    t = [w.FILETIME() for _ in range(4)]
    k32.GetProcessTimes(h, *[ctypes.byref(x) for x in t])

    def ms(ft):
        return ((ft.dwHighDateTime << 32) | ft.dwLowDateTime) // 10000

    class Sayac(ctypes.Structure):
        _fields_ = [("cb", w.DWORD), ("PageFaultCount", w.DWORD), ("PeakWorkingSetSize", ctypes.c_size_t),
                    ("WorkingSetSize", ctypes.c_size_t), ("QuotaPeakPagedPoolUsage", ctypes.c_size_t),
                    ("QuotaPagedPoolUsage", ctypes.c_size_t), ("QuotaPeakNonPagedPoolUsage", ctypes.c_size_t),
                    ("QuotaNonPagedPoolUsage", ctypes.c_size_t), ("PagefileUsage", ctypes.c_size_t),
                    ("PeakPagefileUsage", ctypes.c_size_t)]
    sayac = Sayac()
    sayac.cb = ctypes.sizeof(sayac)
    psapi = ctypes.WinDLL("psapi", use_last_error=True)
    psapi.GetProcessMemoryInfo.argtypes = [w.HANDLE, ctypes.POINTER(Sayac), w.DWORD]
    psapi.GetProcessMemoryInfo.restype = w.BOOL
    psapi.GetProcessMemoryInfo(h, ctypes.byref(sayac), sayac.cb)
    return ms(t[2]) + ms(t[3]), sayac.PeakWorkingSetSize // 1024
