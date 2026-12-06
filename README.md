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

## Prashna Upanishad

[Prashna](texts/prashna.json) contains 67 Sanskrit passages grouped into six questions. The [reader](https://vedicscriptures.github.io/docs/upanishads/prashna/) lets you jump to each question. The [work endpoint](https://vedicscriptures.github.io/upanishads/prashna/) gives the question names, counts and both invocations. Each passage has a continuous `number`, a question number (`prashna`) and a `number_in_prashna`.

| Question | Passages | API records |
| --- | ---: | --- |
| 1 | 16 | [1](https://vedicscriptures.github.io/upanishads/prashna/1/)–16 |
| 2 | 13 | [17](https://vedicscriptures.github.io/upanishads/prashna/17/)–29 |
| 3 | 12 | [30](https://vedicscriptures.github.io/upanishads/prashna/30/)–41 |
| 4 | 11 | [42](https://vedicscriptures.github.io/upanishads/prashna/42/)–52 |
| 5 | 7 | [53](https://vedicscriptures.github.io/upanishads/prashna/53/)–59 |
| 6 | 8 | [60](https://vedicscriptures.github.io/upanishads/prashna/60/)–[67](https://vedicscriptures.github.io/upanishads/prashna/67/) |

## Mundaka Upanishad

[Mundaka](texts/mundaka.json) contains 64 numbered Sanskrit mantras in three mundakas, each with two khandas. The [reader](https://vedicscriptures.github.io/docs/upanishads/mundaka/) links to the start of each khanda. The [work endpoint](https://vedicscriptures.github.io/upanishads/mundaka/) gives the divisions, invocations and closing formula. Each mantra has a continuous `number` alongside its `mundaka`, `khanda` and `number_in_khanda`. For example, [record 49](https://vedicscriptures.github.io/upanishads/mundaka/49/) is 3.1.6, beginning “सत्यमेव जयते”.

| Mundaka and khanda | Mantras | API records |
| --- | ---: | --- |
| 1.1 | 9 | [1](https://vedicscriptures.github.io/upanishads/mundaka/1/)–9 |
| 1.2 | 13 | [10](https://vedicscriptures.github.io/upanishads/mundaka/10/)–22 |
| 2.1 | 10 | [23](https://vedicscriptures.github.io/upanishads/mundaka/23/)–32 |
| 2.2 | 11 | [33](https://vedicscriptures.github.io/upanishads/mundaka/33/)–43 |
| 3.1 | 10 | [44](https://vedicscriptures.github.io/upanishads/mundaka/44/)–53 |
| 3.2 | 11 | [54](https://vedicscriptures.github.io/upanishads/mundaka/54/)–[64](https://vedicscriptures.github.io/upanishads/mundaka/64/) |

## Mandukya Upanishad

[Mandukya](texts/mandukya.json) contains twelve Sanskrit mantras in one sequence. The [reader](https://vedicscriptures.github.io/docs/upanishads/mandukya/) and [work endpoint](https://vedicscriptures.github.io/upanishads/mandukya/) include the opening invocation and closing colophon. Use `/upanishads/mandukya/1/` through `/upanishads/mandukya/12/` for individual mantras. In the [playground](https://vedicscriptures.github.io/?resource=upanishads/mandukya/2#playground), select **Upanishads → Mantra → Mandukya Upanishad** and choose a number.

## Taittiriya Upanishad

[Taittiriya](texts/taittiriya.json) has 31 anuvakas in three vallis. Each API record contains a complete anuvaka, its continuous `number`, its `valli` and its local `anuvaka` number. The shared `mantra_count` field counts anuvakas for this work. The [work endpoint](https://vedicscriptures.github.io/upanishads/taittiriya/) declares `record_unit` as `anuvaka`. The [reader](https://vedicscriptures.github.io/docs/upanishads/taittiriya/) links to each valli. [Try 2.1 in the playground](https://vedicscriptures.github.io/?resource=upanishads/taittiriya/13#playground).

| Valli | Anuvakas | API records | Sanskrit Wikisource revision |
| --- | ---: | --- | --- |
| 1 · शिक्षावल्ली (Shiksha) | 12 | [1](https://vedicscriptures.github.io/upanishads/taittiriya/1/)–12 | [41419](https://sa.wikisource.org/w/index.php?oldid=41419) |
| 2 · ब्रह्मानन्दवल्ली (Brahmananda) | 9 | [13](https://vedicscriptures.github.io/upanishads/taittiriya/13/)–21 | [41421](https://sa.wikisource.org/w/index.php?oldid=41421) |
| 3 · भृगुवल्ली (Bhrigu) | 10 | [22](https://vedicscriptures.github.io/upanishads/taittiriya/22/)–[31](https://vedicscriptures.github.io/upanishads/taittiriya/31/) | [41420](https://sa.wikisource.org/w/index.php?oldid=41420) |

## Aitareya Upanishad

[Aitareya](texts/aitareya.json) contains 33 Sanskrit mantras in three adhyayas. The [reader](https://vedicscriptures.github.io/docs/upanishads/aitareya/) links to the five divisions printed in this edition. The [work endpoint](https://vedicscriptures.github.io/upanishads/aitareya/) includes the chapter structure, opening invocation and closing colophon.

| Adhyaya | Khanda in the source | Mantras | API records |
| --- | --- | ---: | --- |
| 1 | 1 | 4 | [1](https://vedicscriptures.github.io/upanishads/aitareya/1/)–4 |
| 1 | 2 | 5 | [5](https://vedicscriptures.github.io/upanishads/aitareya/5/)–9 |
| 1 | 3 | 14 | [10](https://vedicscriptures.github.io/upanishads/aitareya/10/)–23 |
| 2 | — | 6 | [24](https://vedicscriptures.github.io/upanishads/aitareya/24/)–29 |
| 3 | — | 4 | [30](https://vedicscriptures.github.io/upanishads/aitareya/30/)–[33](https://vedicscriptures.github.io/upanishads/aitareya/33/) |

Every record carries its continuous `number`, `adhyaya` and `number_in_adhyaya`. Chapter 1 also includes `khanda` and `number_in_khanda`. Record 32 contains “प्रज्ञानं ब्रह्म” in chapter 3, mantra 3. [Open it in the playground](https://vedicscriptures.github.io/?resource=upanishads/aitareya/32#playground).

## Chandogya Upanishad

[Chandogya](texts/chandogya.json) contains 631 numbered passages of the Samaveda in eight adhyayas and 154 khandas. Open a chapter in the [reader](https://vedicscriptures.github.io/docs/upanishads/chandogya/) to jump to a khanda. The [work endpoint](https://vedicscriptures.github.io/upanishads/chandogya/) gives the divisions, both invocations and the colophon. Each passage includes its continuous `number`, `adhyaya`, `number_in_adhyaya`, `khanda` and `number_in_khanda`.

| Adhyaya | Khandas | Passages | API records | Wikisource revision |
| ---: | ---: | ---: | --- | --- |
| 1 | 13 | 104 | [1](https://vedicscriptures.github.io/upanishads/chandogya/1/)–104 | [409248](https://sa.wikisource.org/w/index.php?oldid=409248) |
| 2 | 24 | 82 | [105](https://vedicscriptures.github.io/upanishads/chandogya/105/)–186 | [311182](https://sa.wikisource.org/w/index.php?oldid=311182) |
| 3 | 19 | 95 | [187](https://vedicscriptures.github.io/upanishads/chandogya/187/)–281 | [369805](https://sa.wikisource.org/w/index.php?oldid=369805) |
| 4 | 17 | 79 | [282](https://vedicscriptures.github.io/upanishads/chandogya/282/)–360 | [334286](https://sa.wikisource.org/w/index.php?oldid=334286) |
| 5 | 24 | 89 | [361](https://vedicscriptures.github.io/upanishads/chandogya/361/)–449 | [223617](https://sa.wikisource.org/w/index.php?oldid=223617) |
| 6 | 16 | 69 | [450](https://vedicscriptures.github.io/upanishads/chandogya/450/)–518 | [223618](https://sa.wikisource.org/w/index.php?oldid=223618) |
| 7 | 26 | 51 | [519](https://vedicscriptures.github.io/upanishads/chandogya/519/)–569 | [223782](https://sa.wikisource.org/w/index.php?oldid=223782) |
| 8 | 15 | 62 | [570](https://vedicscriptures.github.io/upanishads/chandogya/570/)–631 | [403509](https://sa.wikisource.org/w/index.php?oldid=403509) |

Record 493 contains “तत्त्वमसि श्वेतकेतो” at 6.8.7. [Try it in the playground](https://vedicscriptures.github.io/?resource=upanishads/chandogya/493#playground).

Local numbers follow reading order within the khanda. At [2.3.1 (record 112)](https://vedicscriptures.github.io/upanishads/chandogya/112/) and [6.6.5 (record 480)](https://vedicscriptures.github.io/upanishads/chandogya/480/), the transcription prints ४ and ६ respectively. Both records preserve the printed marker in the Sanskrit text and expose it as `printed_number`.

The [catalog](catalog.json) sets the API's reading order. All nine works are available in the [Upanishads API Database on Kaggle](https://www.kaggle.com/datasets/ptprashanttripathi/upanishads-api-database).

## Source and license

The Isha transcription is credited to the Sanskrit Wikisource contributors and is redistributed under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). The source is [ईशोपनिषत्, revision 37761](https://sa.wikisource.org/w/index.php?oldid=37761). The JSON splits the transcription into individual mantras and separates the two invocations. The Shukla Yajurveda affiliation follows the [Wikisource catalogue](https://sa.wikisource.org/wiki/उपनिषदः).

The Kena transcription uses [केनोपनिषद्, revision 407400](https://sa.wikisource.org/w/index.php?oldid=407400) by Sanskrit Wikisource contributors, licensed under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). The Samaveda affiliation follows the [Wikisource catalogue](https://sa.wikisource.org/wiki/उपनिषदः). The JSON retains the source's spellings, punctuation and local numbering. The opening and closing invocations are transcribed separately. Line-edge spaces, section colophons and the editorial footnote in 4.4 are excluded from the mantra text.

The Katha transcription is credited to Sanskrit Wikisource contributors under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). The six pinned revisions above supply the text. For the first valli, revision 41260 preserves all 29 printed verse numbers. The JSON retains Sanskrit link labels and the numbered peace invocation and omits the first verse's commentary and the section colophons. The [work index](https://sa.wikisource.org/w/index.php?oldid=41373) identifies the two adhyayas and the [catalogue](https://sa.wikisource.org/wiki/उपनिषदः) gives the Krishna Yajurveda affiliation.

The Prashna text follows the Sanskrit Wikisource contributors’ transcription in [प्रश्न उपनिषद्, revision 400463](https://sa.wikisource.org/w/index.php?oldid=400463), licensed under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). The [catalogue](https://sa.wikisource.org/w/index.php?oldid=418102) gives its Atharvaveda affiliation. The JSON preserves the spelling and punctuation, trims line-edge whitespace, separates both invocations and uses the six Sanskrit colophons to identify question boundaries. The paragraph between 3.3 and 3.5 has no printed number. The API assigns it [record 33](https://vedicscriptures.github.io/upanishads/prashna/33/) and local number 4, corroborated by [प्रश्नोपनिषद्भाष्यम्, revision 119150](https://sa.wikisource.org/w/index.php?oldid=119150). Its text retains the original ending.

The Mundaka transcription is by Sanskrit Wikisource contributors and is licensed under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). The text follows [मुण्डकोपनिषद्, revision 415828](https://sa.wikisource.org/w/index.php?oldid=415828). Its closing formula identifies the Atharvaveda affiliation. The JSON keeps the printed three-part numbers, spelling and punctuation, trims line-edge whitespace and separates the surrounding invocations and final colophon. Both stanzas printed under 2.2.7 appear together in [record 39](https://vedicscriptures.github.io/upanishads/mundaka/39/). The opening invocation includes its salutation, and the closing invocation follows the abbreviated form in this edition.

The Mandukya transcription is by Sanskrit Wikisource contributors and is licensed under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). The [source page, माण्डुक्योपनिषत्, revision 414993](https://sa.wikisource.org/w/index.php?oldid=414993), spells the title माण्डूक्योपनिषत् in the text. The [Wikisource catalogue](https://sa.wikisource.org/w/index.php?oldid=418102) identifies the Atharvaveda affiliation. The JSON retains the Sanskrit, line breaks and printed numbers, including the salutation at the start of mantra 1. The unnumbered opening invocation and closing colophon are stored separately.

The Taittiriya text follows the three Sanskrit Wikisource revisions listed above, credited to Sanskrit Wikisource contributors under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). The [work index](https://sa.wikisource.org/w/index.php?oldid=41423) orders the vallis, and the [catalogue](https://sa.wikisource.org/w/index.php?oldid=418102) identifies the Krishna Yajurveda affiliation. These revisions present the Sanskrit text before later commentary additions. The JSON uses the anuvaka headings as boundaries, keeps the printed subdivisions, removes wiki formatting and trims line-edge whitespace. The first valli repeats its opening prayer as anuvaka 1. Both occurrences are retained. The second valli’s opening invocation, the final prayer and the colophon are stored separately from the numbered records.

The Aitareya transcription follows [ऐतरेयोपनिषद्, revision 230282](https://sa.wikisource.org/w/index.php?oldid=230282) by Sanskrit Wikisource contributors, licensed under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). The [Wikisource catalogue](https://sa.wikisource.org/w/index.php?oldid=418102) identifies its Rigveda affiliation. The JSON preserves Sanskrit wording, punctuation and printed numbers, separates the opening invocation and final colophon, trims outer paragraph whitespace and omits navigation and further-reading links. Continuous and chapter-local numbers are supplied alongside the source’s khanda-local numbers in chapter 1.

The Chandogya transcription is by Sanskrit Wikisource contributors, licensed under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). The [work index, revision 226101](https://sa.wikisource.org/w/index.php?oldid=226101), lists all eight chapters. The [chapter table](#chandogya-upanishad) links each exact revision. Its Samaveda affiliation follows the [Wikisource catalogue](https://sa.wikisource.org/w/index.php?oldid=418102). The import splits passages at printed numbers, including adjacent passages on the same line. It preserves Sanskrit link labels and punctuation, separates the surrounding prayers and colophon, trims outer whitespace and omits editorial notes, navigation and media.

Run the import script for the corresponding edition with Python 3.9 or later, for example `python3 scripts/import_chandogya.py`. The other scripts are `scripts/import_isha.py`, `scripts/import_kena.py`, `scripts/import_katha.py`, `scripts/import_prashna.py`, `scripts/import_mundaka.py`, `scripts/import_mandukya.py`, `scripts/import_taittiriya.py` and `scripts/import_aitareya.py`. Website builds read the checked-in JSON.
