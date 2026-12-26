# SN 12.2 Translation Notes

This document is the companion rationale for
[SN 12.2: Paṭiccasamuppāda-vibhaṅga Sutta](sn12-2-paticcasamuppada-vibhanga-sutta.md).
The main translation is the primary study surface; this file records debated
translation choices, source-audit calls, and edition notes that govern it.

## Source Base

- First draft made from: the Pali text of SN 12.2 as segmented in
  SuttaCentral's Bilara data.
- Source check, 2026-12-25: the Pali text of SN 12.2 in the Chaṭṭha Saṅgāyana
  edition (VRI, Saṃyuttanikāya, Nidānavaggapāḷi), read through
  `scripts/vri_source.py`. 347 Pali words.
- Control surface: the repository's current term policy, especially
  `paticcasamuppada`, `paccaya`, `nirodha`, `avijja`, `sankhara`, `vinnana`,
  `namarupa`, `salayatana`, `phassa`, `vedana`, `tanha`, `upadana`, `bhava`,
  `jati`, `jaramarana`, `asesa-viraga-nirodha`, and the generated
  dependent-arising control sheets.
- Working method: the opening chain, the reverse-order definitions, and the
  closing forward-and-reverse summary are governed together so SN 12.2
  functions as one control passage for the dependent-arising family rather
  than as a loose store of reusable fragments.

## Governing Decisions

- `Paṭiccasamuppāda-vibhaṅga` is rendered `Analysis of Dependent Arising`.
- `paṭiccasamuppāda` remains `dependent arising`.
- `paccaya` remains `condition`. Each forward link is a full sentence, `X is
  the condition for Y.`, and each reverse link is `When X quenches, Y
  quenches.` (ruling of 2026-12-16).
- `saṅkhārā` in the chain remains `putting things together`, not `choices` or
  `volitional formations`.
- `viññāṇa` remains `knowing`.
- `nāmarūpa` remains `name-and-form`.
- `saḷāyatana` remains `six fields of experience`.
- `vedanā` remains `feeling`.
- `taṇhā` remains `ignorant wanting`.
- `upādāna` remains `grasping`.
- `jāti` remains `birth`.
- `nirodha` remains `quenching`, including in the reverse chain and the final
  close.

## Re-audit Calls

- The source abbreviates the later forward and reverse chain with ellipsis.
  This study edition lays both sequences out explicitly because SN 12.2 is now
  a live formula-control surface for the repository.
- `dukkhakkhandha` is rendered `this whole heap of dissatisfaction`, aligned
  with the existing `paticcasamuppada` headword example and with the repo's
  `dukkha` policy.
- The `jātipaccayā jarāmaraṇaṁ ...` line keeps `birth` rather than narrowing
  to `rebirth`, in line with the current dependent-arising brief.
- The `upādāna` definition uses the governed compound defaults now active in
  the fourfold framework, harmonized on the headword: `grasping at sensuality`, `grasping at views`, `grasping at habits and observances`, and `grasping at self-doctrine`.
- The `taṇhākāyā` list keeps the headword audible as `ignorant wanting` rather
  than reverting to generic craving-language by habit.
- `nāma` is rendered as `feeling, recognition, intention, contact, and
  attention` so the line stays aligned with the current `vedana`, `sanna`,
  `cetana`, `phassa`, and `manasikara` entries.
- `cattāro mahābhūtā` is rendered `the four great elements`, using the current
  repo term without importing heavier scholastic phrasing.
- The reverse chain keeps the compact `with the quenching of X, the quenching
  of Y` pattern so the nirodha-family wording does not drift into generic
  cessation-language.

## Practice Clarifications

- This edition does not treat SN 12.2 as a cosmological map detached from
  present experience.
- The discourse is handled as an analysis of the arising and quenching of
  dissatisfaction through lawful conditional process.
- The `phassa -> vedana -> tanha -> upadana` movement remains the practical
  pressure point of the surface and should stay readable as such.
- The reverse-order definitions matter because the discourse does not merely
  state the chain; it tells the reader what the named links mean.
- The closing reverse chain matters because quenching is not an appendix to
  dependent arising. It is built into the same governed process.

## Editorial Presentation

- The main translation file uses section headings so the discourse can
  function as a study text.
- Those headings are editorial aids, not claims that such headings stand in
  the root text itself.
- The opening and closing chain sequences are both kept explicit because this
  sutta is now a primary formula-control passage.
- The numbered families inside the definitions are laid out as lists where
  that improves readability without changing the doctrinal sequence.

## Next Refinement Areas

- With SN 56.11 now live, keep the overlap between this sutta's
  dissatisfaction-origin language and the four-truths control surface aligned.
- When more SN 12 translations land, consider whether the recurrent `there are
  these six classes ...` patterns deserve dedicated phrase records rather than
  remaining governed by the current headwords and translation notes.

## Edition Status

- This companion now supports the first stable study edition of the repo's
  SN 12.2 translation surface.
- Future revisions should be driven by source-audit gains, term-policy
  expansion, or real readability improvements, not routine wording churn.

## Wording Revision: 2026-12-20

- These changes apply the [December 2026 house term decisions](../house-term-decisions-2026-12.md).
- `paṭipadā` now reads `method of practice` everywhere, in place of `path of practice`, `way of practice`, `way leading to`, and `practice leading to`. It is what you do again and again, as often as you remember, once you see the first three noble truths. Where `nirodha` read `cessation` in the four-truths lines, it now reads `quenching`. Earlier notes above keep the older wording as history.
`saḷāyatana` now reads `six sense gates` in place of `six fields of experience` or `six sense fields`; the internal bases are the eye gate, ear gate, and so on. The outer side keeps `external sense fields`, and `sense doors` stays. This follows the December 2026 house term decisions (docs/house-term-decisions-2026-12.md) and replaces the earlier wording recorded above where they conflict.
Lower-case `dhamma` now reads `thing` and `dhammas` and `phenomena` read `things` ("All things are not-self", "observing things among things"); `Dhamma` with a capital (reality, the teaching, the Dhamma eye, a Dhamma exposition, the refuge) stays. This follows the December 2026 house term decisions (docs/house-term-decisions-2026-12.md) and replaces the earlier wording recorded above where they conflict.

## Source Check and Wording Revision: 2026-12-25

- Every sentence was compared with the Chaṭṭha Saṅgāyana text. Everything the
  Pali says is now said in full, also where the printed Pali has `…pe…`.
- The VRI text only names Sāvatthī. `So I heard`, the address to the bhikkhus,
  and the closing lines about the glad bhikkhus are gone, because this discourse
  does not have them.
- `Āyatanānaṃ paṭilābho` is `obtaining of the sense gates`. It had been
  `obtaining of the fields`. `Nibbatti` is new: `coming to be`.
- The three kinds of `saṅkhāra` are `what puts the body together`, `what puts
  speech together`, and `what puts the heart together`, the house terms.
- In the list `soka, parideva, dukkha, domanassa, upāyāsa`, `dukkha` is `pain`,
  because MN 141 defines it there as bodily pain. It had been `dissatisfaction`.
- `Bhikkhus` is back wherever the Buddha says it, and the closing line is
  translated.

## Readability Review

- Standard: `plain-english-v1`
- Status: `provisional`
- Review result: the opening exchange, short definitions, and list structure
  keep the analysis usable when heard; the forward and reverse governed
  chains remain unchanged.
- Source check, 2026-12-25: complete; every sentence was compared with the VRI
  text, and the changes are listed in the section dated that day. This is not a
  source-fidelity sign-off, which is still pending.
- Automated governance review: complete; the full repository verification suite
  passed on 2026-12-25.
- Human read-aloud usability review: pending.
- Newcomer comprehension review: pending.

This surface remains provisional until the human reviews are recorded.
