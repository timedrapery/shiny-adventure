# AN 4.10 Translation Notes

This document is the companion rationale for
[AN 4.10: Yoga Sutta](an4-10-yoga-sutta.md). The main translation is the
primary study surface; this file records debated translation choices,
source-audit calls, and edition notes that govern it.

## Source Base

- Primary source: the Pali text of AN 4.10 in the Chaṭṭha Saṅgāyana edition
  (VRI, Aṅguttaranikāya, Catukkanipāta), read through
  `scripts/vri_source.py`. 434 Pali words.
- The Pali writes out every yoke and every unyoking; nothing is abbreviated.
- The chapter summary verse (`Tassuddānaṃ …`) after the discourse lists the
  chapter's ten titles. It is not part of AN 4.10 and is not rendered.
- `Dasamaṃ` is rendered `The tenth discourse is finished.`, as in AN 4.170.
- Control surfaces: MN 148 for `arising, vanishing, gratification, danger,
  and escape … as they have come to be`; MN 122 for `defiling, leading to
  renewed becoming, troubling, ripening in dissatisfaction, and leading to
  future birth, aging, and death`; MN 44 and MN 64 for `lies underneath`;
  the `yoga`, `kāmayoga`, `bhavayoga`, `diṭṭhiyoga`, `avijjāyoga`,
  `cattārome bhikkhave yogā`, `yogakkhema`, `avijjā`, `bhava`, `taṇhā`,
  `nandī`, `nissaraṇa`, `phassāyatana`, `kāma`, `anusaya`, and `akusala`
  records.

## Governing Decisions

- **`yoga` is `yoke`,** its record, and the four are `the sensual yoke`,
  `the yoke of becoming`, `the yoke of views`, and `the yoke of
  ignorance`, as their records already give them from SN 45.172. This
  surface is the first running text for those five records.
- **`visaṃyoga` is `unyoking`.** There is no record for it. `unyoking from
  the sensual yoke` keeps the yoke visible in every release, which is the
  sutta's own pattern.
- **`sānuseti` is `lies underneath`, and `sā nānuseti` `does not lie
  underneath`.** The verb is the one behind `anusaya`, `underlying
  tendency`, and MN 44 and MN 64 render it `lies underneath`. The sutta does
  not say the yoke is a passing feeling; it says the wanting sits latent.
- **The eight-term list.** `rāga`, `nandī`, `sneha`, `mucchā`, `pipāsā`,
  `pariḷāha`, `ajjhosāna`, and `taṇhā` are `passion`, `relishing`,
  `affection`, `infatuation`, `thirst`, `fever`, `holding on`, and
  `ignorant wanting`. The English uses one pattern for all three lists,
  `passion for sensualities … ignorant wanting for sensualities`, so the
  reader can see that only the object changes. `kāmarāga` keeps its record
  rendering, `sensual passion`, where it stands alone elsewhere.
- **`kāmā` is `sensualities`,** as in MN 64. `bhavā` is `kinds of
  becoming`, since the Pali is plural.
- `channaṃ phassāyatanānaṃ` is `the six contact fields`, the
  `phassāyatana` record. `avijjā aññāṇaṃ` is `ignorance, not knowing`.
- **`samudayañca atthaṅgamañca assādañca ādīnavañca nissaraṇañca
  yathābhūtaṃ nappajānāti` is `does not understand the arising, vanishing,
  gratification, danger, and escape … as they have come to be`,** following
  MN 148 and SN 22.26.
- `pāpakehi akusalehi dhammehi` is `harmful, unwholesome qualities`.
  `saṃkilesikehi ponobhavikehi sadarehi dukkhavipākehi āyatiṃ
  jātijarāmaraṇikehi` follows MN 122.
- **`ayogakkhemī` is `not secure from the yoke`, and `yogakkhemī` `secure
  from the yoke`,** after the `yogakkhema` record. The pun is the point: a
  person bound by the four yokes cannot be secure from the yoke.
- The verses: `purakkhatā` is `led on`; `jātimaraṇagāmino` is `heading for
  birth and death`; `pariññāya` is `fully understand`, the `pariññā`
  record; `virājayaṃ` is `let … fade away`; `yogātigā munī` is `sages gone
  beyond the yokes`.

## Practice Clarifications

- Each yoke has the same cause: not seeing how its object arises and
  passes, what it offers, what it costs, and how to get out. The release is
  the same seeing.
- The fourth yoke is different in kind. It is not a wanting but a not
  knowing about the six senses, and it holds the other three in place.

## Readability Review

- Standard: `plain-english-v1`
- Status: `provisional`
- Source check: drafted against the VRI text; every sentence is rendered.
- Automated governance review: complete; the full repository suite passed on
  2026-12-20.
- Human read-aloud usability review: optional, not recorded.
- Newcomer comprehension review: optional, not recorded.

## Wave 19 Role

AN 4.10 is the second Wave 19 queue item and its first text. It anchors the
five `yoga` records, which cited only the SN 45.172 list, and it joins
reading set 5 after MN 64.
