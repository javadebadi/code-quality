import json
from pathlib import Path

TEXTS = json.loads((Path(__file__).parent / "texts.json").read_text(encoding="utf-8"))


def translate(key, language, **values):
    return TEXTS[key][language].format(**values)
