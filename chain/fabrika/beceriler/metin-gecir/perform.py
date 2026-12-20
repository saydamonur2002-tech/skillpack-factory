def perform(request):
    metin = request["metin"]
    if metin is None:
        raise ValueError("metin yok")
    return metin
