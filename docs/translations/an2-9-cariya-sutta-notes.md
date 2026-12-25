# AN 2.9 Translation Notes

This document records the source and editorial decisions for
[AN 2.9: Cariya Sutta](an2-9-cariya-sutta.md).

## Source Base

- First draft made from: SuttaCentral Bilara Mahāsaṅgīti root text, segment IDs
  `an2.9:1.1`–`an2.9:1.7`, stored in the bundled
  `.bilara-cache/an2.1-10_root-pli-ms.json` file.
- Source check, 2026-12-25: the Pali text of AN 2.9 in the Chaṭṭha Saṅgāyana
  edition (VRI, Aṅguttaranikāya, Dukanipātapāḷi), read through
  `scripts/vri_source.py`. 65 Pali words.
- The six substantive Pali segments contain 63 words. The prior roadmap's
  843-word figure counted the entire AN 2.1–10 bundle rather than AN 2.9.
- The Mahāsaṅgīti root title is `Cariyasutta`. Some English editions call the
  text `Lokapāla Sutta`, "Guardians of the World," after its opening formula.

## Governing Decisions

- `hiri` is `conscience`: the inward ethical response that recoils from an
  action because it would violate one's integrity. It is not guilt or toxic
  shame.
- `ottappa` is `moral caution`: alertness to the harm and consequences of an
  unwholesome action. It is not ordinary fear.
- The pair `hirī ca ottappañca` is therefore `conscience and moral caution`,
  matching the two governed major records and the revised compound record.
- `dve dhammā sukkā lokaṁ pālenti` is `two bright qualities protect the
  world`. `Bright` preserves the text's contrast with dark qualities in the
  preceding discourse; `protect` keeps the active social function.
- `nayidha paññāyetha` literally says that the listed relationships would no
  longer be recognized or distinguished. `People would stop respecting even
  the most basic sexual boundaries` states what the surrounding family list
  and animal comparison are doing rather than leaving a newcomer to infer it.
- `sambhedaṁ loko agamissa` is `the world would lose all sexual boundaries`.
  The line is not a general claim about disorder: the examples before and
  after it specifically concern sexual relationships.
- The ancient list is male-addressed and names a mother, mother's sister,
  uncle's wife, teacher's wife, and the wife of a respected person. The
  translation keeps that historical shape. The reader introduction explains
  the broader ethical point without silently rewriting the list.

## Source Check: 2026-12-25

- Every sentence was compared with the Chaṭṭha Saṅgāyana text. Nothing is
  missing and nothing is added. The wording did not change.
- `Nayidha paññāyetha` is still freer than the Pali, for the reason given in
  Governing Decisions.

## Readability Review

- Standard: `plain-english-v1`
- Status: `provisional`
- Source-fidelity review: pending. A sign-off dated 2026-08-24 could not be tied
  to the published body and no longer counts; see
  `reviews/newcomer-review-ledger.json`.
- Automated governance review: complete; all 507 tests and the full repository
  suite passed on 2026-08-24.
- Human read-aloud usability review: complete for the published body
  (2026-09-17); see `reviews/newcomer-review-ledger.json`.
- Newcomer comprehension review: pending.

This surface remains provisional until the human reviews are recorded.
