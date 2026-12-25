import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent.parent))
from grist_ortak import tanim  # noqa: E402

globals().update(tanim('text.py', 'REGEXEXTRACT', '0.1.0'))
