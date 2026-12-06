"""Reproduce texts/katha.json from six pinned Sanskrit Wikisource pages."""

import json
import re
from pathlib import Path

from wikisource import read_revision


WORK_TITLE = "कठोपनिषद्"
INDEX_REVISION = 41373
CHAPTERS = (
    ("प्रथमोध्यायः", ((41260, 29), (403128, 25), (403129, 17))),
    ("द्वितीयोध्यायः", ((403126, 15), (403132, 15), (403133, 19))),
)
VALLIS = ("प्रथमवल्ली", "द्वितीयवल्ली", "तृतीयवल्ली")
PEACE = "ॐ शान्तिः शान्तिः शान्तिः ॥"


def citation(revision):
    return {"url": f"https://sa.wikisource.org/w/index.php?oldid={revision}", "revision_id": revision}


def import_text():
    chapters = []
    records = []
    invocations = {}
    for chapter, (chapter_name, editions) in enumerate(CHAPTERS, 1):
        vallis = []
        for valli, (revision, count) in enumerate(editions, 1):
            name = VALLIS[valli - 1]
            page = read_revision(f"कठोपनिषत्/{chapter_name}/{name}", revision)
            poem, = re.findall(r"<poem>(.*?)</poem>", page, flags=re.S)
            # Retain the displayed Sanskrit words of the two links in 1.3.
            poem = re.sub(r"\[https?://\S+ ([^\]]+)\]", r"\1", poem)
            blocks = ["\n".join(line.strip() for line in b.splitlines())
                      for b in re.split(r"\n\s*\n", poem.strip())]
            if (chapter, valli) == (1, 1):
                if blocks[0] != "ॐ\n॥ अथ कठोपनिषद् ॥" or blocks[2] != PEACE:
                    raise ValueError("Unexpected opening invocation")
                invocations["opening_invocation"] = "\n\n".join(blocks[1:3])
                if not blocks[4].startswith("'''अन्वयक्रम:'''"):
                    raise ValueError("Expected the first mantra's editorial commentary")
                blocks = blocks[3:4] + blocks[5:]

            verses, tail = blocks[:count], blocks[count:]
            if (chapter, valli) == (2, 3):
                refrain, colophon, prayer, peace, formula = tail
                if refrain != PEACE or peace != PEACE or formula != "ॐ तत् सत् ॥":
                    raise ValueError("Unexpected closing invocation")
                invocations.update(closing_invocation=prayer + "\n\n" + peace, closing_formula=formula)
            else:
                colophon, = tail
            if "इति काठकोपनिषदि" not in colophon or not colophon.endswith("वल्ली ॥"):
                raise ValueError(f"Missing colophon for {chapter}.{valli}")

            for local, text in enumerate(verses, 1):
                marker = re.search(r"॥\s*([०-९]+)\s*॥$", text)
                if not marker or int(marker[1]) != local or re.search(r"[<>\[\]{}=]|'''", text):
                    raise ValueError(f"Unexpected text or numbering at {chapter}.{valli}.{local}")
                record = {"number": len(records) + 1, "adhyaya": chapter, "valli": valli,
                          "number_in_valli": local, "text": text}
                if (chapter, valli, local) == (2, 3, 19):
                    record.update(kind="peace_invocation", text=text + "\n\n" + refrain)
                records.append(record)
            vallis.append({"number": valli, "name": name, "mantra_count": count, "source": citation(revision)})
        chapters.append({"number": chapter, "name": chapter_name, "vallis": vallis})
    return {
        "id": "katha", "title": "Katha Upanishad", "name": WORK_TITLE, "language": "sa",
        "veda": "Krishna Yajurveda", "mantra_count": len(records),
        "numbering_note": "119 main mantras followed by the peace invocation numbered 2.3.19 in this edition.",
        "source": {
            "attribution": f"Sanskrit Wikisource contributors, {WORK_TITLE}", **citation(INDEX_REVISION),
            "license": "CC BY-SA 4.0", "license_url": "https://creativecommons.org/licenses/by-sa/4.0/",
            "changes": "Added continuous API numbers and retained the local verse markers. Trimmed line-edge "
                       "spaces, kept link text, and omitted commentary, headings and colophons from the verses. "
                       "The final numbered prayer includes its peace refrain. The surrounding invocations "
                       "and final formula are stored separately.",
        },
        **invocations, "adhyayas": chapters, "mantras": records,
    }


if __name__ == "__main__":
    target = Path(__file__).resolve().parents[1] / "texts" / "katha.json"
    target.write_text(json.dumps(import_text(), indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
