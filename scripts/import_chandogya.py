"""Reproduce the Chandogya text from eight pinned Sanskrit Wikisource chapters."""

import json
import re
from pathlib import Path

from wikisource import read_revision


TITLE = "छान्दोग्योपनिषद्"
INDEX = 226101
# Chapter revision, number of khandas, number of passages.
CHAPTERS = (
    (409248, 13, 104), (311182, 24, 82), (369805, 19, 95), (334286, 17, 79),
    (223617, 24, 89), (223618, 16, 69), (223782, 26, 51), (403509, 15, 62),
)
HEADING = re.compile(r"^[॥\d.\s]*?([^॥\d.\s][^॥\d.\n]*?खण्डः)[॥\d. \t]*$", re.MULTILINE)
MARKER = re.compile(r"॥\s*([०-९]+)\s*॥")
PRINTED_NUMBERS = {(2, 3, 1): 4, (6, 6, 5): 6}


def source_url(revision):
    return f"https://sa.wikisource.org/w/index.php?oldid={revision}"


def parse_chapter(page, chapter, first, expected_khandas, expected_count):
    name = re.search(r"===\s*॥\s*([^॥\n]+?)\s*॥\s*===", page)[1]
    body = "\n".join(re.findall(r"<poem><span[^>]*>(.*?)</span></poem>", page, re.DOTALL))
    # Two editorial notes appear inside the poem blocks. Other links carry actual Sanskrit words.
    body = re.sub(r"<ref>[^<]*</ref>|\(\[https?://[^\]]+ टिप्पणी\]\)", "", body)
    body = re.sub(r"\[https?://[^\s\]]+ ([^\]]+)\]", r"\1", body)
    if re.search(r"[\[\]{}<>]", body):
        raise ValueError(f"Unprocessed markup in chapter {chapter}")

    prayers = {}
    if chapter == 1:
        opening = page[page.index("ॐ आप्यायन्तु"):page.index("===")].strip()
        if not opening.endswith("शान्तिः ॥"):
            raise ValueError("Incomplete opening invocation")
        prayers["opening_invocation"] = opening
    if chapter == 8:
        body, invocation = body.rsplit("ॐ आप्यायन्तु", 1)
        invocation, colophon = ("ॐ आप्यायन्तु" + invocation).strip().rsplit("\n\n", 1)
        if not invocation.rstrip().endswith("शान्तिः ॥") or not colophon.startswith("॥ इति"):
            raise ValueError("Unexpected closing invocation or colophon")
        prayers.update(closing_invocation=invocation.strip(), closing_formula=colophon.strip())

    prefix, *sections = HEADING.split(body.strip())
    if prefix or len(sections) != 2 * expected_khandas:
        raise ValueError(f"Unexpected khanda headings in chapter {chapter}")
    khandas, rows = [], []
    for khanda, (heading, content) in enumerate(zip(sections[::2], sections[1::2]), 1):
        start = 0
        count = 0
        for count, marker in enumerate(MARKER.finditer(content), 1):
            text = content[start:marker.end()].strip()
            start = marker.end()
            printed = int(marker[1])
            if not text[:1].isalpha() and not text.startswith("ॐ"):
                raise ValueError(f"Unexpected passage start in {chapter}.{khanda}.{count}: {text[:30]}")
            if printed != PRINTED_NUMBERS.get((chapter, khanda, count), count):
                raise ValueError(f"Unexpected printed number in {chapter}.{khanda}.{count}")
            row = {"number": first + len(rows), "adhyaya": chapter, "number_in_adhyaya": len(rows) + 1,
                   "khanda": khanda, "number_in_khanda": count, "text": text}
            if printed != count:
                row["printed_number"] = printed
            rows.append(row)
        if not count or content[start:].strip():
            raise ValueError(f"Incomplete text in {chapter}.{khanda}")
        khandas.append({"number": khanda, "name": heading.strip(), "mantra_count": count})
    if len(rows) != expected_count:
        raise ValueError(f"Unexpected passage count in chapter {chapter}")
    return {"number": chapter, "name": name, "mantra_count": len(rows), "khandas": khandas}, rows, prayers


def import_text():
    index = read_revision(TITLE, INDEX)
    chapters, records, revisions, prayers = [], [], [], {}
    for chapter, (revision, khandas, count) in enumerate(CHAPTERS, 1):
        heading = f"अध्यायः {'१२३४५६७८'[chapter - 1]}"
        if f"[[/{heading}|{heading}]]" not in index:
            raise ValueError(f"Missing {heading} in the work index")
        page = read_revision(f"{TITLE}/{heading}", revision)
        meta, rows, invocations = parse_chapter(page, chapter, len(records) + 1, khandas, count)
        chapters.append(meta)
        records.extend(rows)
        prayers.update(invocations)
        revisions.append({"adhyaya": chapter, "revision_id": revision, "url": source_url(revision)})
    return {
        "id": "chandogya", "title": "Chandogya Upanishad", "name": TITLE,
        "language": "sa", "veda": "Samaveda", "mantra_count": len(records),
        "source": {
            "attribution": f"Sanskrit Wikisource contributors, {TITLE}", "url": source_url(INDEX),
            "revision_id": INDEX, "chapters": revisions, "license": "CC BY-SA 4.0",
            "license_url": "https://creativecommons.org/licenses/by-sa/4.0/",
            "changes": "Split the text at printed passage numbers. Added continuous and local reading-order "
                       "numbers. Retained the Sanskrit link labels and printed punctuation, separated the "
                       "invocations and colophon, and omitted navigation, media and editorial notes.",
        },
        "numbering_note": "Numbers follow reading order. At 2.3.1 and 6.6.5 the text prints 4 and 6 "
                          "respectively. These records also include printed_number.",
        **prayers, "adhyayas": chapters, "mantras": records,
    }


if __name__ == "__main__":
    target = Path(__file__).resolve().parents[1] / "texts" / "chandogya.json"
    target.write_text(json.dumps(import_text(), ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
