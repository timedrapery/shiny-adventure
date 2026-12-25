# MN 41 Translation Notes

This document is the companion rationale for
[MN 41: Sāleyyaka Sutta](mn41-saleyyaka-sutta.md). The main translation is
the primary study surface; this file records debated translation choices,
source-audit calls, and edition notes that govern it.

## Source Base

- Primary source: the Pali text of MN 41 in the Chaṭṭha Saṅgāyana edition
  (VRI, Majjhimanikāya, Mūlapaṇṇāsapāḷi), read through `scripts/vri_source.py`.
  1,295 Pali words.
- Source check, 2026-12-25: the Pali text of MN 41 in the Chaṭṭha Saṅgāyana
  edition (VRI, Majjhimanikāya, Mūlapaṇṇāsapāḷi), read through
  `scripts/vri_source.py`. 1,295 Pali words.
- The edition abbreviates two runs of rebirths with `…pe…`: the well-to-do
  brahmins and householders, and the deva realms from the Thirty-Three to
  the base of neither-recognition-nor-non-recognition. The English keeps
  each abbreviation as an ellipsis.
- `Sāleyyakasuttaṁ niṭṭhitaṁ paṭhamaṁ` is rendered `The first discourse is
  finished.`
- Control surfaces: DN 2 for the Buddha's qualities and for the speech
  trainings; MN 117 for wrong view and right view; DN 16 for the rebirth
  destinations; MN 99 for the refuge formula; AN 3.88 for the outflows
  formula; AN 11.12 and AN 11.9 for the deva realms and formless bases.

## Governing Decisions

- **`dhammacariyā samacariyā` is `conduct in line with the Dhamma, balanced
  conduct`; `adhammacariyā visamacariyā` is `conduct contrary to the Dhamma,
  unbalanced conduct`.** `sama` and `visama` are level and uneven ground. The
  English keeps the pair and repeats it as often as the Pali does.
- `gahapatayo` is `householders`; the group is `the brahmins and householders
  of Sālā`. They address the Buddha as `bho Gotama`, `Master Gotama`, as in
  MN 99.
- The ten courses of action use their records: `pāṇātipāta` `taking life`,
  `adinnādāna` `taking what is not given`, `kāmesu micchācāra` `sexual
  misconduct`, `musāvāda` `false speech`, `samphappalāpa` `idle chatter`, and
  `abhijjhā` `coveting`. `pisuṇā vācā` and `pharusā vācā` are `divisive
  speech` and `harsh speech`, as in DN 2 and MN 117.
- The descriptions of right speech follow DN 2 wherever the Pali is the same.
  DN 2 describes a bhikkhu's conduct; MN 41 gives it to householders.
- **The list of protected women is kept as it stands.** It defines sexual
  misconduct by who is under someone's protection, including `dhammarakkhitā`,
  `protected by the Dhamma`, and `saparidaṇḍā`, `whose violation carries a
  penalty`. `mālāguḷaparikkhittā` is `garlanded as a sign of betrothal`. The
  English does not modernize the frame.
- `asamādhisaṁvattanikā` is `not leading to collectedness`, using the
  house rendering of `samādhi`.
- `ime sattā averā abyābajjhā anīghā sukhī attānaṁ pariharantu` is `May these
  beings live happily, free of enmity, free of affliction, and free of
  trouble!`
- **Wrong view and right view are copied from MN 117.**
- `khattiyamahāsālā`, `brāhmaṇamahāsālā`, and `gahapatimahāsālā` are
  `well-to-do aristocrats`, `brahmins`, and `householders`.
- The sense-sphere deva realms follow AN 11.12: the Four Great Kings, the
  Thirty-Three, Yāma, the Contented, those Delighting in Creation, those who
  Control What Others Create, and Brahmā's company. The radiance and beauty
  realms are given in English. The five Pure Abodes (Aviha, Atappa, Sudassa,
  Sudassī, Akaniṭṭha) keep their Pali names. The formless bases follow
  AN 11.9.
- The final wish follows AN 3.88: `with the wearing away of the outflows …
  release of heart and release through discernment, both free of outflows`.

## Practice Clarifications

- The question is about rebirth, but the answer is about daily life. Seven of
  the ten courses of action are things anyone can see a person do or say.
- The ten courses run from the coarse to the subtle: from killing, to idle
  talk, to a wish in the mind, to a view about whether actions matter at all.
- The same conduct that leads to a good rebirth can, if someone wishes, carry
  them to the ending of the outflows. The discourse does not set ethics and
  liberation apart.

## Source Check and Wording Revision: 2026-12-25

- The passages that the Pali abbreviates or that the English had shortened are
  now written out in full: each of the twenty-seven kinds of rebirth has its own
  paragraph. This replaces the earlier decision to give them in lists.
- `Khattiyamahāsāla` is `wealthy notables of the ruling nobles`, from the
  records of `khattiya` and `mahāsāla`. It had been `well-to-do aristocrats`.
- The formless spheres are `sphere of boundless space`, `sphere of boundless
  knowing`, `sphere of nothingness`, and `sphere of
  neither-recognition-nor-non-recognition`, as in the other texts.
- The sentence on the realized world and the last wish follow the wording that
  DN 2 and MN 27 use.

## Stock Wording: 2026-12-25

- One wording was chosen for each stock phrase and used in every text. Where an
  earlier decision in this file quotes a wording that is listed here as changed,
  this section replaces it.
- Stock sentences that other texts share now have the same words here, such as
  the greeting, the leave-taking, and the sentences on realization.

## Readability Review

- Standard: `plain-english-v1`
- Status: `provisional`
- Source check: drafted against the VRI text; every sentence of the
  discourse is rendered, keeping the edition's abbreviations.
- Source check, 2026-12-25: complete; every sentence was compared with the VRI
  text, and the changes are listed in the section dated that day. This is not a
  source-fidelity sign-off, which is still pending.
- Automated governance review: complete; the full repository suite passed on
  2026-12-25.
- Human read-aloud usability review: optional, not recorded.
- Newcomer comprehension review: optional, not recorded.

## Wave 16 Role

MN 41 is the seventh Wave 16 queue item. It gives the ten courses of action in
full, for householders, and joins the conduct texts in reading set 2 after
AN 8.39.

## Wording Revision: 2026-12-20

- Before publication, this text took the December 2026 house term decisions
  (docs/house-term-decisions-2026-12.md): `release of heart` for
  `cetovimutti`, `holy life` for `brahmacariya`, `collectedness` for
  `samādhi`, `care` for `anukampā`, and `base of infinite knowing` for
  `viññāṇañcāyatana`. They replace any earlier wording recorded above where
  they conflict.
