# MN 18 Translation Notes

This document is the companion rationale for
[MN 18: Madhupiṇḍika Sutta](mn18-madhupindika-sutta.md). The main translation
is the primary study surface; this file records debated translation choices,
source-audit calls, and edition notes that govern it.

## Source Base

- First draft made from: the Pali text of MN 18 as segmented in SuttaCentral's
  Bilara data.
- Source check, 2026-12-25: the Pali text of MN 18 in the Chaṭṭha Saṅgāyana
  edition (VRI, Majjhimanikāya, Mūlapaṇṇāsapāḷi), read through
  `scripts/vri_source.py`. 1,441 Pali words.
- Control surface: the repository's current term policy, especially
  `phassa`, `vedanā`, `saññā`, `sañjānāti`, `vitakka`, `papañca`,
  `papañcasaññāsaṅkhā`, `viññāṇa`, `anusaya`, `kāma`, `bhava`, and `nidāna`.
- Working method: the summary line, the six-door explanatory sequence, and the
  designation sequence are governed together so the sutta reads as one
  practical pattern instead of a set of disconnected doctrinal snippets.

## Governing Decisions

- `Madhupiṇḍika` is rendered `Honey Ball` in the title because the final simile
  is kept close to the source image rather than flattened into a generic sweet
  metaphor.
- `phassa` remains `contact`.
- `vedanā` remains `feeling`.
- `saññā` remains `recognition`, and `sañjānāti` remains `recognizes`.
- `vitakka` remains `thinking`.
- `papañca` remains `proliferation`.
- `papañcasaññāsaṅkhā` is governed here as
  `recognitions and notions of proliferation`.
- `viññāṇa` remains `knowing`, including `eye-knowing` and `mind-knowing`.
- `dhamma` remains untranslated where the English would otherwise force a
  premature narrowing.
- The `paññatti` sequence is rendered with explicit designation-language:
  `it is possible to designate ...`.

## Re-audit Calls

- Daṇḍapāṇi's opening question is kept short and source-facing:
  `What does the renunciant say? What does he declare?` The reply is not recast
  as a modern doctrinal platform statement.
- `saññā nānusenti` in the opening exchange is rendered with underlying
  recognition-language rather than turned into opinion-language or abstract
  cognition-language.
- `bhavābhave vītataṇhaṁ` is rendered with becoming-language rather than
  imported rebirth rhetoric. The line stays open to the repo's broader
  practical handling of `bhava`.
- `ettha ce natthi abhinanditabbaṁ abhivaditabbaṁ ajjhositabbaṁ` is rendered
  `if there is nothing there to delight in, to affirm, or to grasp`.
  The point is not merely emotional liking. The line marks a practical cut in
  the movement into appropriation and proliferation.
- `cakkhuñca paṭicca rūpe ca uppajjati cakkhuviññāṇaṁ` is rendered
  `dependent on eye and visible forms, eye-knowing arises` so the eye-door
  formula stays aligned with the repository's current `rūpa` policy for
  sense-field contexts.
- `yatonidānaṁ ... papañcasaññāsaṅkhā samudācaranti` is governed by the new MN
  18 phrase records rather than left as a document-local improvisation.
- The six-door sequence keeps the full repo chain visible:
  `contact -> feeling -> recognition -> thinking -> proliferation`.
  This is one of the most important reasons the sutta matters in this
  repository.
- The `paññatti` sequence is not recast as `evidence of` or `concept of`.
  This edition keeps the source-facing designation force visible even though it
  reads a little more technically in English.
- The middle four sense-door repetitions are compacted once the eye pattern is
  fully established and before the mind pattern is restated in full.

## Practice Clarifications

- This edition does not treat MN 18 as an abstract theory of concept
  formation. It is handled as a practical discourse about how trouble spreads
  through the lived sense process.
- The key point is not only that one recognizes. The discourse shows how
  recognition becomes thinking, and how thinking can become proliferation.
- The summary line is therefore not handled as a condemnation of all thinking.
  It is about what happens when the process is fed rather than understood.
- The line about there being nothing to delight in, affirm, or grasp
  is a practical stopping point, not an ornamental doctrinal slogan.
- The six-door treatment matters because the process is not confined to visual
  thought. The same structure applies across the whole field of contact.
- Mahākaccāna's explanation is also why the repo now treats `papañca` and
  `papañcasaññāsaṅkhā` as governed translation objects rather than leaving them
  as thin glossary residues.

## Editorial Presentation

- The main translation file uses section headings so the discourse can function
  as a study text.
- Those headings are editorial aids, not claims that such headings stand in
  the root text itself.
- Repeated sense-door material is partly compacted for readability once the
  governing pattern has been made explicit.
- This companion file should preserve rationale for contested renderings,
  source-audit judgments, and future edition decisions rather than restating
  the entire main text.

## Next Refinement Areas

- If MN 18 becomes a wider control passage for sense-process and proliferation
  work, consider adding governed records for the `paññatti` family rather than
  leaving that terminology document-local.
- The linked
  [MN 1 / MN 18 / MN 148 surface brief](../mn1-mn18-mn148-linked-surface-brief.md)
  now makes the `papañca` / `maññati` / `upādāna` surface explicit. If the
  family needs finer term-by-term explanation later, expand that brief rather
  than re-solving it locally.
- Use this stabilized MN 18 surface as a direct lead-in to MN 148 and the
  linked brief, where `phassa`, `vedanā`, and the six fields become even more
  explicit.

## Edition Status

- This companion now supports the first stable study edition of the repo's
  MN 18 translation surface.
- Future revisions should be driven by source-audit gains, term-policy
  expansion, or real readability improvements, not routine wording churn.

## Wording Revision: 2026-12-20

- These changes apply the [December 2026 house term decisions](../house-term-decisions-2026-12.md).
Lower-case `dhamma` now reads `thing` and `dhammas` and `phenomena` read `things` ("All things are not-self", "observing things among things"); `Dhamma` with a capital (reality, the teaching, the Dhamma eye, a Dhamma exposition, the refuge) stays. This follows the December 2026 house term decisions (docs/house-term-decisions-2026-12.md) and replaces the earlier wording recorded above where they conflict.

## Source Check and Wording Revision: 2026-12-25

- Every sentence was compared with the Chaṭṭha Saṅgāyana text. Everything the
  Pali says is now said in full, also where the printed Pali has `…pe…`.
- The passages that the earlier version reported in a few words are now said in
  full: the Buddha tells the bhikkhus about Daṇḍapāṇi, the bhikkhus repeat the
  summary to Mahākaccāna and to the Buddha, Mahākaccāna praises the Buddha, and
  the bhikkhus answer him.
- The six sense gates are each written out. The earlier version said `The same
  pattern applies` for four of them.
- `Paṭighānusaya` is `the underlying tendencies to resistance`. It had been
  `aversion`, which is the word for `dosa`.
- `Sugata` is `Sugata`. It had been `Fortunate One`. `Pāpakā akusalā` is
  `harmful, unwholesome`.
- `Paññatti` is `what is called`, and `paññāpessati` is `point out`. They had
  been `designate`.

## Stock Wording: 2026-12-25

- One wording was chosen for each stock phrase and used in every text. Where an
  earlier decision in this file quotes a wording that is listed here as changed,
  this section replaces it.
- `alms round` is now `almsround`.

## Readability Review

- Standard: `plain-english-v1`
- Status: `provisional`
- Review result: Daṇḍapāṇi's exchange now uses concrete actions and an explicit
  subject, while Mahākaccāna's instruction and the honey-ball image are easier
  to hear; the six-door sequence and positive/negative designation contrast
  remain intact.
- Governed wording left unchanged: `recognitions and notions of proliferation
  sweep over a person` and the repeated `possible to designate` sequence
  remain controlling phrase language rather than local paraphrase targets.
- Source check, 2026-12-25: complete; every sentence was compared with the VRI
  text, and the changes are listed in the section dated that day. This is not a
  source-fidelity sign-off, which is still pending.
- Automated governance review: complete; the full repository verification suite
  passed on 2026-12-25.
- Human read-aloud usability review: pending.
- Newcomer comprehension review: pending.

This surface remains provisional until the human reviews are recorded.
