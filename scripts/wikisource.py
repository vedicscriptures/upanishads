"""Read a specific revision of a Sanskrit Wikisource page."""

import json
from urllib.parse import urlencode
from urllib.request import Request, urlopen


def read_revision(title, revision_id):
    query = urlencode({
        "action": "query", "prop": "revisions", "revids": revision_id,
        "rvprop": "ids|content", "rvslots": "main", "format": "json", "formatversion": 2,
    })
    request = Request("https://sa.wikisource.org/w/api.php?" + query, headers={
        "User-Agent": "VedicScriptures-Upanishads (https://github.com/vedicscriptures/upanishads)"
    })
    with urlopen(request, timeout=30) as response:
        page, = json.load(response)["query"]["pages"]
    revision, = page["revisions"]
    if revision["revid"] != revision_id or page["title"] != title:
        raise ValueError(f"Unexpected source edition for {title}")
    return revision["slots"]["main"]["content"]
