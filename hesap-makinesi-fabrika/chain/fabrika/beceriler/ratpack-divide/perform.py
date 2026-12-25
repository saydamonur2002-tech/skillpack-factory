import ctypes
import os

import ratpack_ortak

# Köprü: derlenmiş Ratpack kitaplığındaki işlevleri çağırır; hesap yapmaz. Semboller g++ adlarıdır.
_TABAN, _DUYARLIK = 10, 32
_ISLEM = "_Z6divratPP4_ratS0_i"  # divrat(PRAT*, PRAT, int32_t)
_SABITLER = "_Z15ChangeConstantsji"  # ChangeConstants(uint32_t, int32_t)
_METINDEN = "_Z11StringToRatbSt17basic_string_viewIwSt11char_traitsIwEEbS2_ji"  # StringToRat
_METNE = "_Z11RatToStringB5cxx11RP4_rat12NumberFormatji"  # RatToString


def perform(girdi):
  kitaplik = ctypes.CDLL(os.path.join(os.path.dirname(ratpack_ortak.__file__), "libratpack.so"))
  sabitler, metinden, metne, islem = (kitaplik[ad] for ad in (_SABITLER, _METINDEN, _METNE, _ISLEM))
  sabitler.argtypes, sabitler.restype = [ctypes.c_uint32, ctypes.c_int32], None
  metinden.argtypes = [ctypes.c_bool, ctypes.c_size_t, ctypes.c_wchar_p, ctypes.c_bool, ctypes.c_size_t, ctypes.c_wchar_p,
                       ctypes.c_uint32, ctypes.c_int32]
  metinden.restype = ctypes.c_void_p
  metne.argtypes = [ctypes.c_void_p, ctypes.POINTER(ctypes.c_void_p), ctypes.c_int, ctypes.c_uint32, ctypes.c_int32]
  metne.restype = ctypes.c_void_p
  islem.argtypes, islem.restype = [ctypes.POINTER(ctypes.c_void_p), ctypes.c_void_p, ctypes.c_int32], None
  if not girdi["b"].strip("-0."):  # girdi kuralı: bölen sıfır (kaynak işlev C++ istisnası atar)
    raise ValueError("sifira bolme")
  sabitler(_TABAN, _DUYARLIK)
  a, b = (ctypes.c_void_p(metinden(m.startswith("-"), len(m.lstrip("-")), m.lstrip("-"), False, 0, "", _TABAN, _DUYARLIK))
          for m in (girdi["a"], girdi["b"]))
  islem(ctypes.byref(a), b, _DUYARLIK)
  dize = ctypes.create_string_buffer(32)  # std::wstring dönüş alanı (libstdc++: işaretçi, uzunluk)
  metne(dize, ctypes.byref(a), 0, _TABAN, _DUYARLIK)
  return ctypes.wstring_at(ctypes.c_void_p.from_buffer(dize, 0).value, ctypes.c_size_t.from_buffer(dize, 8).value)
