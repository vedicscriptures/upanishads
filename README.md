# Upanishads

This repository holds the Sanskrit texts used by the [Vedic Scriptures Upanishads API](https://vedicscriptures.github.io/upanishads/). Each JSON file in `texts/` names its edition, language, source and license.

## Isha Upanishad

[The dataset](texts/isha.json) contains the 18 numbered mantras of the Isha Upanishad, with the source’s Devanagari punctuation and numbering. The opening and closing invocations are available separately in the work metadata.

| Endpoint | Response |
| --- | --- |
| [List the works](https://vedicscriptures.github.io/upanishads/) | Titles, identifiers and mantra counts |
| [Isha Upanishad](https://vedicscriptures.github.io/upanishads/isha/) | Work metadata and both invocations |
| [Mantra 1](https://vedicscriptures.github.io/upanishads/isha/1/) | Mantra number and Sanskrit text. Replace `1` with any number through `18`. |

## Kena Upanishad

[The Kena text](texts/kena.json) contains 35 Sanskrit mantras in four khandas. The API's `number` runs from 1 to 35. Each record also gives the source's `khanda` and `number_in_khanda`. The [work metadata](https://vedicscriptures.github.io/upanishads/kena/) contains both invocations and the Sanskrit names and mantra counts of the four khandas.

| Khanda | Mantras in the source | API numbers |
| --- | ---: | --- |
| 1 | 9 | [1](https://vedicscriptures.github.io/upanishads/kena/1/)–9 |
| 2 | 5 | [10](https://vedicscriptures.github.io/upanishads/kena/10/)–14 |
| 3 | 12 | [15](https://vedicscriptures.github.io/upanishads/kena/15/)–26 |
| 4 | 9 | [27](https://vedicscriptures.github.io/upanishads/kena/27/)–[35](https://vedicscriptures.github.io/upanishads/kena/35/) |

## Katha Upanishad

[Katha](texts/katha.json) has two adhyayas with three vallis each. Its 119 main mantras occupy API numbers 1–119. The sixth valli also numbers a peace invocation as 2.3.19. It is [record 120](https://vedicscriptures.github.io/upanishads/katha/120/), marked `kind: peace_invocation`. Each record gives `adhyaya`, `valli` and `number_in_valli`. The [work metadata](https://vedicscriptures.github.io/upanishads/katha/) includes both surrounding invocations and the closing formula.

| Adhyaya and valli | API records | Wikisource revision |
| --- | --- | --- |
| 1.1 | [1](https://vedicscriptures.github.io/upanishads/katha/1/)–29 | [41260](https://sa.wikisource.org/w/index.php?oldid=41260) |
| 1.2 | 30–54 | [403128](https://sa.wikisource.org/w/index.php?oldid=403128) |
| 1.3 | 55–71 | [403129](https://sa.wikisource.org/w/index.php?oldid=403129) |
| 2.1 | [72](https://vedicscriptures.github.io/upanishads/katha/72/)–86 | [403126](https://sa.wikisource.org/w/index.php?oldid=403126) |
| 2.2 | 87–101 | [403132](https://sa.wikisource.org/w/index.php?oldid=403132) |
| 2.3 | 102–120 | [403133](https://sa.wikisource.org/w/index.php?oldid=403133) |

The [catalog](catalog.json) sets the API's reading order. All three works are available in the [Upanishads API Database on Kaggle](https://www.kaggle.com/datasets/ptprashanttripathi/upanishads-api-database).

## Source and license

The Isha transcription is credited to the Sanskrit Wikisource contributors and is redistributed under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). The source is [ईशोपनिषत्, revision 37761](https://sa.wikisource.org/w/index.php?oldid=37761). The JSON splits the transcription into individual mantras and separates the two invocations. The Shukla Yajurveda affiliation follows the [Wikisource catalogue](https://sa.wikisource.org/wiki/उपनिषदः).

The Kena transcription uses [केनोपनिषद्, revision 407400](https://sa.wikisource.org/w/index.php?oldid=407400) by Sanskrit Wikisource contributors, licensed under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). The Samaveda affiliation follows the [Wikisource catalogue](https://sa.wikisource.org/wiki/उपनिषदः). The JSON retains the source's spellings, punctuation and local numbering. The opening and closing invocations are transcribed separately. Line-edge spaces, section colophons and the editorial footnote in 4.4 are excluded from the mantra text.

The Katha transcription is credited to Sanskrit Wikisource contributors under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). The six pinned revisions above supply the text. For the first valli, revision 41260 preserves all 29 printed verse numbers. The JSON retains Sanskrit link labels and the numbered peace invocation and omits the first verse's commentary and the section colophons. The [work index](https://sa.wikisource.org/w/index.php?oldid=41373) identifies the two adhyayas and the [catalogue](https://sa.wikisource.org/wiki/उपनिषदः) gives the Krishna Yajurveda affiliation.

Run `python3 scripts/import_isha.py`, `python3 scripts/import_kena.py` or `python3 scripts/import_katha.py` with Python 3.9 or later to reproduce the corresponding edition. Website builds read the checked-in JSON.
