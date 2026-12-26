# MN 9 Translation Notes

This document is the companion rationale for
[MN 9: Sammādiṭṭhi Sutta](mn9-sammaditthi-sutta.md). The main translation is
the primary study surface; this file records debated translation choices,
source-audit calls, and edition notes that govern it.

## Source Base

- First draft made from: the Pali text of MN 9 as segmented in SuttaCentral's
  Bilara data.
- Source check, 2026-12-25: the Pali text of MN 9 in the Chaṭṭha Saṅgāyana
  edition (VRI, Majjhimanikāya, Mūlapaṇṇāsapāḷi), read through
  `scripts/vri_source.py`. 2,190 Pali words.
- Control surface: the repository's current term policy, especially
  `samma-ditthi`, `ditthi`, `ariyasavaka`, `aveccappasada`, `pajanati`,
  `akusala`, `akusala-mula`, `kusala`, `kusala-mula`, `lobha`, `dosa`,
  `moha`, `alobha`, `adosa`, `amoha`, `ahara`, `kabalinkara-ahara`,
  `phassa`, `manosancetana-ahara`, `vinnana`, `dukkha`, `tanha`, `upadana`,
  `bhava`, `jati`, `jaramarana`, `salayatana`, `namarupa`, `sankhara`,
  `avijja`, `asava`, and the generated dependent-arising and path-factor
  control sheets.
- Working method: the dialogue frame, the repeated right-view refrain, and the
  analytical sequence from roots through outflows are governed together so MN 9
  reads as one extended analysis rather than as a collection of detached lists.

## Governing Decisions

- `Sammādiṭṭhi` is rendered `Right View`.
- `ariyasāvaka` remains `noble disciple`.
- `ujugatāssa diṭṭhi` is rendered `whose view has become direct`, keeping the
  straightening force without replacing the live `diṭṭhi` default.
- `aveccappasāda` is rendered `verified confidence`.
- `pajānāti` is rendered `discerns` throughout the analytical frame.
- `akusala` and `kusala` remain `unwholesome` and `wholesome`, with
  `akusalamūla` and `kusalamūla` rendered as `root of the unwholesome` and
  `root of the wholesome`.
- The root triads keep the live defaults: `greed`, `aversion`, `delusion`,
  `non-greed`, `non-aversion`, and `clarity`.
- The four-truth section stays aligned with the SN 56.11 and MN 141 surfaces:
  `dissatisfaction`, `origin`, `quenching`, and `path of practice`.
- The dependent-arising links stay aligned with SN 12.2: `name-and-form`,
  `six fields of experience`, `feeling`, `ignorant wanting`, `grasping`, `becoming`, `birth`, and `aging and dying`.
- The outflow close stays aligned with MN 2: `sensual outflow`, `outflow of
  becoming`, `outflow of ignorance`, and `quenching of outflows`.

## Re-audit Calls

- The translation keeps `friends` for `āvuso` because the speaker is Sāriputta
  addressing fellow bhikkhus, not the Buddha addressing disciples as `bhante`.
- The opening right-view formula is repeated in full where it establishes a
  new major section. Later repetitive material is grouped under a stated
  refrain because the root itself abbreviates the recurring question-and-answer
  frame with ellipsis.
- `saddhamma` is rendered `true Dhamma` in the opening formula so the line does
  not become abstract `doctrine` language.
- The repeated liberation refrain keeps the sequence readable while preserving
  the live policies for underlying tendency, resistance, view-and-conceit,
  ignorance, clear knowledge, and the end of dissatisfaction.
- The ten unwholesome and wholesome courses are rendered as practical conduct,
  speech, and mind items rather than as legalistic categories.
- The nutriment section keeps `knowing` as the fourth nutriment, preserving the
  repository's `viññāṇa` policy while still making the list readable.
- The four-truth section is deliberately close to SN 56.11 and MN 141 because
  MN 9 should stabilize those formulas in analytical dialogue prose, not reopen
  them.
- The dependent-arising analyses use `origin` and `quenching` because MN 9 is
  asking for each item as a fourfold analysis, not reciting the forward chain
  as an `X is the condition for Y` formula.
- The final two analyses make the reciprocal pressure between ignorance and
  outflows explicit without collapsing either term into generic defilement.

## Practice Clarifications

- MN 9 defines right view not as a single opinion but as repeatedly discerning
  a domain, its origin, its quenching, and the path of practice leading to that
  quenching.
- The root analysis matters because right view first appears in ethical and
  practical discrimination, not as detached metaphysical correctness.
- The nutriment analysis matters because it connects dependent arising to the
  ways experience is sustained.
- The four-truth analysis matters because MN 9 uses the same truth-family
  surface inside a longer Sariputta exposition.
- The dependent-arising analyses matter because the discourse works backward
  through the chain, forcing each link to be read as something discerned with
  its origin and quenching.
- The outflow close matters because ignorance and outflows condition each other
  in this analytical surface, while MN 2 controls the practical methods for
  restraining and abandoning outflows.

## Editorial Presentation

- The main translation file uses section headings so the long sequence can
  function as a study text.
- Those headings are editorial aids, not claims that such headings stand in the
  root text itself.
- The repeated question "might there be another way" is translated fully at
  the first recurrence and then summarized where the root abbreviates.
- The path list is written out where it anchors a major section and kept
  compact where repeating it would obscure the analytical movement.

## Next Refinement Areas

- If more analytical right-view texts are translated, the repo may want a
  narrow phrase record for the opening `right view, view made direct, verified
  confidence` formula.
- If later texts pressure the root-family lists, the repo may want a generated
  ethical-course control sheet tying the ten unwholesome and wholesome items to
  their term records.
- If future dependent-arising surfaces use the same fourfold analysis pattern,
  a reusable note surface may be worthwhile for `X`, `X-origin`, `X-quenching`,
  and `path leading to X-quenching`.

## Wording Revision: 2026-11-08

- By explicit editorial decision, this translation follows Dhammarato's
  teaching usage, recorded in the
  [talk transcripts profile](../dhammarato-talk-transcripts-profile.md).
- `samādhi` and its compounds now use `unification of mind`, or the compact
  `unification` inside compounds (for example `right unification of mind`,
  `born of unification`), in place of `composure`.

## Edition Status

- This companion now supports the first stable study edition of the repo's
  MN 9 translation surface.
- Future revisions should be driven by source-audit gains, term-policy
  expansion, or real readability improvements, not routine wording churn.

## Wording Revision: 2026-12-20

- These changes apply the [December 2026 house term decisions](../house-term-decisions-2026-12.md).
- `samādhi` is `collectedness` (`right collectedness`, `born of collectedness`, `the collectedness awakening factor`), and `samāhita` is `collected`, in place of `unification of mind` and `unified`. The earlier wording notes above record the previous choice.
`saḷāyatana` now reads `six sense gates` in place of `six fields of experience` or `six sense fields`; the internal bases are the eye gate, ear gate, and so on. The outer side keeps `external sense fields`, and `sense doors` stays. This follows the December 2026 house term decisions (docs/house-term-decisions-2026-12.md) and replaces the earlier wording recorded above where they conflict.
Lower-case `dhamma` now reads `thing` and `dhammas` and `phenomena` read `things` ("All things are not-self", "observing things among things"); `Dhamma` with a capital (reality, the teaching, the Dhamma eye, a Dhamma exposition, the refuge) stays. This follows the December 2026 house term decisions (docs/house-term-decisions-2026-12.md) and replaces the earlier wording recorded above where they conflict.

## Source Check and Wording Revision: 2026-12-25

- Every sentence was compared with the Chaṭṭha Saṅgāyana text. Everything the
  Pali says is now said in full, also where the printed Pali has `…pe…`.
- Each of the sixteen ways to right view now has the full question and the full
  answer. The earlier version gave the frame once for twelve links and added
  `The same right-view frame applies` in its own words.
- `Amoha` is `non-delusion`. It had been `clarity`.
- `Kāyasaṅkhāra`, `vacīsaṅkhāra`, and `cittasaṅkhāra` are `what puts the body
  together`, `what puts speech together`, and `what puts the heart together`, as
  in SN 12.2. This text had `mental putting things together` for the heart.
- `Veramaṇī` is `refraining from`. A noble disciple is `they`.

## Readability Review

- Standard: `plain-english-v1`
- Status: `provisional`
- Review result: the bhikkhus' request and the repeated `another way`
  question-and-answer movement now sound like a live exchange; the analytical
  order, root lists, dependent-arising sequence, and repeated right-view frame
  remain intact.
- Governed wording left unchanged: `whose view has become direct` and the
  repeated liberation refrain remain controlled formula language and were not
  paraphrased for local smoothness.
- Source check, 2026-12-25: complete; every sentence was compared with the VRI
  text, and the changes are listed in the section dated that day. This is not a
  source-fidelity sign-off, which is still pending.
- Automated governance review: complete; the full repository verification suite
  passed on 2026-12-25.
- Human read-aloud usability review: pending.
- Newcomer comprehension review: pending.

This surface remains provisional until the human reviews are recorded.
