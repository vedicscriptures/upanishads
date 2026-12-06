"""Reproduce texts/aitareya.json from its pinned Sanskrit Wikisource edition."""

import json
import re
from pathlib import Path

from wikisource import read_revision


TITLE = "ऐतरेयोपनिषद्"
REVISION = 230282
CHAPTERS = (
    ("प्रथमाध्याये", (("प्रथमः खण्डः", 4), ("द्वितीयः खण्डः", 5), ("तृतीयः खण्डः", 14))),
    ("द्वितीयोध्यायः", ((None, 6),)),
    ("तृतीयोध्यायः", ((None, 4),)),
)


def import_text():
    page = read_revision(TITLE, REVISION)
    body, _ = page.split("== अधिकाध्ययनाय ==", 1)
    title, opening, *passages, closing = re.split(r"\n\s*\n", body.strip())
    if title != "{{Upanishad}}\n॥ ऐतरेय उपनिषत् ॥" or not opening.startswith("॥ शान्तिपाठः ॥"):
        raise ValueError("Unexpected title or opening invocation")
    if closing != "॥ इति ऎतरेयोपनिषत् समाप्ता ॥":
        raise ValueError("Unexpected closing formula")

    passages = iter(passages)
    chapters, records = [], []
    for chapter, (name, sections) in enumerate(CHAPTERS, 1):
        metadata = {"number": chapter, "name": name, "mantra_count": sum(n for _, n in sections)}
        chapter_start = len(records)
        for khanda, (section, count) in enumerate(sections, 1):
            if section:
                heading = f"ऐतरेयोपनिषदि {name} {section}"
                metadata.setdefault("khandas", []).append({
                    "number": khanda, "name": f"{name} {section}", "mantra_count": count,
                })
            else:
                heading = f"ऐतरोपनिषदि {name}"
            if next(passages, None) != f"॥ अथ {heading} ॥":
                raise ValueError(f"Expected heading for {heading}")
            for local in range(1, count + 1):
                text = next(passages, "").strip()
                marker = re.search(r"॥\s*([०-९]+)\s*॥$", text)
                if not marker or int(marker[1]) != local:
                    raise ValueError(f"Expected mantra {local} under {heading}")
                number = len(records) + 1
                record = {"number": number, "adhyaya": chapter, "number_in_adhyaya": number - chapter_start}
                if section:
                    record.update(khanda=khanda, number_in_khanda=local)
                records.append({**record, "text": text})
        chapters.append(metadata)
    if next(passages, None) is not None:
        raise ValueError("Unexpected text after the final mantra")
    return {
        "id": "aitareya", "title": "Aitareya Upanishad", "name": TITLE,
        "language": "sa", "veda": "Rigveda", "mantra_count": len(records),
        "source": {
            "attribution": f"Sanskrit Wikisource contributors, {TITLE}",
            "url": f"https://sa.wikisource.org/w/index.php?oldid={REVISION}",
            "revision_id": REVISION, "license": "CC BY-SA 4.0",
            "license_url": "https://creativecommons.org/licenses/by-sa/4.0/",
            "changes": "Split the numbered paragraphs into records, added continuous and chapter-local numbers, "
                       "and retained the printed markers. Separated the opening invocation and final colophon. "
                       "Trimmed outer paragraph whitespace and excluded navigation and further-reading links.",
        },
        "opening_invocation": opening, "closing_formula": closing, "adhyayas": chapters, "mantras": records,
    }


if __name__ == "__main__":
    target = Path(__file__).resolve().parents[1] / "texts" / "aitareya.json"
    target.write_text(json.dumps(import_text(), indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
