"""ODT becerilerinin ortak bağlaması (Open Document Skills). perform.py dosyalarından önce tool/main.py içine gömülür.

Kaynak: https://github.com/leiverkus/open-document-skills commit 5c9986b360e1e318fd8eff5d3538509dfad62a3b.
Kaynak dosyalar paketin references/upstream/ dizininde değişmeden durur ve oradan yüklenir; betiğin kendi main() işlevi çağrılır.
Saat çıktıya girmesin diye (standart §6, kullanıcı kararı) üç kayıtlı fark vardır:
  1) build_meta: belgeye o anki saati yazan iki satır (194-195) çıkarılmış kopyası özgününün yerine bağlanır.
  2) update_meta_for_edit: değiştirme zamanını yazan üç satır (315-317) çıkarılmış kopyası özgününün yerine bağlanır.
  3) Üretilen ODT arşivi, üyelerin sırası, içeriği ve sıkıştırma türü korunarak sabit 1980-01-01 tarihiyle yeniden yazılır.
İşaretli iki tanım (build_meta, update_meta_for_edit) kaynaktan kopyadır; geri kalan her şey bu pakete aittir (bağlama).
"""
import base64
import contextlib
import importlib
import io
import sys
import tempfile
import zipfile
from collections.abc import Callable, Mapping
from pathlib import Path
from xml.etree import ElementTree as ET


# ---- skills/odt/scripts/create_minimal_odt.py satır 185-193, 196 (194-195 çıkarıldı)


def build_meta(title: str | None) -> ET.Element:
    """Build office:document-meta with optional dc:title and current UTC creation-date."""
    root = ET.Element(q("office", "document-meta"), {q("office", "version"): "1.3"})
    meta = ET.SubElement(root, q("office", "meta"))
    if title:
        title_el = ET.SubElement(meta, q("dc", "title"))
        title_el.text = title
    return root


# ---- odf_lib/odf_common.py satır 279-314, 319-330 (315-317 çıkarıldı)
def update_meta_for_edit(
    meta_root: ET.Element,
    ns: Mapping[str, str],
    q_fn: Callable[[str, str], str],
) -> None:
    """Mark an edit in ``meta.xml``: modification-date, generator, editing-cycles.

    Locates or creates the ``<meta:modification-date>``, ``<meta:generator>``,
    and ``<meta:editing-cycles>`` elements under the document's ``<office:meta>``
    node. Modification-date is set to the current UTC ISO timestamp.
    Generator is set to ``open-document-skills/<VERSION>``. Editing-cycles is
    incremented (or initialised to ``1`` if absent or unparseable).

    Args:
        meta_root: The root of ``meta.xml`` (typically ``office:document-meta``).
        ns: Namespace prefix-to-URI mapping; must contain ``office`` and ``meta``.
        q_fn: Qualified-name builder, e.g. ``q("meta", "generator")``.

    Raises:
        SystemExit: If no ``office:meta`` element can be located or created.
    """
    office_ns: str = ns.get("office", "")
    meta_tag: str = f"{{{office_ns}}}meta"
    meta_el: ET.Element | None = meta_root.find(meta_tag)
    if meta_el is None:
        if local_name(meta_root.tag) == "meta":
            meta_el = meta_root
        else:
            raise SystemExit("office:meta element not found in meta.xml")

    def _find_or_create(tag: str) -> ET.Element:
        el: ET.Element | None = meta_el.find(tag)
        if el is None:
            el = ET.SubElement(meta_el, tag)
        return el

    gen_tag: str = q_fn("meta", "generator")
    gen_el: ET.Element = _find_or_create(gen_tag)
    gen_el.text = f"open-document-skills/{VERSION}"

    cycles_tag: str = q_fn("meta", "editing-cycles")
    cycles_el: ET.Element = _find_or_create(cycles_tag)
    current: int
    try:
        current = int((cycles_el.text or "0").strip())
    except ValueError:
        current = 0
    cycles_el.text = str(current + 1)


def odt_sabit_arsiv(veri):
    """ODT arşivini aynı üyelerle, sabit 1980-01-01 tarihiyle yeniden yazar."""
    kaynak, hedef = zipfile.ZipFile(io.BytesIO(veri)), io.BytesIO()
    with zipfile.ZipFile(hedef, "w") as arsiv:
        for uye in kaynak.infolist():
            arsiv.writestr(zipfile.ZipInfo(uye.filename, (1980, 1, 1, 0, 0, 0)), kaynak.read(uye),
                           compress_type=uye.compress_type)
    return hedef.getvalue()


def odt_betigi(ad, dosyalar, argumanlar, cikti=None):
    """Kaynak betiği kendi main() işleviyle çalıştırır.

    dosyalar: {dosya adı: bayt} geçici dizine yazılır; argumanlar(dizin) betiğin komut satırı argümanlarını verir.
    cikti verilirse o dosyanın (ODT) sabit tarihli baytlarının Base64 metni, verilmezse betiğin standart çıktısı döner.
    Betiğin girdiyi reddetmesi (SystemExit) ValueError olur; sarmalayıcı bunu INVALID_INPUT olarak bildirir.
    """
    global q, local_name, VERSION  # kopyalanan iki tanımın kaynak modüllerden beklediği adlar
    kok = Path(__file__).resolve().parent.parent / "references" / "upstream"
    sys.path.insert(0, str(kok / "skills" / "odt" / "scripts"))
    betik = importlib.import_module(ad)
    import odf_lib.odf_common
    import odt_common
    q, local_name, VERSION = odt_common.q, odf_lib.odf_common.local_name, odf_lib.odf_common.VERSION
    odt_common._update_meta_base = update_meta_for_edit
    olusturan = sys.modules.get("create_minimal_odt")
    if olusturan is not None:
        olusturan.build_meta = build_meta
        if hasattr(betik, "build_meta"):
            betik.build_meta = build_meta
    with tempfile.TemporaryDirectory() as gecici:
        dizin = Path(gecici)
        for dosya, veri in dosyalar.items():
            (dizin / dosya).write_bytes(veri)
        yazilan = io.StringIO()
        eski, sys.argv = sys.argv, [ad + ".py"] + argumanlar(dizin)
        try:
            with contextlib.redirect_stdout(yazilan), contextlib.redirect_stderr(io.StringIO()):
                betik.main()
        except SystemExit as cikis:
            if cikis.code not in (None, 0):
                raise ValueError(str(cikis.code)) from None
        finally:
            sys.argv = eski
        if cikti is None:
            return yazilan.getvalue()
        return base64.b64encode(odt_sabit_arsiv((dizin / cikti).read_bytes())).decode("ascii")
