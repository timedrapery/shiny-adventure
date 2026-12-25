# MN 1 Translation Notes

This document is the companion rationale for
[MN 1: Mūlapariyāya Sutta](mn1-mulapariyaya-sutta.md). The main translation is
the primary study surface; this file records debated translation choices,
source-audit calls, and edition notes that govern it.

## Source Base

- First draft made from: the Pali text of MN 1 in the SuttaCentral / Bilara
  tradition.
- Source check, 2026-12-25: the Pali text of MN 1 in the Chaṭṭha Saṅgāyana
  edition (VRI, Majjhimanikāya, Mūlapaṇṇāsapāḷi), read through
  `scripts/vri_source.py`. 1,306 Pali words.
- Control surface: the repository's current term policy, especially
  `puthujjana`, `sekha`, `arahant`, `tathāgata`, `nibbāna`, `sañjānāti`,
  `jānāti`, `pajānāti`, `yathābhūta-ñāṇadassana`, `pariññā`, `aññā`,
  `asmimāna`, and `yogakkhema`.
- Working method: the discourse is governed as one repeated structural pattern,
  not as a loose list of disconnected cosmological references.

## Governing Decisions

- `Mūlapariyāya` is rendered `The Root Sequence` in the title because the
  discourse works by a repeated root-pattern of recognition, selfing,
  ownership, and delight.
- `sañjānāti` remains `recognizes`.
- `abhijānāti` is now an explicit repo headword governed as `directly knows`.
- In this discourse, the `maññati` family is rendered with explicit
  selfing-language: `thinks of oneself as`, `thinks of oneself in`, `thinks of oneself
  apart from`, and `thinks of ... as 'mine'`.
- `maññati` is now an explicit repo headword governed as `thinks of`, with
  the MN 1 pattern using explicit self-reference and case relations.
- The self-reference in `themselves` is an interpretive addition. The Pali
  does not explicitly supply a self-object in every clause. `Thinks of`
  keeps the English ordinary while the complements express the relations;
  the completed practitioner is not being described as unable to think.
- `sekha` remains `trainee`.
- `pariññā` family language remains governed by `full understanding`.
- `nibbāna` remains untranslated.
- `Tathāgata`, `arahant`, and `buddha` remain untranslated as technical
  titles.

## Re-audit Calls

- The opening object sequence is not treated as a metaphysical system to be
  decoded before the discourse can be read. The governing point is the
  repeated practical movement from recognition into selfing and delight.
- `sañjānāti` and `abhijānāti` are kept distinct in English as `recognizes`
  and `directly knows`, and that distinction is now stabilized in `terms/`.
- The `maññati` lines are not rendered with abstract `conceives` language in
  the main file. This edition keeps the practical self-taking movement more
  explicit because that is what makes the sequence readable as training rather
  than as ontology, and that policy is now stabilized in the `maññati`
  headword and the new MN 1 phrase records.
- `nibbāna` is left untranslated even inside the list. That is deliberate. MN 1
  matters in part because it shows that even nibbāna-language can be taken up
  wrongly by the ordinary person and still remains a field for training in the
  trainee.
- Obscure cosmological names such as `Abhassara`, `Subhakiṇha`, `Vehapphala`,
  and `Abhibhū` are left close to the Pali rather than being over-confidently
  rephrased into unstable English labels.

## Practice Clarifications

- This edition does not treat MN 1 as a discourse about cataloging worlds. It
  is handled as a discourse about how appropriation spreads across whatever is
  taken up.
- The ordinary person does not merely have wrong theories. The discourse shows
  a live movement of recognition, selfing, possession, and delight.
- The trainee section is crucial because the wording stays prohibitive: the
  trainee still has work to do and should not keep feeding that movement.
- The arahant sections show the same field without appropriation or delight.
  The repeated secondary reasons about lust, aversion, and delusion are kept
  explicit because they prevent the discourse from becoming a merely
  intellectual correction.
- The last line matters. The bhikkhus do not delight in the Buddha's words.
  This edition preserves that ending plainly rather than softening it away.

## Editorial Presentation

- The main translation file uses section headings so the discourse can function
  as a study text.
- Those headings are editorial aids, not claims that such headings stand in
  the root text itself.
- The ordinary-person and trainee movements are laid out in full because they
  establish the exact governing pattern.
- The later formally parallel movements are compacted once the English pattern
  is fully clear, so the study text stays readable without pretending that the
  repeated logic has changed.

## Next Refinement Areas

- The linked
  [MN 1 / MN 18 / MN 148 surface brief](../mn1-mn18-mn148-linked-surface-brief.md)
  now gives a translator-facing control note on `maññati`, `papañca`,
  `upādāna`, and related selfing pressure. If MN 1 becomes a wider control
  passage later, expand that brief into a fuller term-family note.
- Use the now-stabilized `sañjānāti` / `abhijānāti` / `maññati` pattern as a
  direct support surface for MN 18 and the linked brief.

## Wording Revision: 2026-11-04

- By explicit editorial decision, the maññati family now uses `thinks of`
  throughout the ordinary-person, trainee, and completed-practitioner patterns.
- The term record, three formula records, and linked control surfaces follow
  the same wording. The self-reference remains an explicit interpretation.

## Edition Status

- This companion now supports the first stable study edition of the repo's
  MN 1 translation surface.
- Future revisions should be driven by source-audit gains, term-policy
  expansion, or real readability improvements, not routine word swapping.

## Wording Revision: 2026-12-20

- These changes apply the [December 2026 house term decisions](../house-term-decisions-2026-12.md).
- `brahmacariya` now reads `holy life`, in place of `spiritual life`: what is more holy than to see dissatisfaction and bring it to an end? `Celibate life` stays where the Pali means abstaining from sex. Earlier notes above keep the older wording as history.

## Source Check and Wording Revision: 2026-12-25

- Every sentence was compared with the Chaṭṭha Saṅgāyana text. Everything the
  Pali says is now said in full, also where the printed Pali has `…pe…`.
- All eight sections now go through all twenty-four things. The earlier version
  wrote out two sections and used `the same pattern applies` for the other six.
- The lines that end each section in the VRI text are translated.
- `Bhava` … `bhūtassa jarāmaraṇaṃ` is `for whoever has come to be there is aging
  and dying`.
- `Rāga` is `passion`. It had been `lust`. `Viññāta` is `the known`. It had been
  `the cognized`.
- `Ābhassara`, `Subhakiṇha`, and `Vehapphala` are `the devas of Streaming
  Radiance`, `the devas of Full Beauty`, and `the devas of Abundant Fruit`, as
  in MN 41.

## Readability Review

- Standard: `plain-english-v1`
- Status: `provisional`
- Review result: the opening instruction now lands as separate spoken moves,
  and a broken subject-verb sequence in the arahant section has been repaired;
  the self-taking pattern, sequence, and intentional repetition remain intact.
- Governed wording left unchanged: `sphere of
  neither-recognition-nor-non-recognition` and the full-understanding refrains
  must be revised through their controlling records, not on MN 1 alone.
- Source check, 2026-12-25: complete; every sentence was compared with the VRI
  text, and the changes are listed in the section dated that day. This is not a
  source-fidelity sign-off, which is still pending.
- Automated governance review: complete; the full repository verification suite
  passed on 2026-12-25.
- Human read-aloud usability review: pending.
- Newcomer comprehension review: pending.

This surface remains provisional until the human reviews are recorded.
