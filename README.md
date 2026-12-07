<a href="https://vedicscriptures.github.io/docs/upanishads/"><img align="right" width="250" src="https://vedicscriptures.github.io/assets/images/covers/upanishads.webp" alt="A teacher and students at a riverside school"></a>

# Upanishads API

All 108 Upanishads in Muktika order, with 8,328 numbered Sanskrit passages, IAST and edition-specific references.

[Reader & API reference](https://vedicscriptures.github.io/docs/upanishads/) · [JSON index](https://vedicscriptures.github.io/upanishads/) · [Playground](https://vedicscriptures.github.io/?resource=upanishads/isha/1#playground) · [Kaggle download](https://www.kaggle.com/datasets/ptprashanttripathi/upanishads-api-database)

**Read the first mantra of Isha**

```sh
curl -fsSL https://vedicscriptures.github.io/upanishads/isha/1/
```

The [translation source index](TRANSLATION_SOURCES.md) links the API identifiers to Hindi editions and to individual English translations. Each numbered Sanskrit record has an `iast` field. Separate invocations and closing formulas carry a corresponding `_iast` field.

This repository holds the Sanskrit texts used by the [Vedic Scriptures Upanishads API](https://vedicscriptures.github.io/upanishads/). Each JSON file in `texts/` names its edition, language, source and license.

See the [edition table for positions 10–108](#editions-for-catalogue-positions-10108) for record counts and pinned sources.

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

The [catalog](catalog.json) sets the Muktika reading order. Download the full collection from the [Upanishads API Database on Kaggle](https://www.kaggle.com/datasets/ptprashanttripathi/upanishads-api-database).

## Brihadaranyaka Upanishad

The [reader](https://vedicscriptures.github.io/docs/upanishads/brihadaranyaka/) presents the plain Vajasaneyi edition listed in the [Wikisource index](https://sa.wikisource.org/w/index.php?oldid=315568). Its six adhyayas contain 80, 66, 99, 92, 30 and 75 passages across 47 brahmanas. Each record has a continuous number, an adhyaya, a brahmana and local numbers. At 3.9 the edition goes from printed number 27 to 29. The API preserves the printed markers and adds `printed_number` where it differs from the position in reading order. The work metadata includes the opening invocation and the closing Vajasaneyi colophon. Record 37 contains “असतो मा” at 1.3.28. [Open record 37 in the playground](https://vedicscriptures.github.io/?resource=upanishads/brihadaranyaka/37#playground).

## Editions for catalogue positions 10–108

All editions in the table are Devanagari transcriptions by Sanskrit Wikisource contributors. Their JSON adaptations use [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Each source link identifies the exact revision. The Veda labels and catalogue positions follow the [108-work index, revision 418102](https://sa.wikisource.org/w/index.php?oldid=418102). Colophons retain the wording of the chosen editions, including any differences in attribution.

The API numbers records in reading order. Brihadaranyaka follows its three-part printed references, and Shvetashvatara follows 113 numbered mantras across six chapters. For the other new works, a *passage* follows a source paragraph or a printed verse ending. Unnumbered prose, invocations, section headings and closing formulas can occupy records. `mantra_count` gives the number of API records. `record_unit` and `numbering_note` describe how to interpret them. Nrisimha Tapani includes both Purva and Uttara, and Darshana includes all ten khandas.

The edition manifest records the Wikisource revision and line range used for each work. Some editions contain nonstandard transliteration, variant readings and typesetting artifacts. The Jabali entry follows the Pippalada–Jabali dialogue. Tripadvibhuti Mahanarayana follows the Atharvaveda work of that title. [Edition manifest](scripts/muktika_editions.tsv)

### Scan-checked anthology texts

The Narayana, Advayataraka and Jabali passages were proofread against *ईशादिविंशोत्तरशतोपनिषदः*, fifth edition, edited by Narayana Ram Acharya and printed by Nirnaya Sagar Press in Bombay in 1948. The base OCR is credited to Sanskrit Wikisource contributors. The corrected transcriptions and JSON adaptations are licensed under CC BY-SA 4.0. [Printed title page](https://archive.org/details/120UpanishadSan/page/n1/mode/1up) · [Wikisource anthology](https://sa.wikisource.org/w/index.php?oldid=100437) · [License](https://creativecommons.org/licenses/by-sa/4.0/)

| Work | Printed pages | API passages | Example correction |
| --- | --- | ---: | --- |
| Narayana | [151–152](https://archive.org/details/120UpanishadSan/page/n165/mode/1up) | 1–6 | निर्बिकल्पो → निर्विकल्पो |
| Advayataraka | [384–386](https://archive.org/details/120UpanishadSan/page/n398/mode/1up) | 1–2 | विष्णुभुक्तो → विष्णुभक्तो |
| Jabali | [627–628](https://archive.org/details/120UpanishadSan/page/n641/mode/1up) | 1–3 | प्रातःस्वनं → प्रातःसवनं |

The importer rejoins words broken across printed lines, restores spacing and applies the recorded readings. Advayataraka passage 1 retains the printed परमगुपदेशेन (p. 385) and वेदेत्युपनित् (p. 386). The page references use the numbers printed in the book. The public passage numbers follow the existing API order. [Page-by-page corrections](scripts/anthology_corrections.tsv)

### Transcription review of the other 105 works

The review covered 8,317 numbered passages. We rebuilt them from 140 pinned Wikisource revisions and compared short stretches of text with the searchable text of three printed collections. We inspected page images for suspect readings, including broken Devanagari conjuncts, Latin letters inside Sanskrit words and typesetting commands in the text. This was a targeted visual review. An unflagged passage can still contain a transcription error.

The correction table records 541 edits in 377 passages across 56 works. Each row gives the work, passage, original character offset, transcription, replacement, edition year and zero-based Internet Archive scan leaf. The ⏎ symbol represents a line break. To inspect a leaf, replace the number after `/page/n` in the corresponding edition link. The printed editions serve as witnesses where the online transcription does not identify its exact printing. [Correction table](scripts/passage_corrections.tsv) · [1925 Nirnaya Sagar scan](https://archive.org/details/Ishadi108Upanishads1925INirnaySagarPress/page/n172/mode/1up) · [1948 Nirnaya Sagar scan](https://archive.org/details/120UpanishadSan/page/n231/mode/1up) · [J. L. Shastri’s 1980 collection](https://archive.org/details/rijv-upanishat-sangrahah-containing-188-upanishads-edit/page/n897/mode/1up)

In Brihajjabala 152 the scan restores the missing letters in **दिवीव चक्षुराततम्**. In Rudraksha Jabala 38 the published reading **दर्शनाच्छान्तिजनकं** follows the first printed footnote. For repeated Atharvaveda invocations, leaf 35 supplies the nasal sign **ꣳ** where some works abbreviate the prayer. [Brihajjabala scan](https://archive.org/details/120UpanishadSan/page/n231/mode/1up) · [Rudraksha Jabala footnote](https://archive.org/details/120UpanishadSan/page/n582/mode/1up) · [Invocation](https://archive.org/details/120UpanishadSan/page/n35/mode/1up)

The table also records repairs to electronic markup. Brackets preserve the supplied alternatives in Tripura and Savitri. Brihadaranyaka 206’s malformed electronic note is transcribed in the table. Maitrayani 78 and Krishna 39 retain the longer wording of their pinned transcriptions. The cited print reads a shorter phrase in each case, so only the evident encoding error was corrected. [Maitrayani scan](https://archive.org/details/120UpanishadSan/page/n201/mode/1up) · [Krishna comparison](https://archive.org/details/rijv-upanishat-sangrahah-containing-188-upanishads-edit/page/n897/mode/1up)

| No. | Upanishad | Veda | API records | Wikisource revisions |
| ---: | --- | --- | ---: | --- |
| 10 | [Brihadaranyaka](texts/brihadaranyaka.json) | Shukla Yajurveda | 442 | [308886](https://sa.wikisource.org/w/index.php?oldid=308886), [308061](https://sa.wikisource.org/w/index.php?oldid=308061), [311982](https://sa.wikisource.org/w/index.php?oldid=311982), [324841](https://sa.wikisource.org/w/index.php?oldid=324841), [324627](https://sa.wikisource.org/w/index.php?oldid=324627), [300812](https://sa.wikisource.org/w/index.php?oldid=300812) |
| 11 | [Brahma](texts/brahma.json) | Krishna Yajurveda | 6 | [328449](https://sa.wikisource.org/w/index.php?oldid=328449) |
| 12 | [Kaivalya](texts/kaivalya.json) | Krishna Yajurveda | 31 | [407195](https://sa.wikisource.org/w/index.php?oldid=407195) |
| 13 | [Jabala](texts/jabala.json) | Shukla Yajurveda | 15 | [100821](https://sa.wikisource.org/w/index.php?oldid=100821) |
| 14 | [Shvetashvatara](texts/shvetashvatara.json) | Krishna Yajurveda | 113 | [95888](https://sa.wikisource.org/w/index.php?oldid=95888), [41460](https://sa.wikisource.org/w/index.php?oldid=41460), [145853](https://sa.wikisource.org/w/index.php?oldid=145853), [41458](https://sa.wikisource.org/w/index.php?oldid=41458), [41457](https://sa.wikisource.org/w/index.php?oldid=41457), [41456](https://sa.wikisource.org/w/index.php?oldid=41456) |
| 15 | [Hamsa](texts/hamsa.json) | Shukla Yajurveda | 24 | [409755](https://sa.wikisource.org/w/index.php?oldid=409755) |
| 16 | [Aruneya](texts/aruneya.json) | Samaveda | 8 | [37759](https://sa.wikisource.org/w/index.php?oldid=37759) |
| 17 | [Garbha](texts/garbha.json) | Krishna Yajurveda | 9 | [37849](https://sa.wikisource.org/w/index.php?oldid=37849) |
| 18 | [Narayana](texts/narayana.json) | Krishna Yajurveda | 6 | [142388](https://sa.wikisource.org/w/index.php?oldid=142388) |
| 19 | [Paramahamsa](texts/paramahamsa.json) | Shukla Yajurveda | 7 | [37944](https://sa.wikisource.org/w/index.php?oldid=37944) |
| 20 | [Amritabindu](texts/amritabindu.json) | Krishna Yajurveda | 24 | [408674](https://sa.wikisource.org/w/index.php?oldid=408674) |
| 21 | [Amritanada](texts/amritanada.json) | Krishna Yajurveda | 42 | [230001](https://sa.wikisource.org/w/index.php?oldid=230001) |
| 22 | [Atharvashiras](texts/atharvashiras.json) | Atharvaveda | 43 | [328213](https://sa.wikisource.org/w/index.php?oldid=328213) |
| 23 | [Atharvashikha](texts/atharvashikha.json) | Atharvaveda | 5 | [230009](https://sa.wikisource.org/w/index.php?oldid=230009) |
| 24 | [Maitrayani](texts/maitrayani.json) | Samaveda | 104 | [58143](https://sa.wikisource.org/w/index.php?oldid=58143) |
| 25 | [Kaushitaki Brahmana](texts/kaushitaki-brahmana.json) | Samaveda | 57 | [155878](https://sa.wikisource.org/w/index.php?oldid=155878) |
| 26 | [Brihajjabala](texts/brihajjabala.json) | Atharvaveda | 155 | [321619](https://sa.wikisource.org/w/index.php?oldid=321619) |
| 27 | [Nrisimha Tapani](texts/nrisimha-tapani.json) | Atharvaveda | 125 | [369108](https://sa.wikisource.org/w/index.php?oldid=369108), [369115](https://sa.wikisource.org/w/index.php?oldid=369115) |
| 28 | [Kalagnirudra](texts/kalagnirudra.json) | Krishna Yajurveda | 13 | [58155](https://sa.wikisource.org/w/index.php?oldid=58155) |
| 29 | [Maitreyi](texts/maitreyi.json) | Samaveda | 80 | [65653](https://sa.wikisource.org/w/index.php?oldid=65653) |
| 30 | [Subala](texts/subala.json) | Shukla Yajurveda | 86 | [334288](https://sa.wikisource.org/w/index.php?oldid=334288) |
| 31 | [Kshurika](texts/kshurika.json) | Krishna Yajurveda | 28 | [58161](https://sa.wikisource.org/w/index.php?oldid=58161) |
| 32 | [Mantrika](texts/mantrika.json) | Shukla Yajurveda | 22 | [58163](https://sa.wikisource.org/w/index.php?oldid=58163) |
| 33 | [Sarvasara](texts/sarvasara.json) | Krishna Yajurveda | 24 | [58165](https://sa.wikisource.org/w/index.php?oldid=58165) |
| 34 | [Niralamba](texts/niralamba.json) | Shukla Yajurveda | 44 | [58167](https://sa.wikisource.org/w/index.php?oldid=58167) |
| 35 | [Shuka Rahasya](texts/shuka-rahasya.json) | Krishna Yajurveda | 60 | [58169](https://sa.wikisource.org/w/index.php?oldid=58169) |
| 36 | [Vajrasuchika](texts/vajrasuchika.json) | Samaveda | 13 | [398307](https://sa.wikisource.org/w/index.php?oldid=398307) |
| 37 | [Tejobindu](texts/tejobindu.json) | Krishna Yajurveda | 479 | [418579](https://sa.wikisource.org/w/index.php?oldid=418579) |
| 38 | [Nadabindu](texts/nadabindu.json) | Rigveda | 59 | [58178](https://sa.wikisource.org/w/index.php?oldid=58178) |
| 39 | [Dhyanabindu](texts/dhyanabindu.json) | Krishna Yajurveda | 121 | [330628](https://sa.wikisource.org/w/index.php?oldid=330628) |
| 40 | [Brahmavidya](texts/brahmavidya.json) | Krishna Yajurveda | 112 | [58182](https://sa.wikisource.org/w/index.php?oldid=58182) |
| 41 | [Yogatattva](texts/yogatattva.json) | Krishna Yajurveda | 147 | [404678](https://sa.wikisource.org/w/index.php?oldid=404678) |
| 42 | [Atmabodha](texts/atmabodha.json) | Samaveda | 44 | [230213](https://sa.wikisource.org/w/index.php?oldid=230213) |
| 43 | [Narada Parivrajaka](texts/narada-parivrajaka.json) | Atharvaveda | 246 | [316012](https://sa.wikisource.org/w/index.php?oldid=316012) |
| 44 | [Trishikhi Brahmana](texts/trishikhi-brahmana.json) | Shukla Yajurveda | 180 | [404681](https://sa.wikisource.org/w/index.php?oldid=404681) |
| 45 | [Sita](texts/sita.json) | Atharvaveda | 39 | [58190](https://sa.wikisource.org/w/index.php?oldid=58190) |
| 46 | [Yoga Chudamani](texts/yoga-chudamani.json) | Samaveda | 124 | [404679](https://sa.wikisource.org/w/index.php?oldid=404679) |
| 47 | [Nirvana](texts/nirvana.json) | Rigveda | 11 | [58194](https://sa.wikisource.org/w/index.php?oldid=58194) |
| 48 | [Mandala Brahmana](texts/mandala-brahmana.json) | Shukla Yajurveda | 97 | [415193](https://sa.wikisource.org/w/index.php?oldid=415193) |
| 49 | [Dakshinamurti](texts/dakshinamurti.json) | Krishna Yajurveda | 36 | [58198](https://sa.wikisource.org/w/index.php?oldid=58198) |
| 50 | [Sharabha](texts/sharabha.json) | Atharvaveda | 37 | [400744](https://sa.wikisource.org/w/index.php?oldid=400744) |
| 51 | [Skanda](texts/skanda.json) | Krishna Yajurveda | 19 | [100461](https://sa.wikisource.org/w/index.php?oldid=100461) |
| 52 | [Tripadvibhuti Mahanarayana](texts/tripadvibhuti-mahanarayana.json) | Atharvaveda | 18 | [207959](https://sa.wikisource.org/w/index.php?oldid=207959) |
| 53 | [Advayataraka](texts/advayataraka.json) | Shukla Yajurveda | 2 | [200639](https://sa.wikisource.org/w/index.php?oldid=200639) |
| 54 | [Rama Rahasya](texts/rama-rahasya.json) | Atharvaveda | 156 | [408336](https://sa.wikisource.org/w/index.php?oldid=408336) |
| 55 | [Rama Tapani](texts/rama-tapani.json) | Atharvaveda | 247 | [409976](https://sa.wikisource.org/w/index.php?oldid=409976) |
| 56 | [Vasudeva](texts/vasudeva.json) | Samaveda | 3 | [161291](https://sa.wikisource.org/w/index.php?oldid=161291) |
| 57 | [Mudgala](texts/mudgala.json) | Samaveda | 38 | [100468](https://sa.wikisource.org/w/index.php?oldid=100468) |
| 58 | [Shandilya](texts/shandilya.json) | Atharvaveda | 83 | [415393](https://sa.wikisource.org/w/index.php?oldid=415393) |
| 59 | [Paingala](texts/paingala.json) | Shukla Yajurveda | 32 | [242174](https://sa.wikisource.org/w/index.php?oldid=242174) |
| 60 | [Bhikshuka](texts/bhikshuka.json) | Shukla Yajurveda | 1 | [100471](https://sa.wikisource.org/w/index.php?oldid=100471) |
| 61 | [Maha](texts/maha.json) | Samaveda | 548 | [103864](https://sa.wikisource.org/w/index.php?oldid=103864) |
| 62 | [Shariraka](texts/shariraka.json) | Krishna Yajurveda | 13 | [100477](https://sa.wikisource.org/w/index.php?oldid=100477) |
| 63 | [Yoga Shikha](texts/yoga-shikha.json) | Krishna Yajurveda | 396 | [404675](https://sa.wikisource.org/w/index.php?oldid=404675) |
| 64 | [Turiyatita Avadhuta](texts/turiyatita-avadhuta.json) | Shukla Yajurveda | 3 | [100479](https://sa.wikisource.org/w/index.php?oldid=100479) |
| 65 | [Sannyasa](texts/sannyasa.json) | Samaveda | 111 | [403273](https://sa.wikisource.org/w/index.php?oldid=403273) |
| 66 | [Paramahamsa Parivrajaka](texts/paramahamsa-parivrajaka.json) | Atharvaveda | 1 | [100826](https://sa.wikisource.org/w/index.php?oldid=100826) |
| 67 | [Akshamalika](texts/akshamalika.json) | Rigveda | 4 | [100747](https://sa.wikisource.org/w/index.php?oldid=100747) |
| 68 | [Avyakta](texts/avyakta.json) | Samaveda | 8 | [100748](https://sa.wikisource.org/w/index.php?oldid=100748) |
| 69 | [Ekakshara](texts/ekakshara.json) | Krishna Yajurveda | 15 | [400462](https://sa.wikisource.org/w/index.php?oldid=400462) |
| 70 | [Annapurna](texts/annapurna.json) | Atharvaveda | 347 | [399924](https://sa.wikisource.org/w/index.php?oldid=399924) |
| 71 | [Surya](texts/surya.json) | Samaveda | 7 | [100751](https://sa.wikisource.org/w/index.php?oldid=100751) |
| 72 | [Akshi](texts/akshi.json) | Krishna Yajurveda | 52 | [100752](https://sa.wikisource.org/w/index.php?oldid=100752) |
| 73 | [Adhyatma](texts/adhyatma.json) | Shukla Yajurveda | 74 | [334287](https://sa.wikisource.org/w/index.php?oldid=334287) |
| 74 | [Kundika](texts/kundika.json) | Samaveda | 34 | [100754](https://sa.wikisource.org/w/index.php?oldid=100754) |
| 75 | [Savitri](texts/savitri.json) | Samaveda | 22 | [418204](https://sa.wikisource.org/w/index.php?oldid=418204) |
| 76 | [Atma](texts/atma.json) | Samaveda | 33 | [100756](https://sa.wikisource.org/w/index.php?oldid=100756) |
| 77 | [Pashupatabrahma](texts/pashupatabrahma.json) | Atharvaveda | 51 | [140502](https://sa.wikisource.org/w/index.php?oldid=140502) |
| 78 | [Parabrahma](texts/parabrahma.json) | Atharvaveda | 18 | [100758](https://sa.wikisource.org/w/index.php?oldid=100758) |
| 79 | [Avadhuta](texts/avadhuta.json) | Krishna Yajurveda | 36 | [100759](https://sa.wikisource.org/w/index.php?oldid=100759) |
| 80 | [Tripura Tapini](texts/tripura-tapini.json) | Atharvaveda | 32 | [267045](https://sa.wikisource.org/w/index.php?oldid=267045) |
| 81 | [Devi](texts/devi.json) | Atharvaveda | 36 | [100761](https://sa.wikisource.org/w/index.php?oldid=100761) |
| 82 | [Tripura](texts/tripura.json) | Rigveda | 19 | [330035](https://sa.wikisource.org/w/index.php?oldid=330035) |
| 83 | [Katharudra](texts/katharudra.json) | Krishna Yajurveda | 49 | [100763](https://sa.wikisource.org/w/index.php?oldid=100763) |
| 84 | [Bhavana](texts/bhavana.json) | Atharvaveda | 39 | [413300](https://sa.wikisource.org/w/index.php?oldid=413300) |
| 85 | [Rudra Hridaya](texts/rudra-hridaya.json) | Krishna Yajurveda | 54 | [100765](https://sa.wikisource.org/w/index.php?oldid=100765) |
| 86 | [Yoga Kundalini](texts/yoga-kundalini.json) | Krishna Yajurveda | 177 | [404680](https://sa.wikisource.org/w/index.php?oldid=404680) |
| 87 | [Bhasma Jabala](texts/bhasma-jabala.json) | Atharvaveda | 5 | [100767](https://sa.wikisource.org/w/index.php?oldid=100767) |
| 88 | [Rudraksha Jabala](texts/rudraksha-jabala.json) | Samaveda | 47 | [100768](https://sa.wikisource.org/w/index.php?oldid=100768) |
| 89 | [Ganapati](texts/ganapati.json) | Atharvaveda | 20 | [100769](https://sa.wikisource.org/w/index.php?oldid=100769) |
| 90 | [Darshana](texts/darshana.json) | Samaveda | 243 | [398071](https://sa.wikisource.org/w/index.php?oldid=398071), [398052](https://sa.wikisource.org/w/index.php?oldid=398052), [398054](https://sa.wikisource.org/w/index.php?oldid=398054), [398070](https://sa.wikisource.org/w/index.php?oldid=398070), [398058](https://sa.wikisource.org/w/index.php?oldid=398058), [398060](https://sa.wikisource.org/w/index.php?oldid=398060), [398062](https://sa.wikisource.org/w/index.php?oldid=398062), [398064](https://sa.wikisource.org/w/index.php?oldid=398064), [398066](https://sa.wikisource.org/w/index.php?oldid=398066), [398068](https://sa.wikisource.org/w/index.php?oldid=398068) |
| 91 | [Tarasara](texts/tarasara.json) | Shukla Yajurveda | 19 | [100770](https://sa.wikisource.org/w/index.php?oldid=100770) |
| 92 | [Mahavakya](texts/mahavakya.json) | Atharvaveda | 3 | [100771](https://sa.wikisource.org/w/index.php?oldid=100771) |
| 93 | [Panchabrahma](texts/panchabrahma.json) | Krishna Yajurveda | 42 | [100772](https://sa.wikisource.org/w/index.php?oldid=100772) |
| 94 | [Pranagnihotra](texts/pranagnihotra.json) | Krishna Yajurveda | 16 | [164412](https://sa.wikisource.org/w/index.php?oldid=164412) |
| 95 | [Gopala Tapani](texts/gopala-tapani.json) | Atharvaveda | 108 | [100774](https://sa.wikisource.org/w/index.php?oldid=100774) |
| 96 | [Krishna](texts/krishna.json) | Atharvaveda | 58 | [351795](https://sa.wikisource.org/w/index.php?oldid=351795) |
| 97 | [Yajnavalkya](texts/yajnavalkya.json) | Shukla Yajurveda | 36 | [230217](https://sa.wikisource.org/w/index.php?oldid=230217) |
| 98 | [Varaha](texts/varaha.json) | Krishna Yajurveda | 269 | [351123](https://sa.wikisource.org/w/index.php?oldid=351123) |
| 99 | [Shatyayaniya](texts/shatyayaniya.json) | Shukla Yajurveda | 45 | [100778](https://sa.wikisource.org/w/index.php?oldid=100778) |
| 100 | [Hayagriva](texts/hayagriva.json) | Atharvaveda | 17 | [100779](https://sa.wikisource.org/w/index.php?oldid=100779) |
| 101 | [Dattatreya](texts/dattatreya.json) | Atharvaveda | 1 | [37914](https://sa.wikisource.org/w/index.php?oldid=37914) |
| 102 | [Garuda](texts/garuda.json) | Atharvaveda | 37 | [100780](https://sa.wikisource.org/w/index.php?oldid=100780) |
| 103 | [Kali Santarana](texts/kali-santarana.json) | Krishna Yajurveda | 10 | [348185](https://sa.wikisource.org/w/index.php?oldid=348185) |
| 104 | [Jabali](texts/jabali.json) | Samaveda | 3 | [142397](https://sa.wikisource.org/w/index.php?oldid=142397) |
| 105 | [Saubhagyalakshmi](texts/saubhagyalakshmi.json) | Rigveda | 32 | [362783](https://sa.wikisource.org/w/index.php?oldid=362783) |
| 106 | [Sarasvati Rahasya](texts/sarasvati-rahasya.json) | Krishna Yajurveda | 57 | [403764](https://sa.wikisource.org/w/index.php?oldid=403764) |
| 107 | [Bahvricha](texts/bahvricha.json) | Rigveda | 11 | [100784](https://sa.wikisource.org/w/index.php?oldid=100784) |
| 108 | [Muktika](texts/muktika.json) | Shukla Yajurveda | 142 | [333651](https://sa.wikisource.org/w/index.php?oldid=333651) |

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

The Isha transcription is credited to the Sanskrit Wikisource contributors and is redistributed under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). The source is [ईशोपनिषत्, revision 37761](https://sa.wikisource.org/w/index.php?oldid=37761). The JSON splits the transcription into individual mantras and separates the two invocations. The Shukla Yajurveda affiliation follows the [Wikisource catalogue](https://sa.wikisource.org/wiki/उपनिषदः).

The Kena transcription uses [केनोपनिषद्, revision 407400](https://sa.wikisource.org/w/index.php?oldid=407400) by Sanskrit Wikisource contributors, licensed under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). The Samaveda affiliation follows the [Wikisource catalogue](https://sa.wikisource.org/wiki/उपनिषदः). The JSON retains the source's spellings, punctuation and local numbering. The opening and closing invocations are transcribed separately. Line-edge spaces, section colophons and the editorial footnote in 4.4 are excluded from the mantra text.

The Katha transcription is credited to Sanskrit Wikisource contributors under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). The six pinned revisions above supply the text. For the first valli, revision 41260 preserves all 29 printed verse numbers. The JSON retains Sanskrit link labels and the numbered peace invocation and omits the first verse's commentary and the section colophons. The [work index](https://sa.wikisource.org/w/index.php?oldid=41373) identifies the two adhyayas and the [catalogue](https://sa.wikisource.org/wiki/उपनिषदः) gives the Krishna Yajurveda affiliation.

The Prashna text follows the Sanskrit Wikisource contributors’ transcription in [प्रश्न उपनिषद्, revision 400463](https://sa.wikisource.org/w/index.php?oldid=400463), licensed under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). The [catalogue](https://sa.wikisource.org/w/index.php?oldid=418102) gives its Atharvaveda affiliation. The JSON incorporates the [documented scan corrections](scripts/passage_corrections.tsv), trims line-edge whitespace, separates both invocations and uses the six Sanskrit colophons to identify question boundaries. The paragraph between 3.3 and 3.5 has no printed number. The API assigns it [record 33](https://vedicscriptures.github.io/upanishads/prashna/33/) and local number 4, corroborated by [प्रश्नोपनिषद्भाष्यम्, revision 119150](https://sa.wikisource.org/w/index.php?oldid=119150). Its text retains the original ending.

The Mundaka transcription is by Sanskrit Wikisource contributors and is licensed under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). The text follows [मुण्डकोपनिषद्, revision 415828](https://sa.wikisource.org/w/index.php?oldid=415828). Its closing formula identifies the Atharvaveda affiliation. The JSON keeps the printed three-part numbers, spelling and punctuation, trims line-edge whitespace and separates the surrounding invocations and final colophon. Both stanzas printed under 2.2.7 appear together in [record 39](https://vedicscriptures.github.io/upanishads/mundaka/39/). The opening invocation includes its salutation, and the closing invocation follows the abbreviated form in this edition.

The Mandukya transcription is by Sanskrit Wikisource contributors and is licensed under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). The [source page, माण्डुक्योपनिषत्, revision 414993](https://sa.wikisource.org/w/index.php?oldid=414993), spells the title माण्डूक्योपनिषत् in the text. The [Wikisource catalogue](https://sa.wikisource.org/w/index.php?oldid=418102) identifies the Atharvaveda affiliation. The JSON retains the Sanskrit, line breaks and printed numbers, including the salutation at the start of mantra 1. The unnumbered opening invocation and closing colophon are stored separately.

The Taittiriya text follows the three Sanskrit Wikisource revisions listed above, credited to Sanskrit Wikisource contributors under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). The [work index](https://sa.wikisource.org/w/index.php?oldid=41423) orders the vallis, and the [catalogue](https://sa.wikisource.org/w/index.php?oldid=418102) identifies the Krishna Yajurveda affiliation. These revisions present the Sanskrit text before later commentary additions. The JSON uses the anuvaka headings as boundaries, keeps the printed subdivisions, removes wiki formatting and trims line-edge whitespace. The first valli repeats its opening prayer as anuvaka 1. Both occurrences are retained. The second valli’s opening invocation, the final prayer and the colophon are stored separately from the numbered records.

The Aitareya transcription follows [ऐतरेयोपनिषद्, revision 230282](https://sa.wikisource.org/w/index.php?oldid=230282) by Sanskrit Wikisource contributors, licensed under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). The [Wikisource catalogue](https://sa.wikisource.org/w/index.php?oldid=418102) identifies its Rigveda affiliation. The JSON preserves Sanskrit wording, punctuation and printed numbers, separates the opening invocation and final colophon, trims outer paragraph whitespace and omits navigation and further-reading links. Continuous and chapter-local numbers are supplied alongside the source’s khanda-local numbers in chapter 1.

The Chandogya transcription is by Sanskrit Wikisource contributors, licensed under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). The [work index, revision 226101](https://sa.wikisource.org/w/index.php?oldid=226101), lists all eight chapters. The [chapter table](#chandogya-upanishad) links each exact revision. Its Samaveda affiliation follows the [Wikisource catalogue](https://sa.wikisource.org/w/index.php?oldid=418102). The import splits passages at printed numbers, including adjacent passages on the same line. It preserves Sanskrit link labels and punctuation, separates the surrounding prayers and colophon, trims outer whitespace and omits editorial notes, navigation and media.

Catalogue positions 10–108 use the pinned editions in the [table above](#editions-for-catalogue-positions-10108). Run `python3 scripts/import_muktika.py` to reproduce all 99 works.

For positions 1–9, run the import script for the corresponding edition with Python 3.9 or later, for example `python3 scripts/import_chandogya.py`. The other scripts are `scripts/import_isha.py`, `scripts/import_kena.py`, `scripts/import_katha.py`, `scripts/import_prashna.py`, `scripts/import_mundaka.py`, `scripts/import_mandukya.py`, `scripts/import_taittiriya.py` and `scripts/import_aitareya.py`. Website builds read the checked-in JSON.

## Regenerating IAST

The `iast` field gives the Roman reading of each numbered Sanskrit passage. After importing Sanskrit, run `python scripts/update_iast.py ../upanishads` from a sibling website checkout with `indic-transliteration==2.3.110` installed. Add `--check` to verify every field against its source. [Generator and conventions](https://github.com/vedicscriptures/vedicscriptures.github.io#languages-and-translation-editions)
