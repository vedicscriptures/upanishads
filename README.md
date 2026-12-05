# Upanishads

This repository holds the Sanskrit texts used by the [Vedic Scriptures Upanishads API](https://vedicscriptures.github.io/upanishads/). Each JSON file in `texts/` names its edition, language, source and license.

## Isha Upanishad

[The dataset](texts/isha.json) contains the 18 numbered mantras of the Isha Upanishad, with the source’s Devanagari punctuation and numbering. The opening and closing invocations are available separately in the work metadata.

| Endpoint | Response |
| --- | --- |
| [List the works](https://vedicscriptures.github.io/upanishads/) | Titles, identifiers and mantra counts |
| [Isha Upanishad](https://vedicscriptures.github.io/upanishads/isha/) | Work metadata, invocations and source attribution |
| [Mantra 1](https://vedicscriptures.github.io/upanishads/isha/1/) | Number, Sanskrit text and source attribution. Replace `1` with any number through `18`. |

## Source and license

The Isha transcription is credited to the Sanskrit Wikisource contributors and is redistributed under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). The source is [ईशोपनिषत्, revision 37761](https://sa.wikisource.org/w/index.php?oldid=37761). The JSON splits the transcription into individual mantras and separates the two invocations. The Shukla Yajurveda affiliation follows the [Wikisource catalogue](https://sa.wikisource.org/wiki/उपनिषदः).

To reproduce this edition, run `python3 scripts/import_isha.py` with Python 3.9 or later. Website builds read the checked-in JSON.
