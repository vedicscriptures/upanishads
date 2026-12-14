"""Regression checks for the release gate and its choice of passages."""

import io
import json
import hashlib
import warnings
from zipfile import ZipFile
from unittest import TestCase, main, mock

import kaggle_release as release
from playground import plan


def zip_bytes(files):
    output = io.BytesIO()
    with ZipFile(output, "w") as archive:
        for path, data in files:
            archive.writestr(path, data)
    return output.getvalue()


class DownloadGate(TestCase):
    files = [("texts/test.json", b"tagged"), (".github/CODEOWNERS", b"owner")]
    expected = {name: hashlib.sha256(data).digest() for name, data in files}

    def test_manifest_covers_names_and_content(self):
        cases = [
            (self.files, []),
            (self.files[::-1], []),
            (self.files[:1], [".github/CODEOWNERS"]),
            (self.files + [("extra", b"x")], ["extra"]),
            ([("texts/test.json", b"stale"), self.files[1]], ["texts/test.json"]),
        ]
        for files, differences in cases:
            with (
                self.subTest(files=files),
                ZipFile(io.BytesIO(zip_bytes(files))) as archive,
            ):
                self.assertEqual(
                    release.file_differences(archive, self.expected), differences
                )
        with warnings.catch_warnings():
            warnings.simplefilter("ignore", UserWarning)
            with ZipFile(io.BytesIO(zip_bytes(self.files + self.files[:1]))) as archive:
                with self.assertRaisesRegex(ValueError, "Duplicate"):
                    release.file_differences(archive, self.expected)

    def test_ready_version_with_stale_default_fails(self):
        sha = "a" * 40
        version = {
            "versionNumber": 13,
            "versionNotes": release.notes(sha),
            "status": "Ready",
        }
        info = {"currentVersionNumber": 13, "versions": [version]}
        with (
            mock.patch.object(release, "manifest", return_value=self.expected),
            mock.patch.object(release, "public_info", return_value=info),
            mock.patch.object(
                release, "fetch", return_value=zip_bytes(self.files[:1])
            ) as fetch,
        ):
            with self.assertRaises(TimeoutError):
                release.verify(sha, 13, 0)
            fetch.assert_called_once_with(f"{release.API}/download/{release.DATASET}")
            fetch.return_value = zip_bytes(self.files)
            release.verify(sha, 13, 0)
            info["currentVersionNumber"] = 12
            with self.assertRaises(TimeoutError):
                release.verify(sha, 13, 0)


def scripture(rows, language="sa", split=False):
    work = {
        "id": "test",
        "title": "Test",
        "name": "Test",
        "language": language,
        "source": {"license": "CC BY-SA 4.0"},
        "mantra_count": len(rows),
        "mantras": rows,
    }
    files = [("catalog.json", '["test"]')]
    if split:
        work.pop("mantras")
        files.append(("data/test/index.json", json.dumps(work)))
        files.extend(
            (f"data/test/{row['number']}/index.json", json.dumps(row)) for row in rows
        )
    else:
        files.append(("texts/test.json", json.dumps(work)))
    return ZipFile(io.BytesIO(zip_bytes(files)))


class PlaygroundPlan(TestCase):
    def test_split_layout_preserves_release_passages(self):
        rows = [{"number": n, "text": str(n)} for n in (1, 2)]
        referenced = [{**row, "reference": {"passage": row["number"]}} for row in rows]
        with scripture(rows) as old, scripture(referenced, split=True) as new:
            self.assertEqual(set(plan(old, new)["changed"]), {"test/1"})
            self.assertEqual(plan(old, new)["removed"], [])
        with scripture(rows, split=True) as old, scripture(rows[:1], split=True) as new:
            self.assertEqual(plan(old, new)["removed"], ["test/2"])

    def test_edits_additions_removals_and_metadata(self):
        rows = [{"number": n, "text": str(n)} for n in (1, 2, 3)]
        with (
            scripture(rows) as old,
            scripture([rows[0], {"number": 2, "text": "updated"}]) as new,
        ):
            checks = plan(old, new)
            self.assertEqual(set(checks["changed"]), {"test", "test/2"})
            self.assertEqual(checks["changed"]["test/2"]["text"], "updated")
            self.assertEqual(checks["removed"], ["test/3"])
            self.assertNotIn("source", checks["changed"]["test"])
            reverse = plan(new, old)
            self.assertEqual(set(reverse["changed"]), {"test", "test/2", "test/3"})
        with scripture(rows) as old, scripture(rows, "hi") as new:
            self.assertEqual(
                set(plan(old, new)["changed"]), {"test", "test/1", "test/2", "test/3"}
            )
        with scripture(rows) as old, scripture(rows) as new:
            self.assertIn("test/1", plan(old, new)["changed"])


if __name__ == "__main__":
    main()
