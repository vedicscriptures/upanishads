"""Compare published API payloads with the previous Kaggle version to plan live checks."""

import sys
import json
from pathlib import Path
from zipfile import ZipFile


def public(data):
    if isinstance(data, dict):
        return {
            k: public(v)
            for k, v in data.items()
            if k not in ("source", "sources", "revision_id", "reference")
        }
    if isinstance(data, list):
        return [public(v) for v in data]
    return data


def archive_work(archive, slug):
    try:
        return json.loads(archive.read(f"data/{slug}/index.json"))
    except KeyError:
        return json.loads(archive.read(f"texts/{slug}.json"))


def endpoints(archive):
    result, catalog = {}, []
    for slug in json.loads(archive.read("catalog.json")):
        work = archive_work(archive, slug)
        records = work.pop("mantras", None)
        if records is None:
            records = [
                json.loads(archive.read(f"data/{slug}/{number}/index.json"))
                for number in range(1, work["mantra_count"] + 1)
            ]
        if [row["number"] for row in records] != list(
            range(1, work["mantra_count"] + 1)
        ):
            raise ValueError(
                f"Passage numbering does not match the metadata for {slug}"
            )
        catalog.append(
            {
                key: work[key]
                for key in ("id", "title", "name", "language", "mantra_count")
            }
        )
        result[slug] = public(work)
        for record in records:
            result[f"{slug}/{record['number']}"] = public(
                {"work": slug, "language": work["language"], **record}
            )
    return catalog, result


def plan(previous, tagged):
    _, before = endpoints(previous)
    catalog, after = endpoints(tagged)
    changes = {path: data for path, data in after.items() if before.get(path) != data}
    removed = sorted(before.keys() - after.keys())
    if not any("/" in path for path in changes):
        # Even a release containing only importer or documentation changes exercises the passage UI.
        sample = catalog[0]["id"] + "/1"
        changes[sample] = after[sample]
    return {"catalog": catalog, "changed": changes, "removed": removed}


if __name__ == "__main__":
    directory = Path(sys.argv[1])
    with (
        ZipFile(directory / "previous.zip") as previous,
        ZipFile(directory / "upload/upanishads.zip") as tagged,
    ):
        checks = plan(previous, tagged)
    (directory / "playground.json").write_text(
        json.dumps(checks, ensure_ascii=False), encoding="utf-8"
    )
    print(
        f"Checking the catalogue, {len(checks['changed'])} work/passage responses and {len(checks['removed'])} removals."
    )
