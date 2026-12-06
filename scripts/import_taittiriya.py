"""Reproduce the three vallis of Taittiriya from pinned Sanskrit Wikisource pages."""

import json
import re
from pathlib import Path

from wikisource import read_revision


TITLE = "तैत्तिरीयोपनिषत्"
VALLIS = (("शिक्षावल्ली", 41419, 12), ("ब्रह्मानन्दवल्ली", 41421, 9), ("भृगुवल्ली", 41420, 10))
INDEX = "https://sa.wikisource.org/w/index.php?oldid=41423"


def plain_text(fragment):
    text = fragment.replace("<poem>", "").replace("</poem>", "")
    if any(char in text for char in "<>[]{}="):
        raise ValueError("Unexpected markup in the Taittiriya text")
    return "\n".join(line.strip() for line in text.strip().splitlines())


def import_text():
    vallis, records, sources = [], [], []
    prayers = {}
    for valli, (name, revision, count) in enumerate(VALLIS, 1):
        page = "तैत्तिरीयोपनिषदत्/" + name
        wiki = read_revision(page, revision)
        body, footer = wiki.rsplit("[[वर्गः:तैत्तिरीयोपनिषदत्]]", 1)
        preface, *sections = re.split(r"^==[^=\n]+==[ \t]*$", body, flags=re.M)
        if footer.strip() or len(sections) != count:
            raise ValueError(f"Unexpected sections in {page}")
        section = {"number": valli, "name": name, "mantra_count": count}
        title, _, intro = plain_text(preface).partition("\n")
        if title != f"॥ {TITLE if valli == 1 else name} ॥":
            raise ValueError(f"Unexpected title in {page}")
        if intro.strip():
            if valli == 1:
                prayers["opening_invocation"] = intro.strip()
            else:
                section["opening_invocation"] = intro.strip()
        for anuvaka, fragment in enumerate(sections, 1):
            text = plain_text(fragment)
            if (valli, anuvaka) == (3, 10):
                # The closing prayer follows the last printed marker within the same poem.
                passage, marker, tail = text.rpartition("॥ ६ ॥")
                closing, formula = tail.strip().rsplit("\n\n", 1)
                if not marker or not closing.startswith("ॐ सह नाववतु") or not formula.startswith("॥ इति "):
                    raise ValueError("Unexpected ending of the Bhrigu Valli")
                text = passage + marker
                prayers.update(closing_invocation=closing.strip(), closing_formula=formula.strip())
            if not text:
                raise ValueError(f"Empty anuvaka {valli}.{anuvaka}")
            records.append({"number": len(records) + 1, "valli": valli, "anuvaka": anuvaka, "text": text})
        vallis.append(section)
        sources.append({"title": page, "revision_id": revision,
                        "url": f"https://sa.wikisource.org/w/index.php?oldid={revision}"})
    return {
        "id": "taittiriya", "title": "Taittiriya Upanishad", "name": TITLE,
        "language": "sa", "veda": "Krishna Yajurveda", "record_unit": "anuvaka",
        "mantra_count": len(records), "vallis": vallis, **prayers,
        "source": {
            "attribution": "Sanskrit Wikisource contributors", "url": INDEX, "revision_id": 41423,
            "vallis": sources, "license": "CC BY-SA 4.0",
            "license_url": "https://creativecommons.org/licenses/by-sa/4.0/",
            "changes": "Split the text at the anuvaka headings and assigned continuous API numbers. "
                       "Preserved printed subdivisions within each anuvaka. Removed wiki markup, "
                       "trimmed line-edge whitespace and stored the prefatory and closing material separately.",
        },
        "mantras": records,
    }


if __name__ == "__main__":
    target = Path(__file__).resolve().parents[1] / "texts" / "taittiriya.json"
    target.write_text(json.dumps(import_text(), ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
