"""Reproduce texts/mundaka.json from the cited Sanskrit Wikisource edition."""

import json
import re
from pathlib import Path

from wikisource import read_revision


TITLE = "मुण्डकोपनिषद्"
REVISION = 415828
MUNDAKAS = (
    (("प्रथममुण्डके प्रथमः खण्डः", 9), ("प्रथममुण्डके द्वितीयः खण्डः", 13)),
    (("द्वितीय मुण्डके प्रथमः खण्डः", 10), ("द्वितीय मुण्डके द्वितीयः खण्डः", 11)),
    (("तृतीय मुण्डके प्रथमः खण्डः", 10), ("तृतीयमुण्डके द्वितीयः खण्डः", 11)),
)
MARKER = re.compile(r"(॥\s*[०-९]+\.[०-९]+\.[०-९]+\s*॥)")


def import_text():
    source = read_revision(TITLE, REVISION)
    poem, = re.findall(r"<poem><span [^>]+>(.*?)</span></poem>", source, flags=re.S)
    opening, first_heading, remaining = poem.strip().partition(f"॥ {MUNDAKAS[0][0][0]} ॥")
    if not opening.startswith("ॐ भद्रं") or not opening.strip().endswith("॥ ॐ ब्रह्मणे नमः ॥"):
        raise ValueError("Unexpected opening invocation or salutation")
    remaining = first_heading + remaining
    mundakas = []
    mantras = []
    for mundaka, sections in enumerate(MUNDAKAS, 1):
        khandas = []
        for khanda, (heading, count) in enumerate(sections, 1):
            prefix = f"॥ {heading} ॥"
            if not remaining.startswith(prefix):
                raise ValueError(f"Missing heading for {mundaka}.{khanda}")
            colophon = f"॥ इति मुण्डकोपनिषदि {heading.replace(' मुण्डके', 'मुण्डके')} ॥"
            body, remaining = remaining[len(prefix):].split(colophon, 1)
            remaining = remaining.strip()
            # A blank line inside 2.2.7 separates two stanzas of one numbered mantra.
            parts = MARKER.split(body)
            if len(parts) != 2 * count + 1 or parts[-1].strip():
                raise ValueError(f"Expected {count} numbered mantras in {mundaka}.{khanda}")
            for local, (verse, marker) in enumerate(zip(parts[::2], parts[1::2]), 1):
                printed = tuple(map(int, re.findall("[०-९]+", marker)))
                if printed != (mundaka, khanda, local) or not verse.strip():
                    raise ValueError(f"Unexpected verse at {mundaka}.{khanda}.{local}")
                text = "\n".join(line.strip() for line in (verse + marker).strip().splitlines())
                mantras.append({"number": len(mantras) + 1, "mundaka": mundaka, "khanda": khanda,
                                "number_in_khanda": local, "text": text})
            khandas.append({"number": khanda, "name": heading, "mantra_count": count})
        mundakas.append({"number": mundaka, "khandas": khandas})
    formula, closing = remaining.split("\n\n", 1)
    if formula != "॥ इत्यथर्ववेदीय मुण्डकोपनिषत्समाप्ता ॥" or not closing.startswith("ॐ भद्रं"):
        raise ValueError("Unexpected closing formula or invocation")
    return {
        "id": "mundaka", "title": "Mundaka Upanishad", "name": TITLE,
        "language": "sa", "veda": "Atharvaveda", "mantra_count": len(mantras),
        "source": {
            "attribution": f"Sanskrit Wikisource contributors, {TITLE}",
            "url": f"https://sa.wikisource.org/w/index.php?oldid={REVISION}",
            "revision_id": REVISION, "license": "CC BY-SA 4.0",
            "license_url": "https://creativecommons.org/licenses/by-sa/4.0/",
            "changes": "Added continuous API numbers and retained the printed three-part markers. "
                       "Trimmed line-edge whitespace in mantras. Separated the invocations and final "
                       "colophon from the numbered text and used the headings to identify the six khandas.",
        },
        "opening_invocation": opening.strip(), "closing_formula": formula, "closing_invocation": closing,
        "mundakas": mundakas, "mantras": mantras,
    }


if __name__ == "__main__":
    target = Path(__file__).resolve().parents[1] / "texts" / "mundaka.json"
    target.write_text(json.dumps(import_text(), indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
