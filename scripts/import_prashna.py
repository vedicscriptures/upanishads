"""Reproduce texts/prashna.json from the cited Sanskrit Wikisource edition."""

import json
import re
from pathlib import Path

from proofreading import apply_readings
from wikisource import read_revision


TITLE = "प्रश्न उपनिषद्"
REVISION = 400463
QUESTIONS = (
    ("प्रथमः प्रश्नः", 16), ("द्वितीयः प्रश्नः", 13), ("तृतीयः प्रश्नः", 12),
    ("चतुर्थः प्रश्नः", 11), ("पञ्चमः प्रश्नः", 7), ("षष्ठः प्रश्नः", 8),
)


def import_text():
    source = read_revision(TITLE, REVISION)
    opening, *blocks = re.findall(r"<pre>(.*?)</pre>", source, flags=re.S)
    # Questions 1 and 2 share one block. The Sanskrit colophons delimit all six.
    remaining = "\n\n".join(blocks)
    mantras = []
    questions = []
    for question, (name, count) in enumerate(QUESTIONS, 1):
        section, remaining = remaining.split(f"इति प्रश्नोपनिषदि {name} ॥", 1)
        passages = re.split(r"\n\s*\n", section.strip())
        if len(passages) != count:
            raise ValueError(f"Expected {count} passages in question {question}")
        for local, passage in enumerate(passages, 1):
            text = "\n".join(line.strip() for line in passage.splitlines())
            marker = re.search(r"॥\s*([०-९]+)\s*॥$", text)
            if (question, local) == (3, 4):
                if not text.startswith("यथा सम्रादेवाधिकृतान्") or not text.endswith("पृथगेव सन्निधत्ते"):
                    raise ValueError("Expected the unnumbered paragraph at 3.4")
            elif not marker or int(marker[1]) != local:
                raise ValueError(f"Unexpected printed number at {question}.{local}")
            mantras.append({
                "number": len(mantras) + 1, "prashna": question,
                "number_in_prashna": local, "text": text,
            })
        questions.append({"number": question, "name": name, "mantra_count": count})

    closing = remaining.strip()
    if not all(p.strip().startswith("ॐ भद्रं") and p.strip().endswith("ॐ शान्तिः शान्तिः शान्तिः ॥")
               for p in (opening, closing)):
        raise ValueError("Expected both unnumbered invocations")
    apply_readings("prashna", mantras)
    return {
        "id": "prashna", "title": "Prashna Upanishad", "name": "प्रश्नोपनिषत्",
        "language": "sa", "veda": "Atharvaveda", "mantra_count": len(mantras),
        "source": {
            "attribution": f"Sanskrit Wikisource contributors, {TITLE}",
            "url": f"https://sa.wikisource.org/w/index.php?oldid={REVISION}",
            "revision_id": REVISION, "license": "CC BY-SA 4.0",
            "license_url": "https://creativecommons.org/licenses/by-sa/4.0/",
            "numbering_reference": "https://sa.wikisource.org/w/index.php?oldid=119150",
            "changes": "Separated the invocations and passages at the six question colophons, "
                       "trimmed line-edge whitespace and added continuous and question-local numbers. "
                       "The paragraph at 3.4 has no printed number in this edition. "
                       "Applied the passage readings documented in scripts/passage_corrections.tsv.",
        },
        "numbering_note": "Record 33 is question 3, mantra 4. Its paragraph has no printed number in this edition.",
        "opening_invocation": opening.strip(), "closing_invocation": closing,
        "prashnas": questions, "mantras": mantras,
    }


if __name__ == "__main__":
    target = Path(__file__).resolve().parents[1] / "texts" / "prashna.json"
    target.write_text(json.dumps(import_text(), indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
