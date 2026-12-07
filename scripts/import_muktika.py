"""Import Muktika catalogue positions 10–108 from pinned Sanskrit Wikisource pages."""

import csv
import json
import re
from collections import Counter
from html import unescape
from itertools import groupby
from pathlib import Path

from proofreading import apply_readings, corrections
from wikisource import read_revision


ROOT = Path(__file__).resolve().parents[1]
CATALOG_REVISION = 418102
VERSE_END = re.compile(r"(?:॥|\|\|)\s*[०-९0-9]+(?:\s*[.।,/-]\s*[०-९0-9]+)*\s*(?:॥|\|\|)")
BRIHAD_END = re.compile(r"([०-९]+)\s*[,\.]\s*([०-९]+)\s*[,.]\s*([०-९]+)\s*॥")
LICENSE = "https://creativecommons.org/licenses/by-sa/4.0/"
ANTHOLOGY_SCAN = "https://archive.org/details/120UpanishadSan"
# Printed page range and zero-based BookReader leaf of the opening page.
ANTHOLOGY_PAGES = {"narayana": (151, 152, 165), "advayataraka": (384, 386, 398),
                   "jabali": (627, 628, 641)}


def url(revision):
    return f"https://sa.wikisource.org/w/index.php?oldid={revision}"


def edition_text(raw, edition):
    lines = raw.splitlines()
    first, last = int(edition["first_line"]), int(edition["last_line"])
    if not 1 <= first <= last <= len(lines):
        raise ValueError(f"Invalid source bounds for {edition['page']}")
    text = "\n".join(lines[first - 1:last])
    text = re.sub(r"<ref\b[^>]*>.*?</ref\s*>|<!--.*?-->", "", text, flags=re.S | re.I)
    text = re.sub(r"\[\[(?:File|Image|सञ्चिका|चित्र):[^\n]*\]\]", "", text, flags=re.I)
    text = re.sub(r"\[\[([^\]\n]+)\]\]", lambda m: m[1].split("|")[-1], text)
    text = re.sub(r"\[https?://[^\s\]]+\s+([^\]]+)\]", lambda m: m[1], text)
    text = re.sub(r"<br\s*/?>", "\n", text, flags=re.I)
    text = re.sub(r"</?(?:poem|span|center|div|pre|big|small|font|b|p|u|sup|i)\b[^>]*>", "", text, flags=re.I)
    text = re.sub(r"-+Page-+[०-९]+-+", "", text)
    text = text.replace("'''", "").replace("''", "")
    lines = [re.sub(r"^[:;]+", "", l.strip()).strip() for l in unescape(text).splitlines()]
    lines = [re.sub(r"^=+\s*|\s*=+$", "", l) for l in lines]
    return re.sub(r"\n{3,}", "\n\n", "\n".join(lines)).strip()


def passages(text):
    """Keep numbered verses together and preserve unnumbered prose and liturgical text."""
    chunks = []
    for paragraph in re.split(r"\n\s*\n", text):
        start = 0
        for marker in VERSE_END.finditer(paragraph):
            chunks.append(paragraph[start:marker.end()].strip())
            start = marker.end()
        if paragraph[start:].strip():
            chunks.append(paragraph[start:].strip())
    pending = ""
    for chunk in chunks:
        if pending and re.search(r"[अ-हॐ]", chunk):
            yield pending
            pending = chunk
        else:
            pending = (pending + " " + chunk).strip()
    if pending:
        yield pending


def brihadaranyaka(chapters):
    records, divisions = [], []
    for chapter, text in enumerate(chapters, 1):
        # These standalone parenthesized lines are editorial names for the brahmanas.
        text = re.sub(r"^\([^\n]*ब्राह्मण[^\n]*\)\s*$", "", text, flags=re.M)
        text = re.sub(r"^(?:इति\s+)?[ऀ-ॿ]+\s+ब्राह्मणम्(?:[ ।॥]*(?:\([^\n]+\))?)\s*$", "", text, flags=re.M)
        text = text.replace("(शतपथब्राह्मणम् १०.६.४.१ )", "")
        start = 0
        counts = Counter()
        for local, marker in enumerate(BRIHAD_END.finditer(text), 1):
            adhyaya, brahmana, printed = (int(n) for n in marker.groups())
            passage = text[start:marker.end()].strip()
            start = marker.end()
            counts[brahmana] += 1
            position = counts[brahmana]
            expected = position + (1 if (chapter, brahmana) == (3, 9) and position >= 28 else 0)
            if adhyaya != chapter or printed != expected:
                raise ValueError(f"Unexpected Brihadaranyaka marker {marker[0]}")
            row = {"number": len(records) + 1, "adhyaya": chapter, "number_in_adhyaya": local,
                   "brahmana": brahmana, "number_in_brahmana": position, "text": passage}
            if printed != position:
                row["printed_number"] = printed
            records.append(row)
        if text[start:].strip() or len(counts) != (6, 6, 9, 6, 15, 5)[chapter - 1]:
            raise ValueError(f"Unexpected end of Brihadaranyaka chapter {chapter}")
        sections = [{"number": k, "name": f"Brahmana {k}", "mantra_count": counts[k]} for k in counts]
        divisions.append({"number": chapter, "name": f"Adhyaya {chapter}", "mantra_count": sum(counts.values()),
                          "brahmanas": sections})
    return records, divisions


def proofread_anthology(slug, records):
    """Apply readings collated against the 1948 printing after assigning stable passage IDs."""
    for row in records:
        # A double hyphen introduces a quotation. Single hyphens mark print line wraps.
        text = row["text"].replace("--", "—").replace("-", "")
        text = re.sub(r"\s*([।॥—])\s*", r" \1 ", text)
        row["text"] = " ".join(text.split())

    with (ROOT / "scripts" / "anthology_corrections.tsv").open(encoding="utf-8") as f:
        for entry in csv.DictReader(f, delimiter="\t"):
            if entry["work"] != slug:
                continue
            before, after = entry["ocr"], entry["print"]
            matches = [row for row in records if before in row["text"]]
            if len(matches) != 1 or matches[0]["text"].count(before) != 1:
                raise ValueError(f"Ambiguous or missing OCR reading on p. {entry['printed_page']}: {before}")
            row = matches[0]
            row["text"] = row["text"].replace(before, after)


def make_work(editions, read=read_revision):
    work = editions[0]
    pieces, sources, raw_pages = [], [], []
    for e in editions:
        rev = int(e["revision"])
        raw = read(e["page"], rev)
        raw_pages.append(raw)
        pieces.append(edition_text(raw, e))
        sources.append({"title": e["page"], "revision_id": rev, "url": url(rev)})
    note = ("Passage numbers follow the edition in reading order. The text retains printed numbering. "
            "Unnumbered material, including prayers and colophons, can occupy a passage.")
    extra = {}
    if work["id"] == "brihadaranyaka":
        records, extra["adhyayas"] = brihadaranyaka(pieces)
        extra["opening_invocation"] = raw_pages[0].splitlines()[20].strip()
        extra["closing_formula"] = raw_pages[-1].splitlines()[644].strip()
        note = ("The plain Vajasaneyi edition numbers its passages by adhyaya and brahmana. "
                "In 3.9 its printed numbers jump from 27 to 29. The API retains those numbers in the text "
                "and supplies printed_number where it differs from reading order.")
    elif work["id"] == "shvetashvatara":
        records, divisions = [], []
        for chapter, text in enumerate(pieces, 1):
            start = 0
            count = 0
            for count, marker in enumerate(VERSE_END.finditer(text), 1):
                if int(re.search(r"\d+", marker[0])[0]) != count:
                    raise ValueError(f"Unexpected Shvetashvatara mantra in chapter {chapter}")
                records.append({"number": len(records) + 1, "adhyaya": chapter, "number_in_adhyaya": count,
                                "text": text[start:marker.end()].strip()})
                start = marker.end()
            if count != (16, 17, 21, 22, 14, 23)[chapter - 1] or text[start:].strip():
                raise ValueError(f"Incomplete Shvetashvatara chapter {chapter}")
            divisions.append({"number": chapter, "name": f"Adhyaya {chapter}", "mantra_count": count})
        extra.update(adhyayas=divisions, opening_invocation="\n".join(raw_pages[0].splitlines()[2:4]).strip(),
                     closing_invocation="\n".join(raw_pages[-1].splitlines()[96:98]).strip(),
                     closing_formula=raw_pages[-1].splitlines()[100].strip())
        note = "Mantras are numbered continuously and within each of the six adhyayas."
    else:
        records = []
        for part, (text, edition) in enumerate(zip(pieces, editions), 1):
            first = len(records)
            for passage in passages(text):
                records.append({"number": len(records) + 1, "text": passage})
            if len(editions) > 1:
                extra.setdefault("parts", []).append({"number": part, "name": edition["part"],
                                                     "first": first + 1, "last": len(records)})
    changes = ("Selected the Sanskrit text, removed wiki markup, navigation, media, editorial apparatus "
               "and page furniture, and assigned continuous passage numbers.")
    if work["id"] in ANTHOLOGY_PAGES:
        proofread_anthology(work["id"], records)
        first, last, leaf = ANTHOLOGY_PAGES[work["id"]]
        sources.append({"title": "ईशादिविंशोत्तरशतोपनिषदः", "editor": "Narayana Ram Acharya",
                        "publisher": "Nirnaya Sagar Press, Bombay", "edition": 5, "year": 1948,
                        "printed_pages": [first, last], "url": f"{ANTHOLOGY_SCAN}/page/n{leaf}/mode/1up"})
        changes += " Proofread against the printed pages, joined words split at line endings and normalized spacing."
    if work["id"] in corrections():
        apply_readings(work["id"], records)
        changes += " Applied the passage readings documented in scripts/passage_corrections.tsv."
    for row in records:
        if not re.search(r"[अ-हॐ]", row["text"]) or re.search(r"https?://|\[\[|\]\]|<\w|\{\{", row["text"]):
            raise ValueError(f"Unprocessed content in {work['id']} record {row['number']}: {row['text'][:90]}")
    if not records:
        raise ValueError(f"Empty work {work['id']}")
    return {
        "id": work["id"], "title": work["title"] + " Upanishad", "name": work["name"],
        "language": "sa", "veda": work["veda"], "mantra_count": len(records), "record_unit": "mantra" if work["id"] == "shvetashvatara" else "passage",
        "numbering_note": note, **extra,
        "source": {"attribution": "Sanskrit Wikisource contributors", "url": sources[0]["url"],
                   "editions": sources, "catalog_url": url(CATALOG_REVISION), "license": "CC BY-SA 4.0",
                   "license_url": LICENSE, "changes": changes},
        "mantras": records,
    }


def import_works(read=read_revision):
    with (ROOT / "scripts" / "muktika_editions.tsv").open(encoding="utf-8") as f:
        editions = list(csv.DictReader(f, delimiter="\t"))
    for slug, group in groupby(editions, key=lambda e: e["id"]):
        work = make_work(list(group), read)
        (ROOT / "texts" / (slug + ".json")).write_text(
            json.dumps(work, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


if __name__ == "__main__":
    import_works()
