"""Reproduce texts/kena.json from the cited Sanskrit Wikisource edition."""

import json
import re
from pathlib import Path

from wikisource import read_revision


TITLE = "केनोपनिषद्"
REVISION = 407400
KHANDAS = (
    ("प्रथमः खण्डः", 9), ("द्वितीयः खण्डः", 5),
    ("तृतीयः खण्डः", 12), ("चतुर्थः खण्डः", 9),
)


def import_text():
    source = read_revision(TITLE, REVISION)
    opening, *sections = re.findall(r"<poem>(.*?)</poem>", source, flags=re.S)
    headings = re.findall(r"^==([^=\n]+ खण्डः)==$", source, flags=re.M)
    if headings != [name for name, _ in KHANDAS] or len(sections) != len(KHANDAS):
        raise ValueError("Expected the opening invocation and four khandas")

    mantras = []
    khandas = []
    for khanda, ((name, count), section) in enumerate(zip(KHANDAS, sections), 1):
        body, ending = section.split(f"॥ इति केनोपनिषदि {name} ॥")
        # The reference embedded in 4.4 is an editorial footnote.
        body = re.sub(r"<ref>[^<]*</ref>", "", body)
        paragraphs = body.strip().split("\n\n")
        if len(paragraphs) != count or (ending.strip() and khanda != len(KHANDAS)):
            raise ValueError(f"Unexpected content in khanda {khanda}")
        for local, paragraph in enumerate(paragraphs, 1):
            text = "\n".join(line.strip() for line in paragraph.splitlines())
            marker = re.search(r"॥\s*([०-९]+)\s*॥$", text)
            if not marker or int(marker[1]) != local or "<" in text:
                raise ValueError(f"Unexpected text or marker at {khanda}.{local}")
            mantras.append({
                "number": len(mantras) + 1, "khanda": khanda,
                "number_in_khanda": local, "text": text,
            })
        khandas.append({"number": khanda, "name": name, "mantra_count": count})

    closing, tail = ending.split("॥ इति केनोपनिषद् ॥")
    if tail.strip() or not all(part.strip().startswith("ॐ ") for part in (opening, closing)):
        raise ValueError("Expected both invocations and the final colophon")
    return {
        "id": "kena", "title": "Kena Upanishad", "name": TITLE,
        "language": "sa", "veda": "Samaveda", "mantra_count": len(mantras),
        "source": {
            "attribution": f"Sanskrit Wikisource contributors, {TITLE}",
            "url": f"https://sa.wikisource.org/w/index.php?oldid={REVISION}",
            "revision_id": REVISION, "license": "CC BY-SA 4.0",
            "license_url": "https://creativecommons.org/licenses/by-sa/4.0/",
            "changes": "Separated the invocations and numbered mantras, added continuous API numbering, "
                       "and trimmed line-edge whitespace. Section colophons and the editorial footnote "
                       "in khanda 4, mantra 4 are omitted from the mantra text.",
        },
        "opening_invocation": opening.strip(), "closing_invocation": closing.strip(),
        "khandas": khandas, "mantras": mantras,
    }


if __name__ == "__main__":
    target = Path(__file__).resolve().parents[1] / "texts" / "kena.json"
    target.write_text(json.dumps(import_text(), indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
