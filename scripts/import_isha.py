"""Reproduce texts/isha.json from its specified Sanskrit Wikisource revision."""

import json
import re
from pathlib import Path
from urllib.parse import urlencode
from urllib.request import Request, urlopen


REVISION = 37761


def import_text():
    query = urlencode({
        "action": "query", "prop": "revisions", "revids": REVISION,
        "rvprop": "ids|content", "rvslots": "main", "format": "json", "formatversion": 2,
    })
    request = Request("https://sa.wikisource.org/w/api.php?" + query, headers={
        "User-Agent": "VedicScriptures-Upanishads (https://github.com/vedicscriptures/upanishads)"
    })
    with urlopen(request, timeout=30) as response:
        page, = json.load(response)["query"]["pages"]
    revision, = page["revisions"]
    if revision["revid"] != REVISION or page["title"] != "ईशोपनिषत्":
        raise ValueError("Unexpected source edition")

    wikitext = revision["slots"]["main"]["content"]
    pre = wikitext.split("<pre>", 1)[1].split("</pre>", 1)[0].strip()
    opening, body = pre.split("॥ अथ ईशोपनिषत् ॥")
    body, closing = body.split("॥ इति ईशोपनिषत् ॥")
    mantras = []
    for number, paragraph in enumerate(body.strip().split("\n\n"), start=1):
        marker = re.search(r"॥\s*([०-९]+)\s*॥$", paragraph)
        if not marker or int(marker[1]) != number:
            raise ValueError(f"Missing source marker for mantra {number}")
        mantras.append({"number": number, "text": paragraph})
    if len(mantras) != 18:
        raise ValueError("This edition contains 18 numbered mantras")

    return {
        "id": "isha", "title": "Isha Upanishad", "name": page["title"],
        "language": "sa", "veda": "Shukla Yajurveda", "mantra_count": len(mantras),
        "source": {
            "attribution": "Sanskrit Wikisource contributors, ईशोपनिषत्",
            "url": f"https://sa.wikisource.org/w/index.php?oldid={REVISION}",
            "revision_id": REVISION, "license": "CC BY-SA 4.0",
            "license_url": "https://creativecommons.org/licenses/by-sa/4.0/",
            "changes": "Transcription segmented into numbered JSON records. Opening and closing invocations are stored separately.",
        },
        "opening_invocation": opening.removeprefix("॥ ईशोपनिषत् ॥").strip(),
        "closing_invocation": closing.strip(),
        "mantras": mantras,
    }


if __name__ == "__main__":
    target = Path(__file__).resolve().parents[1] / "texts" / "isha.json"
    target.write_text(json.dumps(import_text(), indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
