"""Prepare a tagged release, update the existing Kaggle dataset and verify its public ZIP."""

import io
import os
import re
import json
import time
import hashlib
import argparse
import subprocess
from pathlib import Path
from zipfile import ZipFile, BadZipFile
from urllib.error import URLError
from urllib.request import Request, urlopen

from playground import archive_work

DATASET = "ptprashanttripathi/upanishads-api-database"
API = "https://www.kaggle.com/api/v1/datasets"
REPO = "https://github.com/vedicscriptures/upanishads"
DATASET_ID = 14083595


def git(*args):
    return subprocess.check_output(["git", *args])


def fetch(url):
    request = Request(
        url,
        headers={"User-Agent": "VedicScriptures release", "Cache-Control": "no-cache"},
    )
    with urlopen(request, timeout=45) as response:
        return response.read()


def public_info():
    info = json.loads(fetch(f"{API}/view/{DATASET}"))
    if info["id"] != DATASET_ID or info["isPrivate"]:
        raise ValueError("Expected the existing public Upanishads dataset")
    return info


def notes(commit):
    return f"Upanishads release from Git commit {commit}."


def manifest(commit):
    entries = {}
    for entry in git("ls-tree", "-rz", commit).split(b"\0"):
        if not entry:
            continue
        attrs, name = entry.split(b"\t", 1)
        mode, kind, oid = attrs.split()
        if kind != b"blob" or mode not in (b"100644", b"100755"):
            raise ValueError(f"Unsupported dataset entry {name!r}")
        entries[name.decode()] = oid

    oids = list(dict.fromkeys(entries.values()))
    batch = subprocess.check_output(
        ["git", "cat-file", "--batch"], input=b"\n".join(oids) + b"\n"
    )
    blobs = io.BytesIO(batch)
    digests = {}
    for oid in oids:
        found, kind, size = blobs.readline().split()
        if found != oid or kind != b"blob":
            raise ValueError(f"Expected dataset blob {oid!r}")
        length = int(size)
        content = blobs.read(length)
        if len(content) != length or blobs.read(1) != b"\n":
            raise ValueError(f"Truncated Git dataset blob {oid!r}")
        digests[oid] = hashlib.sha256(content).digest()
    return {name: digests[oid] for name, oid in entries.items()}


def file_differences(archive, expected):
    actual = {}
    for entry in archive.infolist():
        if entry.is_dir():
            continue
        if entry.filename in actual:
            raise ValueError(f"Duplicate ZIP entry {entry.filename}")
        actual[entry.filename] = hashlib.sha256(archive.read(entry)).digest()
    return sorted(
        name
        for name in actual.keys() | expected.keys()
        if actual.get(name) != expected.get(name)
    )


def prepare(commit, directory):
    latest = max(public_info()["versions"], key=lambda v: v["versionNumber"])
    # On a rerun after upload, compare against the same predecessor as the original run.
    published = latest["versionNotes"] == notes(commit)
    base = latest["versionNumber"] - int(published)
    previous = fetch(f"{API}/download/{DATASET}?datasetVersionNumber={base}")
    (directory / "previous.zip").write_bytes(previous)
    (directory / "base-version").write_text(str(base))
    stage = directory / "upload"
    stage.mkdir(exist_ok=True)
    package = stage / "upanishads.zip"
    with package.open("wb") as out:
        subprocess.run(
            ["git", "archive", "--format=zip", commit], stdout=out, check=True
        )
    with ZipFile(package) as archive:
        expected = manifest(commit)
        differences = file_differences(archive, expected)
        if differences:
            raise ValueError(
                f"Git archive differs from tagged blobs: {differences[:5]}"
            )
    print(
        f"Prepared {len(expected)} tagged files. Playground baseline is Kaggle v{base}."
    )


def publish(commit, directory):
    from kaggle import api
    from kagglesdk.datasets.types.dataset_api_service import ApiGetDatasetRequest

    base = int((directory / "base-version").read_text())
    with api.build_kaggle_client() as client:
        request = ApiGetDatasetRequest()
        request.owner_slug, request.dataset_slug = DATASET.split("/")
        dataset = client.datasets.dataset_api_client.get_dataset(request)
    if dataset.id != DATASET_ID or dataset.is_private or dataset.ref != DATASET:
        raise ValueError("Unexpected Kaggle dataset")
    latest = max(dataset.versions, key=lambda v: v.version_number)
    target = base + 1
    if latest.version_number == target and latest.version_notes == notes(commit):
        if str(latest.status).lower() in ("error", "failed"):
            raise RuntimeError(f"Kaggle v{target} failed processing")
        print(f"Resuming verification of the existing v{target} upload.")
    else:
        if latest.version_number != base or str(latest.status).lower() != "ready":
            raise RuntimeError(
                "The Kaggle baseline changed or is still processing. Rerun from preparation."
            )
        metadata_dir = directory / "metadata"
        metadata_dir.mkdir(exist_ok=True)
        metadata = json.loads(
            Path(api.dataset_metadata(DATASET, str(metadata_dir))).read_bytes()
        )["info"]
        if metadata["datasetId"] != DATASET_ID or not any(
            x["name"] == "CC-BY-SA-4.0" for x in metadata["licenses"]
        ):
            raise ValueError("Unexpected dataset identity or license")
        card = {
            key: metadata[key]
            for key in ("title", "subtitle", "description", "keywords", "licenses")
        }
        card["id"] = DATASET
        # Update the pinned repository links on the existing card while preserving editorial credits.
        card["description"] = re.sub(
            re.escape(REPO) + r"/tree/[0-9a-f]{40}",
            f"{REPO}/tree/{commit}",
            card["description"],
        )
        card["description"] = re.sub(
            r"\[Git commit [0-9a-f]{7,40}\]",
            f"[Git commit {commit[:7]}]",
            card["description"],
        )
        stage = directory / "upload"
        with ZipFile(stage / "upanishads.zip") as archive:
            works = json.loads(archive.read("catalog.json"))
            count = sum(archive_work(archive, slug)["mantra_count"] for slug in works)
        card["subtitle"] = (
            f"{len(works)} Muktika Upanishads and {count:,} Sanskrit passages with IAST"
        )
        card["description"] = re.sub(
            r"The collection contains [\d,]+ numbered API records\.",
            f"The collection contains {count:,} numbered API records.",
            card["description"],
        )
        (stage / "dataset-metadata.json").write_text(
            json.dumps(card, ensure_ascii=False), encoding="utf-8"
        )
        result = api.dataset_create_version(
            str(stage),
            notes(commit),
            quiet=True,
            convert_to_csv=False,
            delete_old_versions=False,
        )
        if str(result.status).lower() != "ok" or result.error:
            raise RuntimeError(f"Kaggle upload failed: {result.status} {result.error}")
        print(f"Submitted Kaggle v{target} for {commit}.")
    with open(os.environ["GITHUB_OUTPUT"], "a") as output:
        print(f"version={target}", file=output)


def verify(commit, version, minutes):
    expected = manifest(commit)
    deadline = time.monotonic() + minutes * 60
    while True:
        try:
            info = public_info()
            current = info["currentVersionNumber"]
            if current > version:
                raise RuntimeError(
                    f"Kaggle v{version} has been superseded by v{current}"
                )
            target = next(
                (v for v in info["versions"] if v["versionNumber"] == version), None
            )
            if target and (
                target["versionNotes"] != notes(commit)
                or target["status"].lower() in ("failed", "error")
            ):
                raise RuntimeError(
                    f"Kaggle v{version} has unexpected provenance or failed processing"
                )
            if current == version and target and target["status"].lower() == "ready":
                # This URL must stay unversioned: the version-specific download becomes ready earlier.
                with ZipFile(io.BytesIO(fetch(f"{API}/download/{DATASET}"))) as archive:
                    different = file_differences(archive, expected)
                if not different:
                    print(
                        f"Kaggle default v{version}: verified all {len(expected)} filenames and SHA-256 hashes against {commit}."
                    )
                    return
                print(
                    f"Default ZIP differs at {len(different)} paths, including {different[:3]}.",
                    flush=True,
                )
            else:
                print(f"Kaggle default v{current}; waiting for v{version}.", flush=True)
        except (URLError, TimeoutError, BadZipFile, ConnectionError) as error:
            print(
                f"Download unavailable ({type(error).__name__}), retrying.", flush=True
            )
        if time.monotonic() >= deadline:
            raise TimeoutError(
                "The public default download did not match the tagged commit in time"
            )
        time.sleep(60)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    for name in ("prepare", "publish"):
        commands.add_parser(name).add_argument("directory", type=Path)
    check = commands.add_parser("verify")
    check.add_argument("version", type=int)
    check.add_argument("--minutes", type=int, default=300)
    args = parser.parse_args()
    sha = git("rev-parse", "HEAD^{commit}").decode().strip()
    if args.command == "verify":
        verify(sha, args.version, args.minutes)
    elif args.command == "prepare":
        args.directory.mkdir(parents=True, exist_ok=True)
        prepare(sha, args.directory)
    else:
        publish(sha, args.directory)
