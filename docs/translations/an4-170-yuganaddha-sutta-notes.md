# AN 4.170 Translation Notes

These notes record the source base, house decisions, source-audit calls, and
readability status that govern the
[AN 4.170 translation](an4-170-yuganaddha-sutta.md).

## Source Base

- Primary source: the Pali text of AN 4.170 in the Chaṭṭha Saṅgāyana edition
  (VRI, Aṅguttaranikāya, Catukkanipāta), read through
  `scripts/vri_source.py`. 211 Pali words.
- The discourse ends with the marker `Dasamaṁ`, rendered `The tenth
  discourse is finished.` The chapter's summary verse (`uddāna`) that follows
  it in the VRI text is collection apparatus and is not translated.
- The speaker is Ānanda, not the Buddha. The opening follows MN 9, where
  Sāriputta addresses the bhikkhus the same way (`Friends, bhikkhus.` /
  `Friend`).
- Control surfaces: AN 5.57 for the path formula; MN 20 for the four verbs
  of the settling heart; MN 43 for `samatha` and `vipassanā`; AN 4.41 for
  `bhāvanā` and `samādhi`.

## Governing Decisions

- **`samatha` is `tranquility` and `vipassanā` is `insight`**, their records'
  defaults. This is the sutta the Wave 15 plan chose to test the two
  records. They read plainly in all four paths, and no change to either
  record is needed.
- `samathapubbaṅgamaṁ vipassanaṁ` is `insight preceded by tranquility`, and
  `vipassanāpubbaṅgamaṁ samathaṁ` `tranquility preceded by insight`.
- `samathavipassanaṁ yuganaddhaṁ` is `tranquility and insight yoked
  together`. `yuganaddha` is two animals under one yoke, pulling as a pair;
  `yoked together` keeps the image.
- `arahattappattiṁ byākaroti` is `declares ... that they have attained
  arahantship`, with `arahatta` as its record's `arahantship`.
  `bhikkhunī` stays in Pali, its record.
- `maggo sañjāyati` is `the path is born`, and `āsevati bhāveti
  bahulīkaroti` is `pursue ... develop ... keep developing`, both following
  AN 5.57.
- `saṁyojanāni pahīyanti, anusayā byantīhonti` is `the fetters are
  abandoned and the underlying tendencies are ended`, following AN 5.57.
  AN 5.57 has `abandoned entirely` because its Pali adds `sabbaso`; this
  sutta does not.
- **The fourth path.** `dhammuddhaccaviggahitaṁ mānasaṁ` is `a bhikkhu's
  mind is gripped by restlessness about the Dhamma`. The commentary takes
  this restlessness to be excitement over experiences that arise in insight
  practice, such as light or joy, mistaken for the goal. The translation
  does not add that reading; the reader intro mentions it as one
  interpretation.
- `cittaṁ ajjhattameva santiṭṭhati sannisīdati ekodi hoti samādhiyati` is
  `their heart becomes still inwardly, settles down, becomes direct, and
  comes into unification of mind`, MN 20's wording. `mānasa` (the restless
  mind) is `mind`, and `citta` (the heart that settles) is `heart`, keeping
  the source's two words apart.

## Practice Clarifications

- The sutta does not rank the four paths. Any of them leads to the same end.
  Some people settle first and then see clearly; some see first and then
  settle; some do both together.
- The fourth path is for someone whose practice has been unsettled by its
  own experiences. The remedy is not more effort but a time when the heart
  settles by itself.

## Wording Revision: 2026-12-20

- These changes apply the [December 2026 house term decisions](../house-term-decisions-2026-12.md).
- `samādhi` is `collectedness` (`right collectedness`, `born of collectedness`, `the collectedness awakening factor`), and `samāhita` is `collected`, in place of `unification of mind` and `unified`. The earlier wording notes above record the previous choice.

## Stock Wording: 2026-12-25

- One wording was chosen for each stock phrase and used in every text. Where an
  earlier decision in this file quotes a wording that is listed here as changed,
  this section replaces it.
- `becomes direct, and comes into collectedness` is now `becomes single, and
  comes into collectedness`.

## Readability Review

- Standard: `plain-english-v1`
- Status: `provisional`
- Source check: drafted against the VRI text; every sentence is rendered.
- Automated governance review: complete; the full repository suite passed on
  2026-12-18.
- Human read-aloud usability review: optional, not recorded.
- Newcomer comprehension review: optional, not recorded.

## Wave 15 Role

AN 4.170 is the sixth Wave 15 queue item. It tests the `samatha` and
`vipassanā` records in running text and follows AN 4.41 in reading set 3.
