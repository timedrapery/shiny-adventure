# MN 72 Translation Notes

This document is the companion rationale for
[MN 72: Aggivaccha Sutta](mn72-aggivaccha-sutta.md). The main translation is
the primary study surface; this file records debated translation choices,
source-audit calls, and edition notes that govern it.

## Source Base

- Primary source: the Pali text of MN 72 in the Chaṭṭha Saṅgāyana edition
  (VRI, Majjhimanikāya, Majjhimapaṇṇāsapāḷi), read through
  `scripts/vri_source.py`. 1,516 Pali words.
- The Pali abbreviates the danger in the second to tenth views with
  `…pe…`. The English writes each one out in full, so a reader sees the
  same verdict land on every view.
- The refuge is abbreviated with `…pe…` and filled in from MN 99, where a
  non-Buddhist addresses the Buddha as `Master Gotama`.
- `Aggivacchasuttaṃ niṭṭhitaṃ dutiyaṃ` is rendered `The second discourse
  is finished.`
- Control surfaces: MN 63 for the ten views and `Only this is true.
  Anything else is foolish.`; MN 2 for the six `diṭṭhigata` terms; MN 99 for
  the refuge; the `tathāgata`, `diṭṭhi`, `nibbāna`, `nibbuta`, `upādāna`,
  `rūpa`, `vedanā`, `saññā`, `saṅkhāra`, `viññāṇa`, `anusaya`, and `māna`
  records.

## Governing Decisions

- **The ten views follow MN 63 word for word.** `sassato loko` is `The
  world is eternal`, `taṃ jīvaṃ taṃ sarīraṃ` is `The soul and the body are
  the same`, and `hoti tathāgato paraṃ maraṇā` is `The Tathāgata exists
  after death`. `idameva saccaṃ moghamaññaṃ` is `Only this is true.
  Anything else is foolish.`
- **The danger list follows MN 2.** `diṭṭhigataṃ diṭṭhigahanaṃ
  diṭṭhikantāraṃ diṭṭhivisūkaṃ diṭṭhivipphanditaṃ diṭṭhisaṃyojanaṃ` is `a
  view-position, a view-thicket, a view-wilderness, a view-distortion, a
  view-wriggling, a fetter of views`. `sadukkhaṃ savighātaṃ saupāyāsaṃ
  sapariḷāhaṃ` is `full of dissatisfaction, vexation, distress, and fever`.
- **The disenchantment chain.** `na nibbidāya na virāgāya na nirodhāya na
  upasamāya na abhiññāya na sambodhāya na nibbānāya` is `does not lead to
  disenchantment, fading, quenching, calming, higher knowing, awakening, or
  nibbāna`, as elsewhere in the repository. `nibbāna` stays in Pali.
- **`diṭṭhigataṃ apanītaṃ` is `a view is something the Tathāgata has put
  away`.** The point is that the Tathāgata does not swap one view for
  another; he has seen the aggregates rise and vanish.
- **The aggregates** are `form`, `feeling`, `recognition`, `putting-together
  activities`, and `knowing`, in the formula `Such is form. Such is the
  arising of form. Such is the vanishing of form.`
- **`sabbamaññitānaṃ sabbamathitānaṃ
  sabbaahaṃkāramamaṃkāramānānusayānaṃ` is `all conceivings, all
  agitations, and all underlying tendencies to I-making, mine-making, and
  conceit`.** `anusaya` is `underlying tendency` and `māna` is `conceit`,
  per their records. `anupādā vimutto` is `released by not grasping`.
- **`upapajjati` is `reappears`,** and `na upeti` is `does not apply`. The
  four answers keep the same frame each time so the reader feels the
  tetralemma close.
- `aññāṇamāpādiṃ … sammohamāpādiṃ` is `I have fallen into not knowing, I
  have fallen into confusion`. `pasādamatta` is `the little confidence`.
- `gambhīro … duddaso duranubodho santo paṇīto atakkāvacaro nipuṇo
  paṇḍitavedanīyo` is `deep, hard to see, hard to understand, peaceful,
  sublime, beyond the reach of reasoning, subtle, to be known by the wise`.
- **The fire simile is literal.** `nibbāyati` and `nibbuta` are `goes out`
  and `has gone out`, because the image is an ordinary fire and the
  question is where it went. The `nibbuta` record's `cooled` stays the
  rendering when the word describes a person. `tiṇakaṭṭhupādāna` is `grass
  and wood as its fuel`: `fuel` is listed among the `upādāna` record's
  alternatives and is the plain sense here. The reader can still hear the
  echo with `grasping`, which the notes name but the page does not force.
- `anāhāro nibbuto tveva saṅkhyaṃ gacchati` is `it is reckoned as having
  gone out for lack of fuel`.
- **`rūpasaṅkhayavimutto` is `released from reckoning in terms of form`.**
  `saṅkhā` here picks up `saṅkhyaṃ gacchati`, `is reckoned`, from the fire
  simile, so the English keeps `reckoning` in both places.
- `pahīnaṃ ucchinnamūlaṃ tālāvatthukataṃ anabhāvaṃkataṃ āyatiṃ
  anuppādadhammaṃ` is `given up … cut off at the root, made like a palm
  stump, done away with, and unable to arise in the future`.
- `gambhīro appameyyo duppariyogāḷho – seyyathāpi mahāsamuddo` is `deep,
  measureless, hard to fathom, like the great ocean`.
- The sal tree: `aniccatā` is `because of impermanence`; `sākhāpalāsa`,
  `taco papaṭikā`, and `pheggu` are `branches and leaves`, `bark and outer
  layers`, and `sapwood`; `sāre patiṭṭhitaṃ` is `stands pure in its
  heartwood`.

## Practice Clarifications

- The Buddha does not refuse Vacchagotta's questions out of secrecy. Each
  view, held as `only this is true`, is a thicket that keeps the mind
  feverish and does not lead to release.
- The fire does not go anywhere when it goes out. Asking which direction it
  went is the mistake. In the same way, the released one is not described
  by the aggregates, so the questions about reappearing do not apply.

## Readability Review

- Standard: `plain-english-v1`
- Status: `provisional`
- Source check: drafted against the VRI text; every sentence is rendered,
  and the abbreviations are filled in as described above.
- Automated governance review: complete; the full repository suite passed on
  2026-12-20.
- Human read-aloud usability review: optional, not recorded.
- Newcomer comprehension review: optional, not recorded.

## Wave 18 Role

MN 72 is the eighth and last Wave 18 queue item. It pairs with MN 63, and it
joins reading set 1 after MN 63.
