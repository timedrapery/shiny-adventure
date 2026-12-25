# AN 4.5 Translation Notes

This document records the source and editorial decisions for
[AN 4.5: Anusota Sutta](an4-5-anusota-sutta.md).

## Source Base

- Primary source: SuttaCentral Bilara Mahāsaṅgīti root text, segment IDs
  `an4.5:1.1`–`an4.5:8.5`, stored in
  `.bilara-cache/an4.5_root-pli-ms.json`.
- Source check, 2026-12-25: the Pali text of AN 4.5 in the Chaṭṭha Saṅgāyana
  edition (VRI, Aṅguttaranikāya, Catukkanipātapāḷi), read through
  `scripts/vri_source.py`. 197 Pali words.
- Canonical reader source: <https://suttacentral.net/an4.5/pli/ms>.
- Comparison reference: Bhikkhu Sujato's published English translation in
  SuttaCentral's Bilara data.
- The source contains 196 Pali words.
- The title `Anusotasutta` means "The Discourse on Going With the Stream."

## Governing Decisions

- `anusotagāmī`, `paṭisotagāmī`, `ṭhitatto`, and `tiṇṇo pāraṅgato`
  organize the whole text as stages in a river crossing: going with the
  stream, going against it, standing firm, and having crossed over to the far
  shore. The translation keeps those images rather than replacing the last
  two with attainment labels.
- `kāme paṭisevati` is `indulges in sensual pleasures`. The object-side
  alternate is appropriate because the passage is about taking part in and
  enjoying sensual pleasures, not defining the whole domain of `kāma`.
- `pāpa kamma` is `harmful actions`. This makes the ethical consequence clear
  without importing sin-language.
- `brahmacariya` is `spiritual life`, referring to the complete life of
  practice rather than celibacy alone.
- The description of going upstream keeps the source's emotional force:
  `sahāpi dukkhena ... assumukhopi rudamāno` is `Even while suffering and
  distressed—weeping, with tears on their face.` The text does not claim that
  every stage of practice is comfortable.
- The third person is described rather than named as a `non-returner`:
  wearing away the five lower fetters, being spontaneously reborn, reaching
  final nibbāna there, and not returning from that world. The translation
  preserves the description and lets the newcomer note supply the map.
- `parinibbāyī` is `reach final nibbāna there`. Unlike the explicitly
  present-life verbal use in AN 3.69, this line describes final completion
  following another birth and therefore uses the governed final frame.
- `āsavānaṃ khayā` is `with the wearing away of the outflows`, keeping
  `khaya` distinct from quenching and `āsava` distinct from generic
  defilement.
- `cetovimutti` and `paññāvimutti` remain two audible members: `release of
  mind and release through discernment`. The pair is not collapsed into one
  vague reference to freedom.
- `sayaṃ abhiññā sacchikatvā` is stated plainly as `realizes for
  themselves`. It is direct realization, not an appeal to authority or an
  occult power.
- `upaṭṭhitassatī` is `keeps remembering established`, following the
  project's `sati` policy rather than returning to "mindfulness."
- The verse's `kilesāni ... pañca` refers back to the five lower fetters in
  the prose. It becomes `five stains`, the governed plain and image-bearing
  alternate for `kilesa`. The source deliberately changes families here; this
  note prevents that broader word from erasing the more specific fetter
  category.
- `samāhitindriyo` is `with their faculties unified`. This preserves the
  `samādhi` family's sense of collected accord rather than suggesting forced
  concentration.
- `lokantagū` is `gone to the world's end`. In the completed-crossing verse,
  this is the end of the experienced world as a field of bondage, not a
  geographic journey to an edge of the earth.

## Wording Revision: 2026-11-08

- By explicit editorial decision, this translation follows Dhammarato's
  teaching usage, recorded in the
  [talk transcripts profile](../dhammarato-talk-transcripts-profile.md).
- The participle `samāhita` and the verb `samādahati` follow it: `unified`
  and `unifying` in place of `composed` and `composing`.

## Wording Revision: 2026-12-20

- These changes apply the [December 2026 house term decisions](../house-term-decisions-2026-12.md).
- `samādhi` is `collectedness` (`right collectedness`, `born of collectedness`, `the collectedness awakening factor`), and `samāhita` is `collected`, in place of `unification of mind` and `unified`. The earlier wording notes above record the previous choice.
- `cetovimutti` now reads `release of heart` everywhere, in place of `release of mind` and `liberation of mind`; `vimutta` / `vimuccati` read `released`, in place of `freed`, `freedom`, or `liberation`; `cetaso ekodibhāva` now reads `singleness of heart`; and `citta` leaks that read `mind` now read `heart`. Earlier notes above keep the older wording as history.
- `brahmacariya` now reads `holy life`, in place of `spiritual life`: what is more holy than to see dissatisfaction and bring it to an end? `Celibate life` stays where the Pali means abstaining from sex. Earlier notes above keep the older wording as history.

## Source Check and Wording Revision: 2026-12-25

- Every sentence was compared with the Chaṭṭha Saṅgāyana text.
- `Diṭṭheva dhamme` is `in this very life`, and the release of heart uses the
  shared wording.
- `Dukkha` in the description of the person who goes against the stream is
  `pain`. It had been `suffering`.
- `Bhikkhus` is back wherever the Buddha says it.
- In the verses, `jātijarūpagāmi` is `go to birth and aging`. The other lines
  did not change.

## Readability Review

- Standard: `plain-english-v1`
- Status: `provisional`
- Source-fidelity check: made while drafting, against the cited segmented
  Pali. This was not an independent sign-off, and none is recorded in
  `reviews/newcomer-review-ledger.json`.
- Source check, 2026-12-25: complete; every sentence was compared with the VRI
  text, and the changes are listed in the section dated that day. This is not a
  source-fidelity sign-off, which is still pending.
- Automated governance review: complete; all 507 tests and the full repository
  suite passed on 2026-12-25.
- Human read-aloud usability review: pending.
- Newcomer comprehension review: pending.

This surface remains provisional until the human reviews are recorded.
