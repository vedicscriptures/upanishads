"""Reproduce texts/mandukya.json from its pinned Sanskrit Wikisource revision."""

import json
import re
from pathlib import Path

from wikisource import read_revision


PAGE = "माण्डुक्योपनिषत्"
REVISION = 414993


def import_text():
    page = read_revision(PAGE, REVISION)
    name, preface = page.strip().split("\n\n", 1)
    name = name.strip()
    opening, body = preface.split(f"॥ अथ {name} ॥")
    body, closing = body.strip().rsplit("\n\n", 1)
    if not opening.strip().startswith("ॐ भद्रं") or closing.strip() != f"॥ इति {name} समाप्ता ॥":
        raise ValueError("Unexpected Mandukya invocation or closing formula")

    mantras = []
    for number, paragraph in enumerate(body.strip().split("\n\n"), 1):
        marker = re.search(r"॥\s*([०-९]+)\s*॥$", paragraph)
        if not marker or int(marker[1]) != number:
            raise ValueError(f"Expected printed number {number}")
        mantras.append({"number": number, "text": paragraph})
    if len(mantras) != 12:
        raise ValueError("Expected the twelve numbered mantras of this edition")
    return {
        "id": "mandukya", "title": "Mandukya Upanishad", "name": name,
        "language": "sa", "veda": "Atharvaveda", "mantra_count": len(mantras),
        "source": {
            "attribution": f"Sanskrit Wikisource contributors, {PAGE}",
            "url": f"https://sa.wikisource.org/w/index.php?oldid={REVISION}",
            "revision_id": REVISION, "license": "CC BY-SA 4.0",
            "license_url": "https://creativecommons.org/licenses/by-sa/4.0/",
            "changes": "Separated the opening invocation and closing colophon from the twelve "
                       "numbered paragraphs. Retained the source line breaks and printed numbers.",
        },
        "opening_invocation": opening.strip(), "closing_formula": closing.strip(), "mantras": mantras,
    }


if __name__ == "__main__":
    target = Path(__file__).resolve().parents[1] / "texts" / "mandukya.json"
    target.write_text(json.dumps(import_text(), ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
