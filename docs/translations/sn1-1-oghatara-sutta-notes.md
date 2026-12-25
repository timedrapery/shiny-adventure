# SN 1.1 Translation Notes

This document records the source and editorial decisions for
[SN 1.1: Oghataraṇa Sutta](sn1-1-oghatara-sutta.md).

## Source Base

- Primary source: SuttaCentral Bilara Mahāsaṅgīti root text, segment IDs
  `sn1.1:1.1`–`sn1.1:3.4`, stored in
  `.bilara-cache/sn1.1_root-pli-ms.json`.
- Source check, 2026-12-25: the Pali text of SN 1.1 in the Chaṭṭha Saṅgāyana
  edition (VRI, Saṃyuttanikāya, Sagāthāvaggapāḷi), read through
  `scripts/vri_source.py`. 103 Pali words.
- Canonical reader source: <https://suttacentral.net/sn1.1/pli/ms>.
- Comparison reference: Bhikkhu Sujato's published English translation in
  SuttaCentral's Bilara data.
- The source contains 97 Pali words.
- The title `Oghataraṇasutta` means "The Discourse on Crossing the Flood."

## Governing Decisions

- `ogha` is `flood` and `oghaṃ atari` is `crossed over the flood`. The text
  depends on the physical image—sinking, being swept away, and crossing—so it
  is not flattened into generic language about escaping suffering.
- `tarati` and `tiṇṇa` stay distinct. The dialogue uses the crossing verb;
  the closing verse uses the completed form for having crossed over the
  world's entanglement.
- `appatiṭṭha` can suggest not standing, not stopping, or finding no fixed
  foothold. `Without standing still` is selected because the explanation
  immediately says, `When I stood still, I sank.`
- `anāyūha` can suggest not striving, forcing, struggling, or swimming
  forward. `Without struggling` keeps the practical tension audible, and the
  explanation immediately says, `When I struggled, I was swept away.`
- Together, those words do not recommend passivity. The passage rules out
  both freezing in place and forceful struggle. It leaves their relationship
  as a paradox rather than supplying a technical method not stated in the
  source.
- `mārisa` and `āvuso` are both rendered with ordinary friend-language in
  this short exchange. English has no natural way to preserve the difference
  between the deity's respectful address and the Buddha's familiar response
  without making the dialogue sound ceremonial.
- `brāhmaṇa` is `brahmin`. Here it is an ideal title for the Buddha as one
  who has completed the path, not a reference to hereditary caste.
- `parinibbutaṃ` is `has reached complete quenching`. The deity is looking at
  and speaking with the living Buddha, so the participle cannot name final
  nibbāna at death. This extends the present-life context rule already made
  explicit by AN 3.69.
- `tiṇṇaṃ loke visattikaṃ` is `they have crossed over the world's
  entanglement`, matching the governed `visattikā` phrase already used in MN
  26. The sticky entanglement is what has been crossed, not another name for
  the flood itself.
- The source does not define the flood in this discourse. The newcomer
  introduction therefore describes its function—something that overwhelms
  and carries a person along—without reducing it to one later doctrinal list.
- `padakkhiṇaṃ katvā` is `circled him clockwise`, a concise description of
  the ancient gesture of respect before the deity vanishes.

## Source Check and Wording Revision: 2026-12-25

- Every sentence was compared with the Chaṭṭha Saṅgāyana text.
- The opening is `So I heard`, and the deity's approach is told step by step, as
  in the Pali.
- `Friend` is back in each part of the Buddha's answer.
- `Padakkhiṇaṃ katvā` is `walked around him with his right side toward him`, the
  shared house wording. It had been `circled him clockwise`.

## Readability Review

- Standard: `plain-english-v1`
- Status: `provisional`
- Source-fidelity check: made while drafting, against the cited segmented
  Pali. This was not an independent sign-off, and none is recorded in
  `reviews/newcomer-review-ledger.json`.
- Source check, 2026-12-25: complete; every sentence was compared with the VRI
  text, and the changes are listed in the section dated that day. This is not a
  source-fidelity sign-off, which is still pending.
- Automated governance review: complete; all 507 tests and the full repository
  suite passed on 2026-12-25.
- Human read-aloud usability review: pending.
- Newcomer comprehension review: pending.

This surface remains provisional until the human reviews are recorded.
