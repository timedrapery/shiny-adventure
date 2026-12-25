# SN 56.11 Translation Notes

This document is the companion rationale for
[SN 56.11: Dhammacakkappavattana Sutta](sn56-11-dhammacakkappavattana-sutta.md).
The main translation is the primary study surface; this file records debated
translation choices, source-audit calls, and edition notes that govern it.

## Source Base

- First draft made from: the Pali text of SN 56.11 as segmented in
  SuttaCentral's Bilara data.
- Source check, 2026-12-24: the Pali text of SN 56.11 in the Chaṭṭha Saṅgāyana
  edition (VRI, Saṃyuttanikāya, Mahāvaggapāḷi), read through
  `scripts/vri_source.py`. 621 Pali words.
- Control surface: the repository's current term policy, especially
  `ariyasacca`, `dukkha`, `dukkha-ariyasacca`, `samudaya`,
  `samudaya-ariyasacca`, `nirodha`, `nirodha-ariyasacca`, `magga`,
  `magga-ariyasacca`, `patipada`, `tanha`, `ya-tanha-ponobbhavika`,
  `nandiraga-sahagata`, `tatratatrabhinandini`, `mn141-tanha-release-tail`,
  `pancupadanakkhandha`, `parinna`, `pahana`, `bhavana`, `nana`, `panna`,
  `vijja`, `vimutti`, and the generated four-noble-truths sheets.
- Working method: the two-extremes opening, the four truth definitions, the
  three-turning task sequence, and the closing Koṇḍañña / wheel-setting
  material are governed together so SN 56.11 functions as one translation
  control passage rather than as a set of familiar slogans.

## Governing Decisions

- `Dhammacakkappavattana` is rendered `Setting the Wheel of Dhamma Rolling`.
- `ariyasacca` remains `noble truth`.
- `dukkha` remains `dissatisfaction`.
- `samudaya` remains `origin`.
- `nirodha` remains `quenching`.
- `magga` remains `path`, while `paṭipadā` remains `path of practice`.
- The second-truth definition line stays segmented as `that ignorant wanting
  that leads to renewed becoming`, `accompanied by relishing and passion`, and
  `delighting here and there`.
- The third-truth tail reuses the governed release sequence `giving it up,
  relinquishing it, freedom, non-attachment`.
- The repeated truth-task lines keep `should be fully understood`,
  `should be abandoned`, `should be directly known`, and `should be developed`
  as the working task verbs.
- The cognition cluster in the turning sequence stays explicit as `vision`,
  `knowledge`, `discernment`, `clear knowledge`, and `light`.
- Koṇḍañña's insight is rendered `Whatever is subject to origin is all subject
  to quenching` so the closing line stays aligned with the repo's current
  `samudaya` and `nirodha` defaults.

## Re-audit Calls

- The two-extremes opening avoids inherited sermon cadence. The point is not
  merely to denounce indulgence and pain, but to set up the practical middle
  path as the governed alternative.
- `majjhimā paṭipadā` is kept as `middle path of practice`, not collapsed into
  bare `middle path`, so `paṭipadā` remains distinct from `magga`.
- The first truth keeps `five grasped-at heaps` rather than reopening aggregate
  vocabulary locally.
- The second-truth definition line keeps `renewed becoming` instead of
  rebirth-shorthand so `ponobbhavikā` does not narrow prematurely.
- `nandī` and `rāga` remain distinct in the coordinated middle segment
  `relishing and passion`.
- The third-truth tail stays coordinated rather than being compressed into one
  abstract release word.
- The turning sequence is written out in full because the discourse's name
  depends on the wheel-like repetition of four truths across three tasks.
- `ti-parivaṭṭa` / `dvādasākāra` is handled as `three-round, twelve-aspect`
  knowledge and seeing to stay readable without scholastic ornament.
- The wheel-setting close uses `set rolling` / `cannot be rolled back` so the
  image remains forceful and usable in plain English.

## Practice Clarifications

- This edition treats SN 56.11 as a practical control passage, not as a
  ceremonial origin-story detached from training.
- The first half defines the middle path and the four truths; the second half
  turns them into tasks and completed tasks.
- The truth-task sequence matters because it prevents the four truths from
  remaining static doctrinal labels.
- Koṇḍañña's Dhamma-eye line is handled as a concise origin-and-quenching
  insight, not as an abstract metaphysical slogan.
- The final wheel-setting scene matters because it identifies the discourse as
  the release of a teaching surface that cannot simply be rolled back into
  inherited drift.

## Editorial Presentation

- The main translation file uses section headings so the discourse can function
  as a study text.
- Those headings are editorial aids, not claims that such headings stand in
  the root text itself.
- The four truth definitions are laid out explicitly because this sutta is now
  a truth-family control surface.
- The three-turning sequence is also laid out explicitly because the wheel
  image and the task logic both depend on that repetition being visible.

## Next Refinement Areas

- If more truth-turning texts are translated, a dedicated phrase-record layer
  around the repeated `this is ... should be ... has been ...` sequence may be
  worthwhile.
- If more wheel-setting or wheel-rolling passages are translated, the repo may
  want one narrow phrase record for the `dhammacakka` image rather than leaving
  it in notes and document-level control only.
- If future translation work pressures the Koṇḍañña line further, the repo may
  want one compact formula record for the `samudaya-dhamma / nirodha-dhamma`
  insight line.

## Wording Revision: 2026-11-08

- By explicit editorial decision, this translation follows Dhammarato's
  teaching usage, recorded in the
  [talk transcripts profile](../dhammarato-talk-transcripts-profile.md).
- `samādhi` and its compounds now use `unification of mind`, or the compact
  `unification` inside compounds (for example `right unification of mind`,
  `born of unification`), in place of `composure`.

## Edition Status

- This companion now supports the first stable study edition of the repo's
  SN 56.11 translation surface.
- Future revisions should be driven by source-audit gains, term-policy
  expansion, or real readability improvements, not routine wording churn.

## Wording Revision: 2026-12-20

- These changes apply the [December 2026 house term decisions](../house-term-decisions-2026-12.md).
- `samādhi` is `collectedness` (`right collectedness`, `born of collectedness`, `the collectedness awakening factor`), and `samāhita` is `collected`, in place of `unification of mind` and `unified`. The earlier wording notes above record the previous choice.
- `paṭipadā` now reads `method of practice` everywhere, in place of `path of practice`, `way of practice`, `way leading to`, and `practice leading to`. It is what you do again and again, as often as you remember, once you see the first three noble truths. Where `nirodha` read `cessation` in the four-truths lines, it now reads `quenching`. Earlier notes above keep the older wording as history.
- Word slips fixed under the December 2026 house term decisions
  (docs/house-term-decisions-2026-12.md): `kusala` and `akusala` read
  `wholesome` and `unwholesome` in place of `skillful` and `unskillful`;
  `saddhā` reads `confidence` in place of `faith`; `moha` reads `delusion` in
  place of `confusion`; `ottappa` reads `moral caution` in place of `concern`;
  `kamma` reads `action` in place of `kamma` or `deed`; `appamāda` and `pamāda`
  read `heedful` and `heedless` in place of `diligent` and `negligent`; and
  `anariya` reads `not noble` in place of `ignoble`.

## Source Check and Wording Revision: 2026-12-24

- Every sentence was compared with the Chaṭṭha Saṅgāyana text. The earlier
  version had added some words and shortened one passage.
- The added opening is gone. The VRI text has no `Evaṃ me sutaṃ`, no greeting
  between the Buddha and the bhikkhus, and no `Bhagavā etadavoca`. It goes from
  `pañcavaggiye bhikkhū āmantesi` straight to the two extremes.
- The first truth no longer names sorrow, lamentation, pain, distress, and
  despair. The VRI text of this discourse does not have that line. MN 141, which
  explains the same truth at more length, does, and its translation keeps it.
- Each truth is stated in full sentences, in the wording of MN 141.
- `upasama` is `calming`, the governed rendering. It had been `peace`.
- `sadevamanussāya` is `its devas and humans`. It had been `its rulers and its
  people`. `Rulers` follows the commentaries, which explain the devas in this
  word as kings (`sammutideva`). The discourse itself says devas, and DN 16, MN
  18, MN 38, MN 41, and MN 123 already translate it that way.
- `Bhikkhus` is back in each of the twelve steps of the turning, as in the Pali.
- The cry of the devas is given in full for each of the eight groups, so that it
  can be heard rising from one heaven to the next. The Pali abbreviates the
  groups in the middle. The earlier version had given the cry twice and only
  named those groups.
- `tena khaṇena tena muhuttena` is `in that moment, in that instant`, and
  `udānaṃ udānesi` is `spoke this inspired saying`.
- The first bhikkhu to understand is Koṇḍañña, as the Pali spells the name. It
  had been spelled `Kondañña`.
- The closing line `The first discourse is finished.` gives the number the VRI
  text gives.
- One wording was left alone on purpose: `how to quench dissatisfaction again`
  in the fourth truth, an editorial ruling of 2026-11-10. It changed the next
  day; see the next section.

## Wording Revision: 2026-12-25

- `dukkhanirodhagāminī paṭipadā` is `the method of practice leading to the
  quenching of dissatisfaction`, in place of `how to quench dissatisfaction
  again`. The Pali has no word for `again`. The practice is still something done
  again and again; see the [`paṭipadā` record](../../terms/major/patipada.json).
  The section heading is now `The Noble Truth of the Method of Practice`.

## Stock Wording: 2026-12-25

- One wording was chosen for each stock phrase and used in every text. Where an
  earlier decision in this file quotes a wording that is listed here as changed,
  this section replaces it.
- `as they really are` is now `as they have come to be`.
- `Dhamma-eye` is now `Dhamma eye`.

## Readability Review

- Standard: `plain-english-v1`
- Status: `provisional`
- Review result: the two extremes, the middle path, and the truth-task rounds
  remain distinct spoken moves; governed path and truth formulas are
  preserved without decorative synonym changes.
- Source check, 2026-12-24: complete; every sentence was compared with the VRI
  text, and the changes are listed in the section dated that day. This is not a
  source-fidelity sign-off, which is still pending.
- Automated governance review: complete; the full repository verification
  suite passed on 2026-12-24.
- Human read-aloud usability review: pending. The 2026-11-11 read was for an
  earlier body; replacing the leftover `samaṇa` with `renunciant` on
  2026-12-16 reopened it. The 2026-12-24 repair changed the text again, so it
  needs a fresh full read. See `reviews/newcomer-review-ledger.json`.
- Newcomer comprehension review: pending.

This surface remains provisional until the human reviews are recorded.
