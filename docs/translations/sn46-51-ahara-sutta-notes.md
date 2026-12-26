# SN 46.51 Translation Notes

This document is the companion rationale for
[SN 46.51: Ahara Sutta](sn46-51-ahara-sutta.md). The main translation is the
primary study surface; this file records debated translation choices,
source-audit calls, and edition notes that govern it.

## Source Base

- First draft made from: the Pali text of SN 46.51 as segmented in
  SuttaCentral's Bilara data.
- Source check, 2026-12-25: the Pali text of SN 46.51 in the Chaṭṭha Saṅgāyana
  edition (VRI, Saṃyuttanikāya, Mahāvaggapāḷi), read through
  `scripts/vri_source.py`. 754 Pali words.
- Control surface: the repository's current term policy, especially `ahara`,
  `nivarana`, `kamacchanda`, `byapada`, `thina-middha`,
  `uddhacca-kukkucca`, `vicikiccha`, `yoniso-manasikara`,
  `ayoniso-manasikara`, `manasikara`, `bojjhanga`, `sati`,
  `dhammavicaya`, `viriya`, `piti`, `passaddhi`, `samadhi`, `upekkha`,
  `metta`, and `metta-cetovimutti`.
- Working method: the discourse was governed as the next strategic
  translation-surface expansion after SN 36.6, with the repeated feeding and
  starving formulas treated as a control surface for the hindrance and
  awakening-factor families.

## Governing Decisions

- `ahara` and `anahara` are rendered here with the active pair `feeds` and
  `starves`. The headword default for `ahara` remains `nutriment`, but this
  discourse works more naturally as an operational feeding / starving pattern
  than as repeated abstract nutriment language.
- The five `nivarana` members follow the repository's governed renderings:
  `sensual desire`, `ill will`, `sloth and torpor`,
  `restlessness and worry`, and `doubt`.
- The seven `bojjhanga` members follow the repository's established framework
  renderings: `remembering awakening factor`, `discernment-of-qualities
  awakening factor`, `energy awakening factor`, `rejoicing awakening factor`,
  `relaxation awakening factor`, `unification awakening factor`, and
  `dynamic-balance awakening factor`. The fourth member uses `rejoicing`
  following the updated house default for `pīti` (major), which changed from
  `delight` to `rejoicing` to preserve the active quality of the term.
- `yonisomanasikarabahulikaro` and `ayonisomanasikarabahulikaro` remain
  `repeated wise attention` and `repeated unwise attention`, matching the
  headword example phrases already recorded in the live lexicon.
- The final block uses `amanasikarabahulikaro` -> `repeated non-attention`
  rather than rewriting the phrase into a second wise / unwise contrast that
  the Pali does not actually use.

## Existing Control Records Reused

SN 46.51 does not need new live phrase records to land as a stable translation
surface. The core repeated formulas already have enough governing coverage in
existing entries:

- `yonisomanasikarabahulikaro` -> `repeated wise attention`
- `ayonisomanasikarabahulikaro` -> `repeated unwise attention`
- `satisambojjhanga` and the other awakening-factor member compounds
- the fixed five-hindrances family under `nivarana`

This pass therefore extends the translator-facing surface without reopening the
lexicon unless later translation work shows that a narrower formula record
would materially reduce drift.

## Re-audit Calls

- `subhanimitta` and `asubhanimitta` are rendered `the attractive sign` and
  `the unattractive sign`. This keeps `nimitta` aligned with the repository's
  default `sign` while avoiding later meditation-object jargon.
- `patighanimitta` is rendered `the sign of resistance`, keeping the local line
  coordinated with the repository's `patigha` handling rather than importing a
  generic aversion label too early.
- `arati tandi vijambhita bhattasammado cetaso ca linattam` is rendered as a
  practical list: `discontent, sluggishness, yawning, after-meal drowsiness,
  and the sinking of the heart`. The point is the drift into dullness,
  not a polished literary cadence.
- `cetaso avupasamo` and `cetaso vupasamo` are rendered `the heart's
  unrest` and `the settling of the heart`. This keeps `citta` audible
  as the heart while preserving the paired contrast.
- `vicikicchatthaniya dhamma` is rendered `qualities that support
  uncertainty`, and the matching bojjhanga formulas are rendered `qualities
  that support the ... awakening factor`. This keeps the repeated structure
  legible without pretending each support-list item has already been fully
  enumerated in the sutta.
- `arambhadhatu nikkamadhatu parakkamadhatu` is rendered `the energy of
  getting started, the energy of stepping forward, and the energy of pressing
  on`. This keeps the triple practical and progressive instead of collapsing
  it into one flat word such as effort.
- `samathanimittam abyagganimittam` is rendered `the calm sign and the sign of
  non-scatter`. The repo already has `samatha-nimitta` as `calm sign`; the
  second member is kept literal enough to avoid importing uncontrolled
  concentration idiom.

## Editorial Presentation

- The main translation breaks the discourse into four prose sections:
  `What Feeds The Hindrances`, `What Feeds The Awakening Factors`,
  `What Starves The Hindrances`, and `What Starves The Awakening Factors`.
- Those headings are editorial aids only. Their job is to keep a highly
  repetitive teaching discourse readable as a study document.
- Repetition is mostly preserved rather than collapsed, because SN 46.51 now
  serves as the repo's outward-facing feeding / starving control passage.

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

- This companion now supports the first stable study edition of the repo's
  SN 46.51 translation surface.
- Future revisions should focus on the feeding / starving formula language, the
  `amanasikara` line, or any support-list phrase that later proves important
  enough to deserve its own governed record.

## Wording Revision: 2026-12-20

- These changes apply the [December 2026 house term decisions](../house-term-decisions-2026-12.md).
- `samādhi` is `collectedness` (`right collectedness`, `born of collectedness`, `the collectedness awakening factor`), and `samāhita` is `collected`, in place of `unification of mind` and `unified`. The earlier wording notes above record the previous choice.
- `pīti` as a noun is `joy` (`joy and satisfaction born of seclusion`, `the joy awakening factor`, `the fading of joy`) in place of `rejoicing`; the verb stays `rejoice`. `sukha` in practice passages is `satisfaction`, replacing `ease` and `happiness` where they had crept in.
- `cetovimutti` now reads `release of heart` everywhere, in place of `release of mind` and `liberation of mind`; `vimutta` / `vimuccati` read `released`, in place of `freed`, `freedom`, or `liberation`; `cetaso ekodibhāva` now reads `singleness of heart`; and `citta` leaks that read `mind` now read `heart`. Earlier notes above keep the older wording as history.
- The five hindrances are now named as five kinds of thinking inside the hindrance lists: `kāmacchanda` is `wishful thinking` (the first list in a text gives the full phrase, `thinking about how you want things to be different from how they are right now`), `byāpāda` is `angry thinking`, `thīna-middha` is `depressive thinking`, `uddhacca-kukkucca` is `anxious thinking`, and `vicikicchā` is `doubtful thinking`. Stand-alone `ill will` and `doubt` outside the lists stay. Earlier notes above keep the older wording as history.
Word slips fixed under the December 2026 house term decisions (docs/house-term-decisions-2026-12.md): `kusala` and `akusala` read `wholesome` and `unwholesome` in place of `skillful` and `unskillful`; `saddhā` reads `confidence` in place of `faith`; `moha` reads `delusion` in place of `confusion`; `ottappa` reads `moral caution` in place of `concern`; `kamma` reads `action` in place of `kamma` or `deed`; `appamāda` and `pamāda` read `heedful` and `heedless` in place of `diligent` and `negligent`; and `anariya` reads `not noble` in place of `ignoble`.

## Source Check and Wording Revision: 2026-12-25

- Every sentence was compared with the Chaṭṭha Saṅgāyana text.
- The opening is shorter, as in the VRI text: `Listen.` The bhikkhus' answer is
  not in this discourse.
- `Bhikkhus` is back in every question and answer.
- The words after `wishful thinking` that explain the hindrance stay, by the
  recorded house decision for the first use in a list of hindrances.

## Readability Review

- Standard: `plain-english-v1`
- Status: `provisional`
- Review result: the feeding / starving question is repeated as the audible
  frame, and each answer names one practical support; governed hindrance
  and awakening-factor labels remain unchanged.
- Source check, 2026-12-25: complete; every sentence was compared with the VRI
  text, and the changes are listed in the section dated that day. This is not a
  source-fidelity sign-off, which is still pending.
- Automated governance review: complete; the full repository verification suite
  passed on 2026-12-25.
- Human read-aloud usability review: pending.
- Newcomer comprehension review: pending.

This surface remains provisional until the human reviews are recorded.
