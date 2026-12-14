<a href="https://vedicscriptures.github.io/docs/upanishads/"><img align="right" width="250" src="https://vedicscriptures.github.io/assets/images/covers/upanishads.webp" alt="A teacher and students at a riverside school"></a>

# Upanishads API

All 108 Upanishads in Muktika order, with 8,328 numbered Sanskrit passages, IAST and edition-specific references.

[Reader & API reference](https://vedicscriptures.github.io/docs/upanishads/) · [JSON index](https://vedicscriptures.github.io/upanishads/) · [Playground](https://vedicscriptures.github.io/?resource=upanishads/isha/1#playground) · [Kaggle download](https://www.kaggle.com/datasets/ptprashanttripathi/upanishads-api-database)

**Read the first mantra of Isha**

```sh
curl -fsSL https://vedicscriptures.github.io/upanishads/isha/1/
```

The [translation source index](TRANSLATION_SOURCES.md) links the API identifiers to Hindi editions and to individual English translations. Each numbered Sanskrit record has an `iast` field. Separate invocations and closing formulas carry a corresponding `_iast` field.

This repository holds the Sanskrit texts used by the [Vedic Scriptures Upanishads API](https://vedicscriptures.github.io/upanishads/). Each work has metadata at `data/<work>/index.json` and one JSON file per passage at `data/<work>/<passage>/index.json`. The order of works is stored in `catalog.json`.

See the [edition table for positions 10–108](#editions-for-catalogue-positions-10108) for record counts and Vedic affiliations.

## Isha Upanishad

[The dataset](data/isha/) contains the 18 numbered mantras of the Isha Upanishad, with the source’s Devanagari punctuation and numbering. The opening and closing invocations are available separately in the work metadata.

| Endpoint                                                             | Response                                                                   |
| -------------------------------------------------------------------- | -------------------------------------------------------------------------- |
| [List the works](https://vedicscriptures.github.io/upanishads/)      | Titles, identifiers and mantra counts                                      |
| [Isha Upanishad](https://vedicscriptures.github.io/upanishads/isha/) | Work metadata and both invocations                                         |
| [Mantra 1](https://vedicscriptures.github.io/upanishads/isha/1/)     | Mantra number and Sanskrit text. Replace `1` with any number through `18`. |

## Kena Upanishad

[The Kena text](data/kena/) contains 35 Sanskrit mantras in four khandas. The API's `number` runs from 1 to 35. Each record also gives the source's `khanda` and `number_in_khanda`. The [work metadata](https://vedicscriptures.github.io/upanishads/kena/) contains both invocations and the Sanskrit names and mantra counts of the four khandas.

| Khanda | Mantras in the source | API numbers                                                                                                             |
| ------ | --------------------: | ----------------------------------------------------------------------------------------------------------------------- |
| 1      |                     9 | [1](https://vedicscriptures.github.io/upanishads/kena/1/)–9                                                             |
| 2      |                     5 | [10](https://vedicscriptures.github.io/upanishads/kena/10/)–14                                                          |
| 3      |                    12 | [15](https://vedicscriptures.github.io/upanishads/kena/15/)–26                                                          |
| 4      |                     9 | [27](https://vedicscriptures.github.io/upanishads/kena/27/)–[35](https://vedicscriptures.github.io/upanishads/kena/35/) |

## Katha Upanishad

[Katha](data/katha/) has two adhyayas with three vallis each. Its 119 main mantras occupy API numbers 1–119. The sixth valli also numbers a peace invocation as 2.3.19. It is [record 120](https://vedicscriptures.github.io/upanishads/katha/120/), marked `kind: peace_invocation`. Each record gives `adhyaya`, `valli` and `number_in_valli`. The [work metadata](https://vedicscriptures.github.io/upanishads/katha/) includes both surrounding invocations and the closing formula.

| Adhyaya and valli | API records                                                     |
| ----------------- | --------------------------------------------------------------- |
| 1.1               | [1](https://vedicscriptures.github.io/upanishads/katha/1/)–29   |
| 1.2               | 30–54                                                           |
| 1.3               | 55–71                                                           |
| 2.1               | [72](https://vedicscriptures.github.io/upanishads/katha/72/)–86 |
| 2.2               | 87–101                                                          |
| 2.3               | 102–120                                                         |

## Prashna Upanishad

[Prashna](data/prashna/) contains 67 Sanskrit passages grouped into six questions. The [reader](https://vedicscriptures.github.io/docs/upanishads/prashna/) lets you jump to each question. The [work endpoint](https://vedicscriptures.github.io/upanishads/prashna/) gives the question names, counts and both invocations. Each passage has a continuous `number`, a question number (`prashna`) and a `number_in_prashna`.

| Question | Passages | API records                                                                                                                   |
| -------- | -------: | ----------------------------------------------------------------------------------------------------------------------------- |
| 1        |       16 | [1](https://vedicscriptures.github.io/upanishads/prashna/1/)–16                                                               |
| 2        |       13 | [17](https://vedicscriptures.github.io/upanishads/prashna/17/)–29                                                             |
| 3        |       12 | [30](https://vedicscriptures.github.io/upanishads/prashna/30/)–41                                                             |
| 4        |       11 | [42](https://vedicscriptures.github.io/upanishads/prashna/42/)–52                                                             |
| 5        |        7 | [53](https://vedicscriptures.github.io/upanishads/prashna/53/)–59                                                             |
| 6        |        8 | [60](https://vedicscriptures.github.io/upanishads/prashna/60/)–[67](https://vedicscriptures.github.io/upanishads/prashna/67/) |

## Mundaka Upanishad

[Mundaka](data/mundaka/) contains 64 numbered Sanskrit mantras in three mundakas, each with two khandas. The [reader](https://vedicscriptures.github.io/docs/upanishads/mundaka/) links to the start of each khanda. The [work endpoint](https://vedicscriptures.github.io/upanishads/mundaka/) gives the divisions, invocations and closing formula. Each mantra has a continuous `number` alongside its `mundaka`, `khanda` and `number_in_khanda`. For example, [record 49](https://vedicscriptures.github.io/upanishads/mundaka/49/) is 3.1.6, beginning “सत्यमेव जयते”.

| Mundaka and khanda | Mantras | API records                                                                                                                   |
| ------------------ | ------: | ----------------------------------------------------------------------------------------------------------------------------- |
| 1.1                |       9 | [1](https://vedicscriptures.github.io/upanishads/mundaka/1/)–9                                                                |
| 1.2                |      13 | [10](https://vedicscriptures.github.io/upanishads/mundaka/10/)–22                                                             |
| 2.1                |      10 | [23](https://vedicscriptures.github.io/upanishads/mundaka/23/)–32                                                             |
| 2.2                |      11 | [33](https://vedicscriptures.github.io/upanishads/mundaka/33/)–43                                                             |
| 3.1                |      10 | [44](https://vedicscriptures.github.io/upanishads/mundaka/44/)–53                                                             |
| 3.2                |      11 | [54](https://vedicscriptures.github.io/upanishads/mundaka/54/)–[64](https://vedicscriptures.github.io/upanishads/mundaka/64/) |

## Mandukya Upanishad

[Mandukya](data/mandukya/) contains twelve Sanskrit mantras in one sequence. The [reader](https://vedicscriptures.github.io/docs/upanishads/mandukya/) and [work endpoint](https://vedicscriptures.github.io/upanishads/mandukya/) include the opening invocation and closing colophon. Use `/upanishads/mandukya/1/` through `/upanishads/mandukya/12/` for individual mantras. In the [playground](https://vedicscriptures.github.io/?resource=upanishads/mandukya/2#playground), select **Upanishads → Mantra → Mandukya Upanishad** and choose a number.

## Taittiriya Upanishad

[Taittiriya](data/taittiriya/) has 31 anuvakas in three vallis. Each API record contains a complete anuvaka, its continuous `number`, its `valli` and its local `anuvaka` number. The shared `mantra_count` field counts anuvakas for this work. The [work endpoint](https://vedicscriptures.github.io/upanishads/taittiriya/) declares `record_unit` as `anuvaka`. The [reader](https://vedicscriptures.github.io/docs/upanishads/taittiriya/) links to each valli. [Try 2.1 in the playground](https://vedicscriptures.github.io/?resource=upanishads/taittiriya/13#playground).

| Valli                          | Anuvakas | API records                                                                                                                         |
| ------------------------------ | -------: | ----------------------------------------------------------------------------------------------------------------------------------- |
| 1 · शिक्षावल्ली (Shiksha)        |       12 | [1](https://vedicscriptures.github.io/upanishads/taittiriya/1/)–12                                                                  |
| 2 · ब्रह्मानन्दवल्ली (Brahmananda) |        9 | [13](https://vedicscriptures.github.io/upanishads/taittiriya/13/)–21                                                                |
| 3 · भृगुवल्ली (Bhrigu)            |       10 | [22](https://vedicscriptures.github.io/upanishads/taittiriya/22/)–[31](https://vedicscriptures.github.io/upanishads/taittiriya/31/) |

## Aitareya Upanishad

[Aitareya](data/aitareya/) contains 33 Sanskrit mantras in three adhyayas. The [reader](https://vedicscriptures.github.io/docs/upanishads/aitareya/) links to the five divisions printed in this edition. The [work endpoint](https://vedicscriptures.github.io/upanishads/aitareya/) includes the chapter structure, opening invocation and closing colophon.

| Adhyaya | Khanda in the source | Mantras | API records                                                                                                                     |
| ------- | -------------------- | ------: | ------------------------------------------------------------------------------------------------------------------------------- |
| 1       | 1                    |       4 | [1](https://vedicscriptures.github.io/upanishads/aitareya/1/)–4                                                                 |
| 1       | 2                    |       5 | [5](https://vedicscriptures.github.io/upanishads/aitareya/5/)–9                                                                 |
| 1       | 3                    |      14 | [10](https://vedicscriptures.github.io/upanishads/aitareya/10/)–23                                                              |
| 2       | —                    |       6 | [24](https://vedicscriptures.github.io/upanishads/aitareya/24/)–29                                                              |
| 3       | —                    |       4 | [30](https://vedicscriptures.github.io/upanishads/aitareya/30/)–[33](https://vedicscriptures.github.io/upanishads/aitareya/33/) |

Every record carries its continuous `number`, `adhyaya` and `number_in_adhyaya`. Chapter 1 also includes `khanda` and `number_in_khanda`. Record 32 contains “प्रज्ञानं ब्रह्म” in chapter 3, mantra 3. [Open it in the playground](https://vedicscriptures.github.io/?resource=upanishads/aitareya/32#playground).

## Chandogya Upanishad

[Chandogya](data/chandogya/) contains 631 numbered passages of the Samaveda in eight adhyayas and 154 khandas. Open a chapter in the [reader](https://vedicscriptures.github.io/docs/upanishads/chandogya/) to jump to a khanda. The [work endpoint](https://vedicscriptures.github.io/upanishads/chandogya/) gives the divisions, both invocations and the colophon. Each passage includes its continuous `number`, `adhyaya`, `number_in_adhyaya`, `khanda` and `number_in_khanda`.

| Adhyaya | Khandas | Passages | API records                                                            |
| ------: | ------: | -------: | ---------------------------------------------------------------------- |
|       1 |      13 |      104 | [1](https://vedicscriptures.github.io/upanishads/chandogya/1/)–104     |
|       2 |      24 |       82 | [105](https://vedicscriptures.github.io/upanishads/chandogya/105/)–186 |
|       3 |      19 |       95 | [187](https://vedicscriptures.github.io/upanishads/chandogya/187/)–281 |
|       4 |      17 |       79 | [282](https://vedicscriptures.github.io/upanishads/chandogya/282/)–360 |
|       5 |      24 |       89 | [361](https://vedicscriptures.github.io/upanishads/chandogya/361/)–449 |
|       6 |      16 |       69 | [450](https://vedicscriptures.github.io/upanishads/chandogya/450/)–518 |
|       7 |      26 |       51 | [519](https://vedicscriptures.github.io/upanishads/chandogya/519/)–569 |
|       8 |      15 |       62 | [570](https://vedicscriptures.github.io/upanishads/chandogya/570/)–631 |

Record 493 contains “तत्त्वमसि श्वेतकेतो” at 6.8.7. [Try it in the playground](https://vedicscriptures.github.io/?resource=upanishads/chandogya/493#playground).

Local numbers follow reading order within the khanda. At [2.3.1 (record 112)](https://vedicscriptures.github.io/upanishads/chandogya/112/) and [6.6.5 (record 480)](https://vedicscriptures.github.io/upanishads/chandogya/480/), the transcription prints ४ and ६ respectively. Both records preserve the printed marker in the Sanskrit text and expose it as `printed_number`.

The [catalog](catalog.json) sets the Muktika reading order. Download the full collection from the [Upanishads API Database on Kaggle](https://www.kaggle.com/datasets/ptprashanttripathi/upanishads-api-database).

## Brihadaranyaka Upanishad

The [reader](https://vedicscriptures.github.io/docs/upanishads/brihadaranyaka/) presents the plain Vajasaneyi edition. Its six adhyayas contain 80, 66, 99, 92, 30 and 75 passages across 47 brahmanas. Each record has a continuous number, an adhyaya, a brahmana and local numbers. At 3.9 the edition goes from printed number 27 to 29. The API preserves the printed markers and adds `printed_number` where it differs from the position in reading order. The work metadata includes the opening invocation and the closing Vajasaneyi colophon. Record 37 contains “असतो मा” at 1.3.28. [Open record 37 in the playground](https://vedicscriptures.github.io/?resource=upanishads/brihadaranyaka/37#playground).

## Editions for catalogue positions 10–108

The Veda labels and catalogue positions follow the _Muktika Upanishad_. Colophons retain the wording of each edition, including differences in attribution.

The API numbers records in reading order. Brihadaranyaka follows its three-part printed references, and Shvetashvatara follows 113 numbered mantras across six chapters. For the other new works, a _passage_ follows a source paragraph or a printed verse ending. Unnumbered prose, invocations, section headings and closing formulas can occupy records. `mantra_count` gives the number of API records. `record_unit` and `numbering_note` describe how to interpret them. Nrisimha Tapani includes both Purva and Uttara, and Darshana includes all ten khandas.

The edition manifest records the line range used for each work. Maintainers can find the pinned revisions in the private importer repository. Some editions contain nonstandard transliteration, variant readings and typesetting artifacts. The Jabali entry follows the Pippalada–Jabali dialogue. Tripadvibhuti Mahanarayana follows the Atharvaveda work of that title. [Edition manifest](scripts/muktika_editions.tsv)

### Scan-checked anthology texts

The Narayana, Advayataraka and Jabali passages were proofread against _ईशादिविंशोत्तरशतोपनिषदः_, fifth edition, edited by Narayana Ram Acharya (1948).

| Work         | Printed pages | API passages | Example correction    |
| ------------ | ------------- | -----------: | --------------------- |
| Narayana     | 151–152       |          1–6 | निर्बिकल्पो → निर्विकल्पो |
| Advayataraka | 384–386       |          1–2 | विष्णुभुक्तो → विष्णुभक्तो   |
| Jabali       | 627–628       |          1–3 | प्रातःस्वनं → प्रातःसवनं   |

The importer rejoins words broken across printed lines, restores spacing and applies the recorded readings. Advayataraka passage 1 retains the printed परमगुपदेशेन (p. 385) and वेदेत्युपनित् (p. 386). The page references use the numbers printed in the book. The public passage numbers follow the existing API order. [Page-by-page corrections](scripts/anthology_corrections.tsv)

### Transcription review of the other 105 works

The review covered 8,317 numbered passages. We rebuilt them from 140 pinned transcriptions and compared short stretches of text with the searchable text of three printed collections. We inspected page images for suspect readings, including broken Devanagari conjuncts, Latin letters inside Sanskrit words and typesetting commands in the text. This was a targeted visual review. An unflagged passage can still contain a transcription error.

The correction table records 541 edits in 377 passages across 56 works. Each row gives the work, passage, original character offset, transcription, replacement, edition year and zero-based scan leaf. The ⏎ symbol represents a line break. The printed witnesses are _ईशाद्यष्टोत्तरशतोपनिषदः_, edited by Vasudeva Sharma (third edition, 1925), _ईशादिविंशोत्तरशतोपनिषदः_, edited by Narayana Ram Acharya (1948), and _Upaniṣat Saṅgraha_, edited by J. L. Shastri (1980). [Correction table](scripts/passage_corrections.tsv)

In Brihajjabala 152 the scan restores the missing letters in **दिवीव चक्षुराततम्**. In Rudraksha Jabala 38 the published reading **दर्शनाच्छान्तिजनकं** follows the first printed footnote. For repeated Atharvaveda invocations, leaf 35 supplies the nasal sign **ꣳ** where some works abbreviate the prayer.

The table also records repairs to electronic markup. Brackets preserve the supplied alternatives in Tripura and Savitri. Brihadaranyaka 206’s malformed electronic note is transcribed in the table. Maitrayani 78 and Krishna 39 retain the longer wording of their pinned transcriptions. The cited print reads a shorter phrase in each case, so only the evident encoding error was corrected.

| No. | Upanishad                                                      | Veda              | API records |
| --: | -------------------------------------------------------------- | ----------------- | ----------: |
|  10 | [Brihadaranyaka](data/brihadaranyaka/)                         | Shukla Yajurveda  |         442 |
|  11 | [Brahma](data/brahma/)                                         | Krishna Yajurveda |           6 |
|  12 | [Kaivalya](data/kaivalya/)                                     | Krishna Yajurveda |          31 |
|  13 | [Jabala](data/jabala/)                                         | Shukla Yajurveda  |          15 |
|  14 | [Shvetashvatara](data/shvetashvatara/)                         | Krishna Yajurveda |         113 |
|  15 | [Hamsa](data/hamsa/)                                           | Shukla Yajurveda  |          24 |
|  16 | [Aruneya](data/aruneya/)                                       | Samaveda          |           8 |
|  17 | [Garbha](data/garbha/)                                         | Krishna Yajurveda |           9 |
|  18 | [Narayana](data/narayana/)                                     | Krishna Yajurveda |           6 |
|  19 | [Paramahamsa](data/paramahamsa/)                               | Shukla Yajurveda  |           7 |
|  20 | [Amritabindu](data/amritabindu/)                               | Krishna Yajurveda |          24 |
|  21 | [Amritanada](data/amritanada/)                                 | Krishna Yajurveda |          42 |
|  22 | [Atharvashiras](data/atharvashiras/)                           | Atharvaveda       |          43 |
|  23 | [Atharvashikha](data/atharvashikha/)                           | Atharvaveda       |           5 |
|  24 | [Maitrayani](data/maitrayani/)                                 | Samaveda          |         104 |
|  25 | [Kaushitaki Brahmana](data/kaushitaki-brahmana/)               | Samaveda          |          57 |
|  26 | [Brihajjabala](data/brihajjabala/)                             | Atharvaveda       |         155 |
|  27 | [Nrisimha Tapani](data/nrisimha-tapani/)                       | Atharvaveda       |         125 |
|  28 | [Kalagnirudra](data/kalagnirudra/)                             | Krishna Yajurveda |          13 |
|  29 | [Maitreyi](data/maitreyi/)                                     | Samaveda          |          80 |
|  30 | [Subala](data/subala/)                                         | Shukla Yajurveda  |          86 |
|  31 | [Kshurika](data/kshurika/)                                     | Krishna Yajurveda |          28 |
|  32 | [Mantrika](data/mantrika/)                                     | Shukla Yajurveda  |          22 |
|  33 | [Sarvasara](data/sarvasara/)                                   | Krishna Yajurveda |          24 |
|  34 | [Niralamba](data/niralamba/)                                   | Shukla Yajurveda  |          44 |
|  35 | [Shuka Rahasya](data/shuka-rahasya/)                           | Krishna Yajurveda |          60 |
|  36 | [Vajrasuchika](data/vajrasuchika/)                             | Samaveda          |          13 |
|  37 | [Tejobindu](data/tejobindu/)                                   | Krishna Yajurveda |         479 |
|  38 | [Nadabindu](data/nadabindu/)                                   | Rigveda           |          59 |
|  39 | [Dhyanabindu](data/dhyanabindu/)                               | Krishna Yajurveda |         121 |
|  40 | [Brahmavidya](data/brahmavidya/)                               | Krishna Yajurveda |         112 |
|  41 | [Yogatattva](data/yogatattva/)                                 | Krishna Yajurveda |         147 |
|  42 | [Atmabodha](data/atmabodha/)                                   | Samaveda          |          44 |
|  43 | [Narada Parivrajaka](data/narada-parivrajaka/)                 | Atharvaveda       |         246 |
|  44 | [Trishikhi Brahmana](data/trishikhi-brahmana/)                 | Shukla Yajurveda  |         180 |
|  45 | [Sita](data/sita/)                                             | Atharvaveda       |          39 |
|  46 | [Yoga Chudamani](data/yoga-chudamani/)                         | Samaveda          |         124 |
|  47 | [Nirvana](data/nirvana/)                                       | Rigveda           |          11 |
|  48 | [Mandala Brahmana](data/mandala-brahmana/)                     | Shukla Yajurveda  |          97 |
|  49 | [Dakshinamurti](data/dakshinamurti/)                           | Krishna Yajurveda |          36 |
|  50 | [Sharabha](data/sharabha/)                                     | Atharvaveda       |          37 |
|  51 | [Skanda](data/skanda/)                                         | Krishna Yajurveda |          19 |
|  52 | [Tripadvibhuti Mahanarayana](data/tripadvibhuti-mahanarayana/) | Atharvaveda       |          18 |
|  53 | [Advayataraka](data/advayataraka/)                             | Shukla Yajurveda  |           2 |
|  54 | [Rama Rahasya](data/rama-rahasya/)                             | Atharvaveda       |         156 |
|  55 | [Rama Tapani](data/rama-tapani/)                               | Atharvaveda       |         247 |
|  56 | [Vasudeva](data/vasudeva/)                                     | Samaveda          |           3 |
|  57 | [Mudgala](data/mudgala/)                                       | Samaveda          |          38 |
|  58 | [Shandilya](data/shandilya/)                                   | Atharvaveda       |          83 |
|  59 | [Paingala](data/paingala/)                                     | Shukla Yajurveda  |          32 |
|  60 | [Bhikshuka](data/bhikshuka/)                                   | Shukla Yajurveda  |           1 |
|  61 | [Maha](data/maha/)                                             | Samaveda          |         548 |
|  62 | [Shariraka](data/shariraka/)                                   | Krishna Yajurveda |          13 |
|  63 | [Yoga Shikha](data/yoga-shikha/)                               | Krishna Yajurveda |         396 |
|  64 | [Turiyatita Avadhuta](data/turiyatita-avadhuta/)               | Shukla Yajurveda  |           3 |
|  65 | [Sannyasa](data/sannyasa/)                                     | Samaveda          |         111 |
|  66 | [Paramahamsa Parivrajaka](data/paramahamsa-parivrajaka/)       | Atharvaveda       |           1 |
|  67 | [Akshamalika](data/akshamalika/)                               | Rigveda           |           4 |
|  68 | [Avyakta](data/avyakta/)                                       | Samaveda          |           8 |
|  69 | [Ekakshara](data/ekakshara/)                                   | Krishna Yajurveda |          15 |
|  70 | [Annapurna](data/annapurna/)                                   | Atharvaveda       |         347 |
|  71 | [Surya](data/surya/)                                           | Samaveda          |           7 |
|  72 | [Akshi](data/akshi/)                                           | Krishna Yajurveda |          52 |
|  73 | [Adhyatma](data/adhyatma/)                                     | Shukla Yajurveda  |          74 |
|  74 | [Kundika](data/kundika/)                                       | Samaveda          |          34 |
|  75 | [Savitri](data/savitri/)                                       | Samaveda          |          22 |
|  76 | [Atma](data/atma/)                                             | Samaveda          |          33 |
|  77 | [Pashupatabrahma](data/pashupatabrahma/)                       | Atharvaveda       |          51 |
|  78 | [Parabrahma](data/parabrahma/)                                 | Atharvaveda       |          18 |
|  79 | [Avadhuta](data/avadhuta/)                                     | Krishna Yajurveda |          36 |
|  80 | [Tripura Tapini](data/tripura-tapini/)                         | Atharvaveda       |          32 |
|  81 | [Devi](data/devi/)                                             | Atharvaveda       |          36 |
|  82 | [Tripura](data/tripura/)                                       | Rigveda           |          19 |
|  83 | [Katharudra](data/katharudra/)                                 | Krishna Yajurveda |          49 |
|  84 | [Bhavana](data/bhavana/)                                       | Atharvaveda       |          39 |
|  85 | [Rudra Hridaya](data/rudra-hridaya/)                           | Krishna Yajurveda |          54 |
|  86 | [Yoga Kundalini](data/yoga-kundalini/)                         | Krishna Yajurveda |         177 |
|  87 | [Bhasma Jabala](data/bhasma-jabala/)                           | Atharvaveda       |           5 |
|  88 | [Rudraksha Jabala](data/rudraksha-jabala/)                     | Samaveda          |          47 |
|  89 | [Ganapati](data/ganapati/)                                     | Atharvaveda       |          20 |
|  90 | [Darshana](data/darshana/)                                     | Samaveda          |         243 |
|  91 | [Tarasara](data/tarasara/)                                     | Shukla Yajurveda  |          19 |
|  92 | [Mahavakya](data/mahavakya/)                                   | Atharvaveda       |           3 |
|  93 | [Panchabrahma](data/panchabrahma/)                             | Krishna Yajurveda |          42 |
|  94 | [Pranagnihotra](data/pranagnihotra/)                           | Krishna Yajurveda |          16 |
|  95 | [Gopala Tapani](data/gopala-tapani/)                           | Atharvaveda       |         108 |
|  96 | [Krishna](data/krishna/)                                       | Atharvaveda       |          58 |
|  97 | [Yajnavalkya](data/yajnavalkya/)                               | Shukla Yajurveda  |          36 |
|  98 | [Varaha](data/varaha/)                                         | Krishna Yajurveda |         269 |
|  99 | [Shatyayaniya](data/shatyayaniya/)                             | Shukla Yajurveda  |          45 |
| 100 | [Hayagriva](data/hayagriva/)                                   | Atharvaveda       |          17 |
| 101 | [Dattatreya](data/dattatreya/)                                 | Atharvaveda       |           1 |
| 102 | [Garuda](data/garuda/)                                         | Atharvaveda       |          37 |
| 103 | [Kali Santarana](data/kali-santarana/)                         | Krishna Yajurveda |          10 |
| 104 | [Jabali](data/jabali/)                                         | Samaveda          |           3 |
| 105 | [Saubhagyalakshmi](data/saubhagyalakshmi/)                     | Rigveda           |          32 |
| 106 | [Sarasvati Rahasya](data/sarasvati-rahasya/)                   | Krishna Yajurveda |          57 |
| 107 | [Bahvricha](data/bahvricha/)                                   | Rigveda           |          11 |
| 108 | [Muktika](data/muktika/)                                       | Shukla Yajurveda  |         142 |

## Releasing a tag

Push a Git tag on the dataset commit to release. For example, from a clean checkout of the intended commit:

```sh
git tag -a v1.0.0 -m "Upanishads release"
git push origin refs/tags/v1.0.0
```

The [release workflow](.github/workflows/release.yml) runs on tag pushes. It pins the tagged commit in the website repository and waits until that revision is served on Pages. Chromium then opens the public playground, compares the catalogue and the changed work and passage responses with the tagged data, and checks removed URLs. The baseline is the preceding Kaggle dataset version. A release with only documentation or importer changes still tests a passage. [Deployed revision](https://vedicscriptures.github.io/assets/upanishads-release.json) · [Live playground](https://vedicscriptures.github.io/?resource=upanishads#playground)

After the browser checks pass, the workflow publishes the tagged Git archive to the existing dataset. The final job downloads the public default ZIP and verifies every filename and SHA-256 digest against the tagged Git blobs. Missing, extra, duplicate and modified files fail verification. Kaggle can serve the previous default for some time. The job polls for up to five hours and fails if the new default cannot be verified. [Kaggle dataset](https://www.kaggle.com/datasets/ptprashanttripathi/upanishads-api-database) · [Default download](https://www.kaggle.com/api/v1/datasets/download/ptprashanttripathi/upanishads-api-database)

Releases queue in GitHub Actions. Rerun a failed run from its Actions page. A retry recognizes an existing upload by its commit in the Kaggle version notes. If only the final verification failed, rerunning that job repeats the anonymous download check. The tag-only GitHub environment named `release` holds `KAGGLE_API_TOKEN` for the dataset owner and `PAGES_DEPLOY_KEY` for the website repository's write-enabled SSH deploy key.

## Source and license

[Dataset license](LICENSE)

**Isha.** The JSON splits the transcription into individual mantras and separates the two invocations.

**Kena.** The JSON retains the source's spellings, punctuation and local numbering. The opening and closing invocations are transcribed separately. Line-edge spaces, section colophons and the editorial footnote in 4.4 are excluded from the mantra text.

**Katha.** The JSON retains Sanskrit link labels and the numbered peace invocation and omits the first verse's commentary and the section colophons.

**Prashna.** The JSON incorporates the [documented scan corrections](scripts/passage_corrections.tsv), trims line-edge whitespace, separates both invocations and uses the six Sanskrit colophons to identify question boundaries. The paragraph between 3.3 and 3.5 has no printed number. The API assigns it [record 33](https://vedicscriptures.github.io/upanishads/prashna/33/) and local number 4, following the numbering in _Praśnopaniṣadbhāṣyam_. Its text retains the original ending.

**Mundaka.** The JSON keeps the printed three-part numbers, spelling and punctuation, trims line-edge whitespace and separates the surrounding invocations and final colophon. Both stanzas printed under 2.2.7 appear together in [record 39](https://vedicscriptures.github.io/upanishads/mundaka/39/). The opening invocation includes its salutation, and the closing invocation follows the abbreviated form in this edition.

**Mandukya.** The JSON retains the Sanskrit, line breaks and printed numbers, including the salutation at the start of mantra 1. The unnumbered opening invocation and closing colophon are stored separately.

**Taittiriya.** The JSON uses the anuvaka headings as boundaries, keeps the printed subdivisions, removes markup and trims line-edge whitespace. The first valli repeats its opening prayer as anuvaka 1. Both occurrences are retained. The second valli’s opening invocation, the final prayer and the colophon are stored separately from the numbered records.

**Aitareya.** The JSON preserves Sanskrit wording, punctuation and printed numbers, separates the opening invocation and final colophon, trims outer paragraph whitespace and omits navigation and further-reading links. Continuous and chapter-local numbers are supplied alongside the source’s khanda-local numbers in chapter 1.

**Chandogya.** The import splits passages at printed numbers, including adjacent passages on the same line. It preserves Sanskrit link labels and punctuation, separates the surrounding prayers and colophon, trims outer whitespace and omits editorial notes, navigation and media.

The [edition table](#editions-for-catalogue-positions-10108) describes catalogue positions 10–108. Maintainers can regenerate these 99 works from this checkout with `python3 ../scaraper/scripts/import_muktika.py` and a sibling checkout of the private `scaraper` repository.

For positions 1–9, run the corresponding work’s importer from the same private checkout, for example `python3 ../scaraper/scripts/import_isha.py`. Each importer uses the edition records and corrections maintained with the dataset. The website and tag-release workflow use the checked-in JSON.

## Regenerating IAST

The `iast` field gives the Roman reading of each numbered Sanskrit passage. After importing Sanskrit, run `python scripts/update_iast.py ../upanishads` from a sibling website checkout with `indic-transliteration==2.3.110` installed. Add `--check` to verify every field against its source. [Generator and conventions](https://github.com/vedicscriptures/vedicscriptures.github.io#languages-and-translation-editions)
