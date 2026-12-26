# MN 148 Translation Notes

This document is the companion rationale for
[MN 148: Chachakka Sutta](mn148-chachakka-sutta.md). The main translation is
the primary study surface; this file records debated translation choices,
source-audit calls, and edition notes that govern it.

## Source Base

- First draft made from: the Pali text of MN 148 as segmented in SuttaCentral's
  Bilara data.
- Source check, 2026-12-25: the Pali text of MN 148 in the Chaṭṭha Saṅgāyana
  edition (VRI, Majjhimanikāya, Uparipaṇṇāsapāḷi), read through
  `scripts/vri_source.py`. 1,753 Pali words.
- Control surface: the repository's current term policy, especially
  `āyatana`, `saḷāyatana`, `dhamma`, `viññāṇa`, `phassa`, `vedanā`, `taṇhā`,
  `sakkāya`, `attā`, `anattā`, `anusaya`, `pajānāti`, `nibbidā`, `virāga`,
  and `vimutti`.
- Working method: the sixfold list, the not-self analysis, the identity
  formulas, and the pleasant / unpleasant / neither sequences are governed
  together so the discourse reads as one practical pattern rather than as a
  loose doctrinal catalog.

## Governing Decisions

- `Chachakka` is rendered `Six Sets of Six` because the discourse is organized
  around six linked sixfold sets, not around a vague slogan such as `six by
  six`.
- `āyatana` remains `field`, and the internal / external compounds are kept as
  `sense field` in the explicit sixfold inventory.
- `viññāṇa` remains `knowing`, including `eye-knowing`, `ear-knowing`, and
  `mind-knowing`.
- `phassa` remains `contact`.
- `vedanā` is `feeling` in the main contact chain and in the explicit
  three-register lines: `pleasant feeling`, `unpleasant feeling`, and `feeling
  that is neither unpleasant nor pleasant`.
- The third register follows the Pali word for word. It was `mixed feeling`
  until 2026-12-25.
- `taṇhā` remains `ignorant wanting`, including in the sixfold list and the
  not-self / identity sections.
- `sakkāya` remains `identity`, so `sakkāyasamudayagāminī paṭipadā` becomes
  `the way leading to the arising of identity` and
  `sakkāyanirodhagāminī paṭipadā` becomes `the way leading to the quenching of
  identity`.
- `dhamma` remains untranslated in the mind-side object field because English
  equivalents narrow too quickly here.
- The positive and negative three-part appropriation formulas are now governed
  by dedicated records rather than left as document-only decisions.

## Re-audit Calls

- `veditabbāni` is kept source-facing as `are to be known`, not flattened into
  generic understand-language.
- The `-kāya` language in the sixfold list is rendered as `classes` so the
  grouping force stays visible without importing bodily `body` language into a
  technical inventory.
- `cakkhuñca paṭicca rūpe ca uppajjati cakkhuviññāṇaṁ` is rendered
  `dependent on eye and visible forms, eye-knowing arises` to keep both the
  conditioned structure and the visual-object force of `rūpa`.
- `abhinandati abhivadati ajjhosāya tiṭṭhati` is rendered
  `delights in it, affirms it, and keeps grasping at it`. That keeps the
  line aligned with the MN 18 `delight / affirm / grasp` family
  rather than turning it into generic approval or clinging language.
- The inverse pleasant- and painful-feeling response lines are now governed by
  dedicated records rather than remaining translation-local negations of the
  positive formulas.
- `tassā vedanāya samudayañca atthaṅgamañca assādañca ādīnavañca nissaraṇañca
  yathābhūtaṁ pajānāti` is now governed by a dedicated MN 148 phrase record
  rather than remaining translation-local.
- The non-discernment line for the third feeling is now governed alongside the
  discernment line so the trained / untrained contrast stays explicit.
- `netaṁ mama, nesohamasmi, na me so attā` is not treated here as a bare
  metaphysical formula. It is a practical de-appropriation pattern.
- The middle four sense doors are compacted once the eye pattern is fully laid
  out and before the mind pattern is restated in full.

## Practice Clarifications

- This edition does not treat MN 148 as a cold doctrinal taxonomy. It is a
  practical discourse about how the sixfold sense process becomes contact,
  feeling, ignorant wanting, identity-taking, and either continued
  dissatisfaction or release.
- The not-self section matters because it spreads the analysis across the
  whole live chain: field, object-side field, knowing, contact, feeling, and
  ignorant wanting.
- The identity section matters because the discourse does not leave
  appropriation abstract. It shows identity arising as taking each part of the
  process as mine, I am this, this is my self.
- The line on the third feeling is structurally crucial. The point is not passive
  neutrality. The point is that ignorance remains when that register is not
  discerned through its arising, vanishing, gratification, danger, and escape.
- The final sequence from disenchantment to fading to release is therefore the
  practical outcome of understanding the sixfold process correctly, not an
  unrelated closing flourish.

## Editorial Presentation

- The main translation file uses section headings so the discourse can
  function as a study text.
- Those headings are editorial aids, not claims that such headings stand in
  the root text itself.
- Repeated sense-door material is partly compacted for readability once the
  governing pattern has been established.
- This companion file should preserve rationale for contested renderings,
  source-audit judgments, and future edition decisions rather than restating
  the entire main text.

## Next Refinement Areas

- The MN 137 / MN 148 sensory-response family is now covered by a dedicated
  surface report. Extend that surface if later translations begin reusing more
  of the same household / renunciation or trained / untrained response lines.
- If the assāda / ādīnava side becomes more central in later translations,
  consider promoting those terms to rule-bearing major entries rather than
  relying on formula inheritance and local notes.
- MN 148, MN 18, and MN 1 now form a strong linked surface for sense process,
  proliferation, selfing, and de-appropriation. That linked surface is now
  summarized in the
  [MN 1 / MN 18 / MN 148 surface brief](../mn1-mn18-mn148-linked-surface-brief.md).

## Wording Revision: 2026-12-20

- These changes apply the [December 2026 house term decisions](../house-term-decisions-2026-12.md).
- `brahmacariya` now reads `holy life`, in place of `spiritual life`: what is more holy than to see dissatisfaction and bring it to an end? `Celibate life` stays where the Pali means abstaining from sex. Earlier notes above keep the older wording as history.
- `paṭipadā` now reads `method of practice` everywhere, in place of `path of practice`, `way of practice`, `way leading to`, and `practice leading to`. It is what you do again and again, as often as you remember, once you see the first three noble truths. Where `nirodha` read `cessation` in the four-truths lines, it now reads `quenching`. Earlier notes above keep the older wording as history.
- `sakkāyadiṭṭhi` now reads `personality belief`, in place of `identity view`, and `sakkāya` reads `personality`, in place of `identity`. Believing you are your personality is living a limited life script. Earlier notes above keep the older wording as history.
`saḷāyatana` now reads `six sense gates` in place of `six fields of experience` or `six sense fields`; the internal bases are the eye gate, ear gate, and so on. The outer side keeps `external sense fields`, and `sense doors` stays. This follows the December 2026 house term decisions (docs/house-term-decisions-2026-12.md) and replaces the earlier wording recorded above where they conflict.
Lower-case `dhamma` now reads `thing` and `dhammas` and `phenomena` read `things` ("All things are not-self", "observing things among things"); `Dhamma` with a capital (reality, the teaching, the Dhamma eye, a Dhamma exposition, the refuge) stays. This follows the December 2026 house term decisions (docs/house-term-decisions-2026-12.md) and replaces the earlier wording recorded above where they conflict.

## Source Check and Wording Revision: 2026-12-25

- Every sentence was compared with the Chaṭṭha Saṅgāyana text. Everything the
  Pali says is now said in full, also where the printed Pali has `…pe…`.
- All six sense gates are written out in every section. The earlier version used
  `the same pattern applies` for four of them in six places.
- `Cittāni vimucciṃsu` is `the hearts … were released`. It had been `the minds`.
- `Paṭivinodetvā` is `dispelling`. It had been `driven out`.
- The repeated question and answer about why each set of six was named is now in
  one wording.

## Readability Review

- Standard: `plain-english-v1`
- Status: `provisional`
- This pass made the six opening prompts conversational, recast the not-self
  conditionals in ordinary English, and repaired agreement in the trained and
  untrained conclusions. It preserved the sixfold chain, appropriation and
  de-appropriation formulas, sensory-response contrasts, and intentional
  repetition.
- Governed wording left unchanged: `are to be known`, `the meeting of the three
  is contact`, and the pleasant / painful / mixed response formulas remain
  source-facing pending any policy-level revision.
- Source check, 2026-12-25: complete; every sentence was compared with the VRI
  text, and the changes are listed in the section dated that day. This is not a
  source-fidelity sign-off, which is still pending.
- Automated governance review: complete; the full repository verification suite
  passed on 2026-12-25.
- Human read-aloud usability review: pending.
- Newcomer comprehension review: pending.

## Edition Status

- This companion now supports the first stable study edition of the repo's
  MN 148 translation surface.
- Future revisions should be driven by source-audit gains, term-policy
  expansion, or real readability improvements, not routine wording churn.
