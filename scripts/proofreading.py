"""Apply the scan collation to the pinned transcription, before publishing JSON."""

import csv
from functools import lru_cache
from pathlib import Path


@lru_cache(maxsize=1)
def corrections():
    works = {}
    with Path(__file__).with_name("passage_corrections.tsv").open(encoding="utf-8", newline="") as f:
        for row in csv.DictReader(f, delimiter="\t", quoting=csv.QUOTE_NONE):
            passage = int(row["passage"])
            before = row["transcription"].replace("⏎", "\n")
            after = row["reading"].replace("⏎", "\n")
            edit = (int(row["offset"]), before, after)
            works.setdefault(row["work"], {}).setdefault(passage, []).append(edit)
    return works


def apply_readings(work, records):
    """Verify offsets against the original record and apply disjoint edits in order."""
    for number, edits in corrections().get(work, {}).items():
        row = records[number - 1]
        original = row["text"]
        pieces = []
        end = 0
        for start, before, after in edits:
            if row["number"] != number or start < end or not before or not original.startswith(before, start):
                raise ValueError(f"Scan correction no longer matches {work}/{number} at {start}: {before!r}")
            pieces.extend((original[end:start], after))
            end = start + len(before)
        row["text"] = "".join(pieces) + original[end:]
