# SN 36.6 Translation Notes

This document is the companion rationale for
[SN 36.6: Salla Sutta](sn36-6-salla-sutta.md). The main translation is the
primary study surface; this file records debated translation choices,
source-audit calls, and edition notes that govern it.

## Source Base

- First draft made from: the Pali text of SN 36.6 as segmented in
  SuttaCentral's Bilara data.
- Source check, 2026-12-24: the Pali text of SN 36.6 in the Chaṭṭha Saṅgāyana
  edition (VRI, Saṃyuttanikāya, Saḷāyatanavaggapāḷi), read through
  `scripts/vri_source.py`. 460 Pali words.
- Control surface: the repository's current term policy, especially `vedanā`,
  `sukha-vedanā`, `dukkha-vedanā`, `adukkhamasukha-vedanā`, `puthujjana`,
  `ariyasāvaka`, `paṭigha`, `anusaya`, `rāga`, `avijjā`, `nissaraṇa`,
  `soka`, `parideva`, `domanassa`, and `upāyāsa`.
- Working method: the discourse was governed as the next sensory-response
  surface after MN 137 and MN 148, with the one-arrow / two-arrows frame used
  to sharpen bodily pain versus added mental reaction.

## Governing Decisions

- `vedanā` remains `feeling` at the headword level.
- The opening gives the verb with each of the three kinds, as the Pali does:
  `feels pleasant feelings, feels unpleasant feelings, and feels feelings that
  are neither unpleasant nor pleasant`. The three labels stay explicit in the
  repeated prose.
- `assutavā puthujjano` remains `unlearned ordinary person`.
- `sutavā ariyasāvaka` remains `learned noble disciple`.
- `dukkhāya vedanāya phuṭṭho samāno ...` reuses the existing MN 148 unpleasant
  feeling response lines: `when unpleasant feeling touches them, they grieve,
  they wear themselves out, they wail, they beat their chest and cry, and they
  lose their bearings`, and the inverse trained line.
- `paṭigha` remains `resistance`, and the latent compound remains `underlying
  tendency toward resistance`.
- `rāgānusaya` remains `underlying tendency toward passion`.
- `avijjānusaya` remains `underlying tendency toward ignorance`.
- `nissaraṇa` remains `escape`, including in the escape-from-painful-feeling
  line and the gratification / danger / escape sequence.

## New Control Records

SN 36.6 adds four live phrase records to the sensory-response surface:

- `sn36-6-two-feelings-painful-feeling`: `they feel it twice: once in the body and once in the mind`
- `sn36-6-one-feeling-painful-feeling`: `they feel it once: in the body, not in the mind`
- `sn36-6-feelings-undiscerned-response`: `they do not understand those feelings as they have come to be: how they arise and vanish, what is gratifying about them, what danger they hold, and what escape there is from them`
- `sn36-6-feelings-discerned-response`: `they understand those feelings as they have come to be: how they arise and vanish, what is gratifying about them, what danger they hold, and what escape there is from them`

These records keep the SN 36.6 surface auditable alongside the MN 137 / MN 148
sensory-response family rather than leaving its core contrast to this note file
alone.

## Re-audit Calls

- `kāyikañca, cetasikañca` is realized as `once in the body and once in the
  mind`. This keeps the second-arrow image tied to added mental reaction, not
  to the mere presence of bodily pain, while making the doubling audible.
- `kāyikaṁ, na cetasikaṁ` is realized as `in the body, not in the mind`. This
  keeps the trained case precise: painful bodily feeling can still be present,
  but the added mental feeling is not.
- `kāmasukha` is rendered `sensual pleasure` in this passage because the line
  names the ordinary person's attempted escape from unpleasant feeling through
  pleasurable sensuality.
- `saññutto` and `visaññutto` are rendered `bound` and `unbound` here. The
  wording stays local to the discourse's summary contrast and is not promoted
  as a new bondage-family headword default.
- The two plural feeling-understanding lines retain all five elements:
  arising, vanishing, gratification, danger, and escape. The colon-led English
  changes the sentence realization, not the content, and keeps `as they have
  come to be` attached to the feelings rather than turning it into a vague
  adverb.
- `anuseti` is realized with `remains` in the repeated prose. This removes the
  English redundancy of an `underlying` tendency `lying underneath` without
  changing the governed noun `underlying tendency`.
- The arrow simile now uses short action sentences: someone is shot once,
  then either is or is not shot a second time. No modern example has been
  added to the canonical body.
- The verses render the implied contrast as `add another feeling` so the summary
  remains intelligible after the prose has established the one-arrow /
  two-arrows frame.
- `dhamma` in the verse is rendered `the teaching` because the learned person
  has understood the Buddha's instruction, not a list of analytical objects.
- `citta` in the verse is rendered `heart`, keeping the affective center
  consistent with the repository's citta policy.
- `padaṁ ... virajaṁ asokaṁ` is rendered `the dustless, sorrowless state`. This
  is a local verse rendering, not a new default for `pada`.

## Practice Clarifications

- SN 36.6 is not saying a learned noble disciple avoids painful bodily feeling.
  It says the learned noble disciple does not add the second arrow of mental
  reaction.
- The ordinary person's second arrow includes sorrow, exhaustion, lamentation,
  chest-beating grief, and confusion.
- The ordinary pattern then turns toward sensual pleasure as the imagined escape
  from unpleasant feeling, which leaves the passion tendency in place.
- The line on the third kind of feeling remains important: without discerning
  the arising, vanishing, gratification, danger, and escape in feelings, the
  ignorance tendency remains.

## Editorial Presentation

- The main translation file uses prose headings for the contrast:
  `The Difference`, `Two Arrows`, `One Arrow`, and `Verses`.
- Those headings are editorial aids, not claims that such headings stand in the
  root text itself.
- The repeated unpleasant-feeling response is expanded rather than compressed
  because SN 36.6 is now a control passage for the bodily / mental reaction
  distinction.

## Wording Revision: 2026-12-20

- These changes apply the [December 2026 house term decisions](../house-term-decisions-2026-12.md).
- Word slips fixed under the December 2026 house term decisions
  (docs/house-term-decisions-2026-12.md): `kusala` and `akusala` read
  `wholesome` and `unwholesome` in place of `skillful` and `unskillful`;
  `saddhā` reads `confidence` in place of `faith`; `moha` reads `delusion` in
  place of `confusion`; `ottappa` reads `moral caution` in place of `concern`;
  `kamma` reads `action` in place of `kamma` or `deed`; `appamāda` and `pamāda`
  read `heedful` and `heedless` in place of `diligent` and `negligent`; and
  `anariya` reads `not noble` in place of `ignoble`.

## Source Check and Wording Revision: 2026-12-24

- Every sentence was compared with the Chaṭṭha Saṅgāyana text. Several lines
  had been shortened or paraphrased. They now say everything the Pali says.
- The opening gives the verb with each kind of feeling. It had read
  `feels pleasant, unpleasant, and mixed feelings`.
- The question about the difference, and its answer, keep all three of the Pali
  words `visesa`, `adhippayāsa`, and `nānākaraṇa`, in the wording of MN 11.
  They had been shortened to
  `So what's the difference, bhikkhus? What sets them apart?`
- The bhikkhus' request is the full house formula. It had been a paraphrase,
  `Please explain what this means. We will listen and remember it.`
- `Tamenaṃ … paṭighavantaṃ` is back: `As they resist it, the underlying
  tendency toward resistance in unpleasant feeling remains.`
- `kāmasukhaṃ abhinandati` is `they delight in sensual pleasure`, as in the
  line after it. It had been `they turn to sensual pleasure`.
- The five-part list about feelings is repeated in full where `all this` had
  stood in for it.
- The two summaries end as in MN 11:
  `They are bound to dissatisfaction, I say.` and
  `They are unbound from dissatisfaction, I say.`
- The words of the verses did not change. The last stanza is now set as three
  lines of verse, like the others.

## Wording Revision: 2026-12-25

- `adukkhamasukhā vedanā` is `feeling that is neither unpleasant nor pleasant`,
  in place of `mixed feeling`. The Pali says that, and in everyday English mixed
  feelings are pleasant and unpleasant at once. The reasons are in the
  [`adukkhamasukhavedanā` record](../../terms/minor/adukkhamasukha-vedana.json).

## Readability Review

- Standard: `plain-english-v1`
- Status: `provisional`
- Source-fidelity review: pending. The 2026-08-24 sign-off was for an earlier
  body; the 2026-12-16 `feeling` ruling and the 2026-12-24 repair both changed
  the text.
- Source check, 2026-12-24: complete; every sentence was compared with the VRI
  text, and the changes are listed in the section dated that day. This is not a
  source-fidelity sign-off, which is still pending.
- Automated governance review: complete; the full repository verification
  suite passed on 2026-12-24.
- Human read-aloud usability review: pending. The 2026-09-17 read was for an
  earlier body; the 2026-12-16 `feeling` ruling reopened it. That reviewer
  raised `unpleasant feeling` against `painful feeling`, which the ruling
  adopts. The 2026-12-24 repair changed the text again, so it needs a fresh
  full read. See `reviews/newcomer-review-ledger.json`.
- Newcomer comprehension review: pending; target is at least four of five
  readers accurately stating both what happens and the practical point.

The readability pass retained direct questions, short action sentences, a
clear old-pattern / available-response contrast, deliberate repetition, and
concrete arrow imagery. It did not add anecdotes, slang, catchphrases, or
explanatory material not present in the Pali.

`provisional` is intentional. The draft may be generated and tested, but it
must not be marked `validated` until the human read-aloud usability and
newcomer-comprehension reviews are recorded.

## Edition Status

- This companion supports the governed study edition and the first neutral
  readability review of the repo's SN 36.6 translation surface.
- `salla` (arrow) now has a shared minor entry, `terms/minor/salla.json`,
  added from the MN 63 surface. It explicitly keeps this sutta's two-arrows
  contrast distinct from MN 63's poisoned-arrow simile rather than treating
  them as one cross-referenced image.
- Future revisions should focus on the one-arrow / two-arrows control records,
  the plural feeling-discernment lines, or the summary verse if stronger
  repository controls emerge.
