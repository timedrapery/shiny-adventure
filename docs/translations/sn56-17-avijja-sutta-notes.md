# SN 56.17 Translation Notes

This document records the source and editorial decisions for
[SN 56.17: Avijjā Sutta](sn56-17-avijja-sutta.md).

## Source Base

- First draft made from: SuttaCentral Bilara Mahāsaṅgīti root text, segment IDs
  `sn56.17:1.1`–`sn56.17:2.2`, stored locally in
  `.bilara-cache/sn56.17_root-pli-ms.json`.
- Cross-check: Bhikkhu Sujato's published English segmentation in
  SuttaCentral's Bilara data was used to confirm the discourse boundary and
  the scope of the closing abbreviation. Its wording does not govern this
  edition.
- Source check, 2026-12-25: the Pali text of SN 56.17 in the Chaṭṭha Saṅgāyana
  edition (VRI, Saṃyuttanikāya, Mahāvaggapāḷi), read through
  `scripts/vri_source.py`. 54 Pali words.
- The source has 53 Pali words after collection and chapter headings are
  excluded.
- The title `Avijjāsutta` means "The Discourse on Ignorance."

## Governing Decisions

- **`avijjā` remains `ignorance`.** The opening question names the term and asks
  for its practical meaning. The answer prevents `ignorance` from being heard as
  a general lack of facts: here it is specifically a failure to understand
  dissatisfaction and the other three truths.
- **`aññāṇa` is expressed as `not seeing`.** The source repeats the noun four
  times. A mechanical `non-knowledge regarding ...` would hide the definition
  inside abstract English. One ordinary verb carries the same four-part scope
  more clearly, and `seeing` keeps avijjā an active failure to see clearly
  rather than a lack of information (editorial ruling, 2026-11-10; previously
  `not understanding`).
- **The four truth labels are rendered as a connected sentence.** `dukkha` is
  `dissatisfaction`; `dukkhasamudaya` becomes `where it comes from`;
  `dukkhanirodha` becomes `when it ends` in the definition and `the end of
  dissatisfaction` in the list of four (editorial ruling, 2026-11-10). The third
  truth is nirodha, the end of dissatisfaction, and its three turnings are: this
  is the end of dissatisfaction; it is to be personally experienced
  (`sacchikātabba`), that is, known directly when it ends; and it has been
  personally experienced (`sacchikata`). `When it ends` keeps the definition
  pointed at that direct knowing. Wisdom is defined as the four truths turned
  three times, and the plain, direct wording keeps that in view where a longer
  formula would bury it; and `dukkhanirodhagāminī paṭipadā` is `how to end it`
  (editorial ruling, 2026-12-25). It is a plain restatement: the Pali says `the
  practice leading to the ending of dissatisfaction`, and elsewhere the fourth
  truth reads `the method of practice leading to the quenching of
  dissatisfaction` (see the `paṭipadā` record). Here the restatement uses `end`
  rather than the house `quench`. The practice is something done again and
  again, joyfully and with ease; it is not a journey to a distant place or a
  special attainment.
- **`avijjāgato` is `caught in ignorance`.** The literal image is someone who
  has gone into or arrived at ignorance. `Caught in it` makes the condition
  audible without turning the person into an `ignoramus`, a needlessly
  contemptuous English label.
- **`yogo karaṇīyo` is translated as a complete idiom.** Here `yoga` does not
  name the bondage image governed in the yoke family. The phrase prescribes
  application: `apply yourself to seeing`, matching `not seeing` in the
  definition (editorial ruling, 2026-11-11). The `yoga` record now states this
  context explicitly so future translations do not import `yoke` into an effort
  instruction.

## Abbreviation Handling

Segment `sn56.17:2.1` gives the first practice line, marks an abbreviation with
`pe`, and then gives the fourth. The omitted middle follows the four-item order
stated immediately before it. This edition therefore prints:

1. this is dissatisfaction;
2. this is where dissatisfaction comes from;
3. this is the end of dissatisfaction; and
4. this is how to end it.

The expansion adds no new teaching. It restores the two middle members that
the transmission expects a reciter to supply.

## Reader Placement

SN 56.17 follows SN 56.11 at the beginning of Stage 2. The first teaching
introduces the four truths; this short dialogue immediately explains why not
understanding those four is called ignorance. Its question-and-answer form
makes it a useful bridge before the path is defined factor by factor in SN
45.8.

## Wording Revision: 2026-12-25

- `dukkhanirodhagāminī paṭipadā` is `how to end it`, in place of `how to end it
  again`. The Pali has no word for `again`. This text keeps its plain
  restatement; elsewhere the fourth truth is `the method of practice leading to
  the quenching of dissatisfaction`. See the [`paṭipadā`
  record](../../terms/major/patipada.json).

## Source Check: 2026-12-25

- Every sentence was compared with the Chaṭṭha Saṅgāyana text. Nothing is
  missing, and only the lines the Pali marks with `…pe…` are written out. The
  wording did not change.
- `When it ends` and `how to end it` are still freer than the Pali, for the
  reasons given in Governing Decisions.

## Readability Review

- Standard: `plain-english-v1`
- Status: `provisional`
- Source-fidelity review: pending. A sign-off dated 2026-08-25 could not be tied
  to the published body and no longer counts; see
  `reviews/newcomer-review-ledger.json`.
- Automated governance review: complete; all 513 tests and the full repository
  suite passed on 2026-08-25.
- Human read-aloud usability review: pending. The 2026-11-10 read was for the
  body that said `how to end it again`; the 2026-12-25 revision took out one
  word in two places, so the text needs a fresh read. See
  `reviews/newcomer-review-ledger.json`.
- Newcomer comprehension review: pending.

This surface remains provisional until the human reviews are recorded.
