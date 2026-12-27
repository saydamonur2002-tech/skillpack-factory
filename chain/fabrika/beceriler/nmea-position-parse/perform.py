import datetime
import re

import pynmea2

_NUMBER = re.compile(r"-?[0-9]{1,6}(?:\.[0-9]{1,6})?")
_TIME = re.compile(r"([0-9]{2})([0-9]{2})([0-9]{2})(?:\.([0-9]{1,9}))?")


def _degrees(text, digits, direction, letters, limit, signed):
    if not re.fullmatch(r"[0-9]{%d}\.[0-9]+" % digits, text) or direction not in letters or len(direction) != 1:
        raise ValueError("invalid coordinate")
    if float(text[digits - 2:]) >= 60 or abs(signed) > limit:
        raise ValueError("coordinate out of range")
    return round(signed, 7) + 0.0


def _time(message):
    text = message.data[message.name_to_idx["timestamp"]]
    if not text:
        return None
    match = _TIME.fullmatch(text)
    if not match or not isinstance(message.timestamp, datetime.time):
        raise ValueError("invalid time")
    hours, minutes, seconds, fraction = match.groups()
    return f"{hours}:{minutes}:{seconds}.{(fraction or '')[:3]:0<3}"


def _date(message):
    if message.sentence_type != "RMC" or not message.data[message.name_to_idx["datestamp"]]:
        return None
    if not isinstance(message.datestamp, datetime.date):
        raise ValueError("invalid date")
    return message.datestamp.isoformat()


def _fix_valid(message):
    if message.sentence_type == "GGA":
        if not isinstance(message.gps_qual, int):
            raise ValueError("invalid fix quality")
        return message.is_valid
    # RMC is_valid kullanılmaz: seyir durumu "V" yazan alıcıların geçerli konumunu reddeder.
    mode = message.mode_indicator if message.sentence_type == "RMC" else message.faa_mode
    return message.status == "A" and mode != "N"


def _altitude(message):
    text, unit = (message.data[message.name_to_idx[k]] for k in ("altitude", "altitude_units"))
    if not text:
        return None
    if not _NUMBER.fullmatch(text) or unit != "M":
        raise ValueError("invalid altitude")
    return message.altitude


def _satellites(message):
    if not message.num_sats:
        return None
    if not re.fullmatch(r"[0-9]{1,2}", message.num_sats):
        raise ValueError("invalid satellite count")
    return int(message.num_sats)


def perform(request):
    message = pynmea2.parse(request["sentence"], check=True)
    required = {"GGA": "altitude_units", "GLL": "status", "RMC": "datestamp"}[message.sentence_type]
    if len(message.data) <= message.name_to_idx[required]:
        raise ValueError("missing fields")
    valid, is_gga = bool(_fix_valid(message)), message.sentence_type == "GGA"
    latitude = longitude = altitude = None
    if valid:
        latitude = _degrees(message.lat, 4, message.lat_dir, "NS", 90, message.latitude)
        longitude = _degrees(message.lon, 5, message.lon_dir, "EW", 180, message.longitude)
        altitude = _altitude(message) if is_gga else None
    return {"talker": message.talker, "sentence_type": message.sentence_type, "fix_valid": valid,
            "latitude": latitude, "longitude": longitude, "utc_time": _time(message), "utc_date": _date(message),
            "altitude_m": altitude, "satellites": _satellites(message) if is_gga else None}
