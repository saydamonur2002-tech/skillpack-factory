import re

_VERSION = re.compile(r"VERSION_([0-9]+)_([0-9]+)_([0-9]+)")
_LATEST = (1, 5, 0)


def _instruction(opcode, *args):
    return ",".join(f"{len(e)}.{e}" for e in (opcode, *args)) + ";"


def perform(request):
    if request["server_opcode"] != "args":
        raise ValueError("server did not answer with args")
    names, parameters = request["arg_names"], request["parameters"]
    version, values = (1, 0, 0), []
    for i, name in enumerate(names):
        match = _VERSION.fullmatch(name) if i == 0 else None
        if match:
            version = tuple(int(g) for g in match.groups())
            if max(version) > 2147483647:
                raise ValueError("version number out of range")
            version = min(version, _LATEST)
            values.append("VERSION_%d_%d_%d" % version)
        else:
            values.append(parameters.get(name, ""))
    reply = [_instruction("size", *(str(int(request[k])) for k in ("width", "height", "dpi"))),
             _instruction("audio", *request["audio_mimetypes"]), _instruction("video", *request["video_mimetypes"]),
             _instruction("image", *request["image_mimetypes"])]
    if version >= (1, 1, 0) and "timezone" in request:
        reply.append(_instruction("timezone", request["timezone"]))
    if version >= (1, 5, 0) and "name" in request:
        reply.append(_instruction("name", request["name"]))
    reply.append(_instruction("connect", *values))
    return {"select": _instruction("select", request["protocol"]), "reply": "".join(reply),
            "protocol_version": "VERSION_%d_%d_%d" % version,
            "unused_parameters": sorted(set(parameters) - set(names))}
