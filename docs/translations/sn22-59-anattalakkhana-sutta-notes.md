# SN 22.59 Translation Notes

This document is the companion rationale for
[SN 22.59: Anattalakkhaṇa Sutta](sn22-59-anattalakkhana-sutta.md). The main
translation is the primary study surface; this file records debated
translation choices, source-audit calls, and edition notes that govern it.

## Source Base

- First draft made from: the Pali text of SN 22.59 as segmented in
  SuttaCentral's Bilara data.
- Source check, 2026-12-24: the Pali text of SN 22.59 in the Chaṭṭha Saṅgāyana
  edition (VRI, Saṃyuttanikāya, Khandhavaggapāḷi), read through
  `scripts/vri_source.py`. 468 Pali words.
- Control surface: the repository's current term policy, especially
  `khandha`, `rūpa`, `vedanā`, `saññā`, `saṅkhārā`, `viññāṇa`, `anicca`,
  `dukkha`, `anattā`, `nibbidā`, `virāga`, `vimutti`, `āsava`, and the
  standard selfing and de-appropriation formulas.
- Working method: the five heaps, the not-self argument, the
  impermanent-to-dissatisfying-to-not-self question sequence, the standard
  de-appropriation refrain, and the release declaration are governed together
  so the discourse reads as one practical analytical sequence rather than as a
  slogan-source for isolated quotations.

## Governing Decisions

- `Anattalakkhaṇa` is rendered `The Characteristic of Not-Self` in the title
  so the heading stays analytic rather than sermonic or polemical.
- `khandha` family language remains `heap` throughout.
- `rūpa` remains `form`.
- `vedanā` remains `feeling`.
- `saññā` remains `recognition`.
- `saṅkhārā` remains `putting-together activities` in the heap-family context.
- `viññāṇa` remains `knowing`.
- `anattā` remains `not-self`.
- The standard formula `etaṁ mama, esohamasmi, eso me attā` remains
  `This is mine, I am this, this is my self.`
- The standard formula `netaṁ mama, nesohamasmi, na me so attā` remains
  `This is not mine, I am not this, this is not my self.`

## Re-audit Calls

- The source abbreviates parts of the middle heap sequence, but this study
  edition lays the five heaps out explicitly because the whole family is a
  current control surface in the repository.
- `ābādhāya saṁvattati` is rendered `leads to affliction`. The point is that
  what is being taken as self is liable to trouble and cannot be governed at
  will.
- `dukkhaṃ vā taṃ sukhaṃ vā` asks what the impermanent thing is like, so the
  English uses the adjectives: `is it dissatisfying or satisfying?` The answer,
  `Dissatisfying, Bhante.`, and the line after it use the same adjective. This
  does not alter the house default, `dissatisfaction`, for the noun.
- `vipariṇāmadhamma` is rendered `subject to change` rather than given a more
  elevated abstract gloss.
- `sammappaññāya` is rendered `with right discernment` so the refrain stays
  tied to the repository's `paññā` policy.
- The closing `anupādāya` line is rendered `through not grasping at anything` so the release close stays aligned with the `upādāna` family and
  with the live de-appropriation handling already used in MN 148.

## Practice Clarifications

- This edition does not treat SN 22.59 as a metaphysical proof-text about
  whether some hidden self exists behind the heaps.
- The discourse is handled as a practical analysis: what leads to affliction,
  cannot be governed at will, is impermanent, is dissatisfying, and is
  therefore not fit to be appropriated as self.
- The three-part de-appropriation formula matters because it unpacks not-self
  in practical terms: not mine, not-I-am, not my self.
- The release section matters because not-self is not left as a viewpoint. It
  leads through disenchantment and fading to release.

## Editorial Presentation

- The main translation file uses section headings so the discourse can
  function as a study text.
- Those headings are editorial aids, not claims that such headings stand in
  the root text itself.
- The five heaps are kept fully explicit because the whole family is the point
  of the discourse.
- The de-appropriation refrain is likewise kept fully explicit because this
  text is one of the repository's key control passages for not-self language.

## Next Refinement Areas

- If more SN 22 translations are added, consider turning SN 22.59, SN 22.26,
  and SN 22.89 into a dedicated five-heaps translator-facing surface rather
  than leaving the linkage distributed across notes and generated sheets.
- If the `if x were self ... it would not lead to affliction` pattern begins
  to recur elsewhere in the live translation set, it may deserve its own
  phrase record rather than remaining document-local.
- Use this SN 22.59 surface as direct support for future SN 22.89 and
  SN 22.26 passes, where residual conceit and the gratification / danger /
  escape triad pressure the same family from adjacent angles.

## Edition Status

- This companion now supports the first stable study edition of the repo's
  SN 22.59 translation surface.
- Future revisions should be driven by source-audit gains, term-policy
  expansion, or real readability improvements, not routine wording churn.

## Wording Revision: 2026-12-20

- These changes apply the [December 2026 house term decisions](../house-term-decisions-2026-12.md).
- `brahmacariya` now reads `holy life`, in place of `spiritual life`: what is more holy than to see dissatisfaction and bring it to an end? `Celibate life` stays where the Pali means abstaining from sex. Earlier notes above keep the older wording as history.
- Word slips fixed under the December 2026 house term decisions
  (docs/house-term-decisions-2026-12.md): `dukkha` reads `dissatisfaction`
  (adjective `dissatisfying`) where `suffering`, `unsatisfactory`, or
  `dissatisfactory` had slipped in; `anicca` reads `impermanent` in place of
  `inconstant`; `nirodha` reads `quenching` in place of `cessation`; and
  `parinibbāyī` reads `fully cooled` in place of `extinguished`.

## Source Check and Wording Revision: 2026-12-24

- Every sentence was compared with the Chaṭṭha Saṅgāyana text. The earlier
  version had added an opening line and shortened one passage.
- `So I heard.` is gone. The VRI text opens with `Ekaṃ samayaṃ bhagavā`,
  without `Evaṃ me sutaṃ`.
- The question about each heap reads `is it dissatisfying or satisfying?` It
  had been `is it dissatisfaction or happiness?`, and `happiness` is not the
  house word for `sukha`.
- Disenchantment is named with each heap, as `nibbindati` is in the Pali:
  `grows disenchanted with form, grows disenchanted with feeling, grows
  disenchanted with recognition, grows disenchanted with putting-together
  activities, and grows disenchanted with knowing`.
- `cittāni vimucciṃsu` is
  `the hearts of the group of five bhikkhus were released`, since `citta` is
  `heart`. It had been `minds`.
- The Buddha's form of address is back where the Pali has it, and `Bhante` has
  a capital in the bhikkhus' replies.
- Two section headings use plainer words:
  `Impermanent, Dissatisfying, Not-Self` and `Not Mine, Not This, Not My Self`.
- The closing line `The seventh discourse is finished.` gives the number the
  VRI text gives.

## Readability Review

- Standard: `plain-english-v1`
- Status: `provisional`
- Review result: the five-heaps argument is carried by direct questions and
  short replies; the de-appropriation refrain and controlled heap vocabulary
  remain unchanged.
- Source check, 2026-12-24: complete; every sentence was compared with the VRI
  text, and the changes are listed in the section dated that day. This is not a
  source-fidelity sign-off, which is still pending.
- Automated governance review: complete; the full repository verification
  suite passed on 2026-12-24.
- Human read-aloud usability review: pending. The 2026-11-11 read was for an
  earlier body; the 2026-12-16 `feeling` ruling reopened it. The 2026-12-24
  repair changed the text again, so it needs a fresh full read. See
  `reviews/newcomer-review-ledger.json`.
- Newcomer comprehension review: pending.

This surface remains provisional until the human reviews are recorded.
