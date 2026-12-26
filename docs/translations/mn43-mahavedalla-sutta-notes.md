# MN 43 Translation Notes

This document is the companion rationale for
[MN 43: Mahāvedalla Sutta](mn43-mahavedalla-sutta.md). The main translation is
the primary study surface; this file records debated translation choices,
source-audit calls, and edition notes that govern it.

## Source Base

- First draft made from: the Pali text of MN 43 as segmented in SuttaCentral's
  Bilara data.
- Source check, 2026-12-25: the Pali text of MN 43 in the Chaṭṭha Saṅgāyana
  edition (VRI, Majjhimanikāya, Mūlapaṇṇāsapāḷi), read through
  `scripts/vri_source.py`. 1,516 Pali words.
- Control surface: the repository's current term policy, especially `paññā`,
  `viññāṇa`, `vedanā`, `saññā`, `manoviññāṇa`, `indriya`, `mano`,
  `cetovimutti`, `paññāvimutti`, `sammādiṭṭhi`, `yoniso-manasikāra`, `avijjā`,
  `taṇhā`, `bhava`, `kāmabhava`, `rūpabhava`, `arūpabhava`, `jhāna`,
  `vitakka`, `vicāra`, `pīti`, `sukha`, `ekaggatā`, `kāmacchanda`, `byāpāda`,
  `thīnamiddha`, `uddhaccakukkucca`, `vicikicchā`, `kāyasaṅkhāra`,
  `vacīsaṅkhāra`, `cittasaṅkhāra`, `saññāvedayitanirodha`, `suññatā`,
  `animitta`, `nimitta`, `dhātu`, `ākiñcaññāyatana`, `ākāsānañcāyatana`,
  `mettā`, `karuṇā`, `muditā`, `upekkhā`, `rāga`, `dosa`, `moha`, `āsava`,
  `abhiññā`, `pariññā`, `pahāna`, `samatha`, and `vipassanā`.
- Paired surface: [MN 44](mn44-culavedalla-sutta.md). The two Vedalla
  discourses share the threefold conditioner set and the attainment of
  cessation, and their wording is held in common on purpose.

## Governing Decisions

- The measureless release of mind is described with the house friendliness
  formula from AN 3.65. Its `appamāṇena` is `measureless`, so the formula and
  the name `measureless release of mind` share one English word.
- The catechism frame `'X X'ti vuccati. Kittāvatā nu kho ... vuccatī`ti?` is
  rendered `people say, 'X, X.' In what way is ... said to be X?` throughout.
  The doubling is kept because it is how the question is posed, not an
  accident of transmission.
- `duppañña` and `paññavā` are rendered `poor in discernment` and
  `discerning` rather than as noun phrases. The sutta defines them by what a
  person does or fails to do, and the verbal forms `nappajānāti` / `pajānāti`
  are the definition, so the English keeps the same verb visible.
- `paññā` is `discernment` and `viññāṇa` is `knowing`, per the headwords. This
  matters more here than on most surfaces: the discourse turns on the two
  being mixed together but distinguishable in function, so the two renderings
  must stay separable in English without being made to sound unrelated.
- `paññā bhāvetabbā, viññāṇaṁ pariññeyyaṁ` is rendered `discernment is to be
  developed, and knowing is to be fully understood`, keeping the governed
  `pariññā` default rather than softening it to `understood`.
- `vedanā` keeps `feeling` and the verb `vedeti` is rendered `it
  feels`. The three-term series is `satisfying`, `dissatisfying`, and
  `neither dissatisfying nor satisfying`, matching the governed `sukha` and
  `dukkha` defaults rather than importing `pleasant` and `painful`.
- Where the subject of the definition is the faculty rather than a person, the
  English uses `it` rather than `one`. `viññāṇa`, `vedanā`, and `saññā` are
  defined here by what they do, and a personal subject would import an agent
  the passage does not have. The register standard's warning about the
  generic `one` is honored by naming the thing, not by promoting it to a
  person.
- `manoviññāṇa` is `mind-knowing` and `mano` is `thinking mind`, per the
  headwords. The distinction carries weight at 21.6, where `mano` is what the
  five faculties resort to.
- `āyu` and `usmā` are rendered `vitality` and `warmth`, and `āyusaṅkhārā` is
  rendered `forces of vitality` (editorial ruling, 2026-12-16; it was
  `vitality conditioners`), rather than introducing `life-formations`. All
  three were ungoverned when this surface was drafted and were given records
  in the same pass; see Re-audit Calls.
- `saññāvedayitanirodha` keeps the governed `cessation of recognition and
  feeling`, matching MN 44.
- The threefold set at 25.2 and 25.3 is rendered `body conditioner`, `verbal
  conditioner`, and `mind conditioner`. The middle member previously rendered
  as `verbal process`; the record was harmonized with its two siblings in the
  same pass as this surface, so MN 43 and MN 44 now read alike.
- `cetovimutti` is `release of mind` and `paññāvimutti` is `release through
  discernment`, per the headwords. The four qualified releases are rendered
  `measureless release of mind`, `release of mind through nothingness`,
  `release of mind through emptiness`, and `signless release of mind`.
- `pariyāya` keeps the governed `mode of exposition`. It is the hinge of the
  final section, which turns entirely on there being two ways of putting the
  same set of terms.
- `pamāṇakaraṇa`, `kiñcana`, and `nimittakaraṇa` are rendered `maker of
  measurement`, `a something`, and `maker of signs`. Each is built to answer
  the corresponding release by name, so the English keeps the echo:
  measureless answers the maker of measurement, nothingness answers the
  something, signless answers the maker of signs.
- `akuppā cetovimutti` is rendered `unshakable release of mind`.
- `khīṇāsava` is rendered `a bhikkhu whose outflows are exhausted`, keeping
  the governed `āsava` default rather than compressing to a title.
- The peyyala at 31.3 and 31.4 is expanded only as far as the source marks it.
  The brahmavihāra sweep is written in full for `mettā` and `upekkhā` and
  elided for `karuṇā` and `muditā`, as the Pali does.
- `suññamidaṁ attena vā attaniyena vā` is rendered `this is empty of a self or
  of what belongs to a self`, keeping `attaniya` as a relation rather than
  flattening it to `mine`.

## Re-audit Calls

- **`āyu`, `usmā`, and `āyusaṅkhāra` were ungoverned. Resolved 2026-08-20.**
  The vitality-and-warmth exchange at 22.7 through 22.19, with the oil-lamp
  simile, is the repository's clearest control passage for all three, and none
  had a record. They are also load-bearing at 24.2 and 25.2, where the three
  dhammas that leave the body are vitality, warmth, and knowing. Minor entries
  were written in the same pass as this surface: `āyu` is `vitality` with
  `lifespan` as the alternate for duration contexts, `usmā` is `warmth`, and
  `āyusaṅkhāra` is now `force of vitality`, by the 2026-12-16 ruling that pairs
  it with DN 16's `force of life`; the cessation argument stays legible. `āyu` and `usmā` are governed
  as a pair, because the formula is reciprocal and solving either alone invites
  the other to drift.
- **`pamāṇakaraṇa`, `kiñcana`, and `nimittakaraṇa` were ungoverned as a set.
  Resolved 2026-08-20.** They only make sense together: each names what
  passion, aversion, and delusion do, and each answers one of the qualified
  releases of mind by name. Passion makes measurement, so the measureless
  release answers it; passion is a something, so nothingness answers it;
  passion makes signs, so the signless release answers it. Three minor entries
  were written together, each recording that the set is governed as a unit so a
  later surface cannot solve one member at a time and lose the echo.
- `paññācakkhu` is ungoverned. `eye of discernment` follows the `paññā`
  headword, but the compound is used elsewhere in the canon and would benefit
  from a record before a second surface renders it.
- `akuppa` is ungoverned. It recurs across release contexts and is a candidate
  for a minor entry tied to `vimutti`.
- `parato ghosa` is rendered `the word of another` and is ungoverned. It is
  half of the standard two-condition formula for right view, so it belongs
  with `yoniso-manasikāra` rather than being solved locally.
- The five supports for right view -- `sīla`, `suta`, `sākacchā`, `samatha`,
  `vipassanā` -- are a governed-adjacent set of which `suta` and `sākacchā`
  have no records. `suta` is already flagged elsewhere in the rollout plan
  through `assutava` and `sutava`.
- **The ten emptiness-family supporting compounds remain uncited.**
  `sunnata-samadhi`, `animitta-samadhi`, `appanihita-samadhi`, the three
  `-cetosamadhi` forms, the three `-vimokkha` forms, and `vimokkhamukha` have
  no `sutta_references` at all. This surface anchors `animitta` and
  `suññatā` but does not reach them; they need citations written, not a
  further translation. See the Wave 7 entry in
  [the roadmap history](../archive/translation-roadmap-history.md).
- `appanihita` is not used in MN 43. The wishless member of the interface is
  governed but this surface does not exercise it, so the emptiness cluster is
  anchored by two of its three headwords rather than all three.

## Practice Clarifications

- The discourse is a question-and-answer session between two senior disciples,
  not a teaching addressed to a general audience. `āvuso` is rendered `friend`
  in both directions, since the two are peers.
- The point of the discernment-and-knowing exchange is not that the two are
  identical. They are inseparable in occurrence and distinguishable in what is
  to be done with them: one is developed, the other is fully understood.
- The vitality-and-warmth answer is deliberately circular, and Mahākoṭṭhika
  says so. The oil-lamp simile does not break the circle; it offers a case
  where mutual dependence is ordinary rather than paradoxical.
- The difference between a corpse and a bhikkhu in the attainment of cessation
  is not that less has stopped. The same three conditioners have ceased in
  both. What differs is that vitality, warmth, and the faculties are intact in
  the second case.
- The final section is the sutta's most compressed argument. Four releases
  that are genuinely different as attainments turn out to name one thing when
  taken as descriptions of a mind free of passion, aversion, and delusion.
  The English keeps both readings available rather than resolving the tension
  toward either.

## Editorial Presentation

- Section headings are editorial and do not correspond to divisions in the
  Pali.
- The five faculties are set as lists where the Pali repeats them as a run,
  because the repetition is structural rather than rhetorical and reads as
  clutter in English prose.
- Prose is hard-wrapped at 79 columns, per the register standard.

## Wording Revision: 2026-11-08

- By explicit editorial decision, this translation follows Dhammarato's
  teaching usage, recorded in the
  [talk transcripts profile](../dhammarato-talk-transcripts-profile.md).
- `samādhi` and its compounds now use `unification of mind`, or the compact
  `unification` inside compounds (for example `right unification of mind`,
  `born of unification`), in place of `composure`.
- `nīvaraṇa` and the collective `five hindrances` now use `hindrance` in
  place of `distraction`.
- The five named members now use Dhammarato's names: `sensual desire`,
  `ill will`, `sloth and torpor`, `restlessness and worry`, and `doubt`, in
  place of the earlier distraction-family names.

## Edition Status

- This is the first stable study edition of the MN 43 surface.
- MN 43 is the Wave 7 lead candidate. It was chosen because the emptiness /
  signless / wishless interface cluster was the only governed cluster with no
  running text behind any of its thirteen terms.

## Wording Revision: 2026-12-20

- These changes apply the [December 2026 house term decisions](../house-term-decisions-2026-12.md).
- `samādhi` is `collectedness` (`right collectedness`, `born of collectedness`, `the collectedness awakening factor`), and `samāhita` is `collected`, in place of `unification of mind` and `unified`. The earlier wording notes above record the previous choice.
- `pīti` as a noun is `joy` (`joy and satisfaction born of seclusion`, `the joy awakening factor`, `the fading of joy`) in place of `rejoicing`; the verb stays `rejoice`. `sukha` in practice passages is `satisfaction`, replacing `ease` and `happiness` where they had crept in.
- `kāyasaṅkhāra`, `vacīsaṅkhāra`, and `cittasaṅkhāra` now read `what puts the body together`, `what puts speech together`, and `what puts the heart together`, in place of `body conditioner`, `verbal conditioner`, and `mind conditioner`. `padhānasaṅkhārā` in SN 51.13 now reads `the exertions that put it together`, and the DN 16 heading for `āyusaṅkhāra` now matches the body text, `force of vitality`. Earlier notes above keep the older wording as history.
- `cetovimutti` now reads `release of heart` everywhere, in place of `release of mind` and `liberation of mind`; `vimutta` / `vimuccati` read `released`, in place of `freed`, `freedom`, or `liberation`; `cetaso ekodibhāva` now reads `singleness of heart`; and `citta` leaks that read `mind` now read `heart`. Earlier notes above keep the older wording as history.
- The five hindrances are now named as five kinds of thinking inside the hindrance lists: `kāmacchanda` is `wishful thinking` (the first list in a text gives the full phrase, `thinking about how you want things to be different from how they are right now`), `byāpāda` is `angry thinking`, `thīna-middha` is `depressive thinking`, `uddhacca-kukkucca` is `anxious thinking`, and `vicikicchā` is `doubtful thinking`. Stand-alone `ill will` and `doubt` outside the lists stay. Earlier notes above keep the older wording as history.
- `sīla` now reads `habits` where it fits best, often `good habits` where the text praises it, with `conduct` kept where it reads better. How you conduct yourself is often your habit. `adhisīla` is `higher habits` and `adhicitta` is `higher heart`. Other words rendered `conduct` (`caraṇa`, `samācāra`, `duccarita`) are unchanged. Earlier notes above keep the older wording as history.
- `anukampā` now reads `care` / `caring`, in place of `compassion`, `compassionate`, and `sympathy`; `muditā` now reads `gladness for others`, so plain `gladness` stays for `pāmojja` and `somanassa`. Earlier notes above keep the older wording as history.
Lower-case `dhamma` now reads `thing` and `dhammas` and `phenomena` read `things` ("All things are not-self", "observing things among things"); `Dhamma` with a capital (reality, the teaching, the Dhamma eye, a Dhamma exposition, the refuge) stays. This follows the December 2026 house term decisions (docs/house-term-decisions-2026-12.md) and replaces the earlier wording recorded above where they conflict.
Word slips fixed under the December 2026 house term decisions (docs/house-term-decisions-2026-12.md): `dukkha` reads `dissatisfaction` (adjective `dissatisfying`) where `suffering`, `unsatisfactory`, or `dissatisfactory` had slipped in; `anicca` reads `impermanent` in place of `inconstant`; `nirodha` reads `quenching` in place of `cessation`; and `parinibbāyī` reads `fully cooled` in place of `extinguished`.
Word slips fixed under the December 2026 house term decisions (docs/house-term-decisions-2026-12.md): `viññāṇa` reads `knowing` where `consciousness` had slipped in (`base of infinite knowing`); `saññā` reads `recognition` in place of `perceiving`, `awareness`, or `conscious`; `bhava` reads `becoming` in place of `existence`; and `taṇhā` reads `ignorant wanting` where bare `wanting` had slipped in.

## Source Check and Wording Revision: 2026-12-25

- Every sentence was compared with the VRI text, and the abbreviated passage on
  kindness toward others and gladness for others is written out.
- An explanation of wishful thinking that is not in the Pali is removed. Its
  place is the notes and the word list.
- The three feelings are `pleasant`, `unpleasant`, and `neither unpleasant nor
  pleasant`, as decided on 2026-12-25. The release of heart has the same words.
- `Pahāna` is `giving up`. `Khīṇa` is `worn away`.
- The greeting, the setting, and the closing have the shared wording, and the
  closing line is added.

## Readability Review

- Standard: `plain-english-v1`
- Status: `provisional`
- Review: improved the opening exchange, future-becoming contrast, and
  body-left-behind question; preserved the catechism frame, faculty lists,
  cessation analysis, release sequence, and deliberate repetition.
- Source check, 2026-12-25: complete; every sentence was compared with the VRI
  text, and the changes are listed in the section dated that day. This is not a
  source-fidelity sign-off, which is still pending.
- Automated governance review: complete; the full repository verification suite
  passed on 2026-12-25.
- Human read-aloud usability review: pending.
- Newcomer comprehension review: pending.
- Governed wording retained: the reciprocal `vitality remains depending on
  warmth` / `warmth remains depending on vitality` lines and `a something`
  remain unchanged because their exact technical echoes are governed.
