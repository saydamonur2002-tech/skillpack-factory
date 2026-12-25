"""Tablo becerilerinin ortak şema parçaları (tanim.py dosyaları kullanır; pakete girmez, şemaya açılır)."""

ONDALIK = "^-?[0-9]{1,32}(\\.[0-9]{1,8})?$"
SUTUN_ADI = {"type": "string", "minLength": 1}
TABLO = {
    "type": "object", "additionalProperties": False, "required": ["columns", "rows"],
    "description": "Ortak tablo: columns başlık adları (boş değil, benzersiz), rows her biri başlık genişliğinde metin satırları.",
    "properties": {
        "columns": {"type": "array", "minItems": 1, "uniqueItems": True, "items": SUTUN_ADI},
        "rows": {"type": "array", "items": {"type": "array", "items": {"type": "string"}}},
    },
}
TABLO_SONUC = {"type": "object", "additionalProperties": False, "required": ["table"],
               "properties": {"table": TABLO}}
