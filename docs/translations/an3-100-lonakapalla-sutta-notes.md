# AN 3.100 Translation Notes

This document is the companion rationale for
[AN 3.100: Loṇakapalla Sutta](an3-100-lonakapalla-sutta.md). The main
translation is the primary study surface; this file records debated
translation choices, source-audit calls, and edition notes that govern it.

## Source Base

- Primary source: the Pali text of AN 3.100 in the Chaṭṭha Saṅgāyana edition
  (VRI, Aṅguttaranikāya, Tikanipātapāḷi), read through
  `scripts/vri_source.py`. 822 Pali words.
- **The edition repeats one paragraph.** After the coin simile and its
  application, the description of the developed person stands once more on
  its own before the sheep simile begins. The English keeps it rather than
  silently dropping it.
- `Navamaṁ` is rendered `The ninth discourse is finished.`
- Control surfaces: MN 135 for `kamma`, `vipāka`, and `niraya`; Dhp 1-20 for
  `pāpa` as `harm`; MN 128 for `appamāṇa`; the `kamma`, `vipāka`, `pāpa`,
  `dukkha`, `sīla`, `citta`, `paññā`, `appamāṇa`, and `brahmacariya`
  records.

## Governing Decisions

- **The opening contrast.** `yathā yathāyaṁ puriso kammaṁ karoti tathā
  tathā taṁ paṭisaṁvediyati` is `However a person does an action, that is
  how they experience it`: an exact, one-for-one return. `yathā yathā
  vedanīyaṁ ayaṁ puriso kammaṁ karoti tathā tathāssa vipākaṁ
  paṭisaṁvediyati` is `However a person does an action that is to be felt,
  that is how they experience its result`: the result depends on how the
  action comes to be felt. The first makes the holy life pointless; the
  second leaves room for it.
- `brahmacariyavāso` is `living the holy life`. `okāso na paññāyati sammā
  dukkhassa antakiriyāya` is `there would be no opportunity for rightly
  making an end of dissatisfaction`.
- **`pāpakamma` is `harmful action`,** from `pāpa` `harm` and `kamma`
  `action`. `appamattaka` is `small`. `niraya` is `a hell realm`, as in
  MN 135.
- `diṭṭhadhammavedanīya` is `is felt in this very life`. `nāṇupi khāyati,
  kiṁ bahudeva` is `not even a little of it appears later, let alone much`.
- **The two kinds of person.** `abhāvitakāyo abhāvitasīlo abhāvitacitto
  abhāvitapañño` is `undeveloped in body, undeveloped in habits, undeveloped
  in heart, and undeveloped in discernment`, and the reverse for `bhāvita`.
  `paritto appātumo appadukkhavihārī` is `limited, small in character, and
  live with dissatisfaction over small things`. `aparitto mahatto
  appamāṇavihārī` is `not limited, … great in character, and … live in the
  measureless`.
- `loṇakapalla` is `a crystal of salt`, and `udakamallaka` `a small cup of
  water`. `loṇaṁ … apeyyaṁ` is `salty and undrinkable`.
- `aḍḍhakahāpaṇa` is `half a coin`, `kahāpaṇa` `one coin`. `bandhanaṁ
  nigacchati` is `is thrown into prison`.
- `orabbhiko vā urabbhaghātako vā` is `a sheep dealer or a butcher of
  sheep`. `hantuṁ vā bandhituṁ vā jāpetuṁ vā yathāpaccayaṁ vā kātuṁ` is
  `kill them, tie them up, fine them, or do to them as they please`.
  `pañjalika` is `his palms joined`, and `mārisa` `sir`.

## Practice Clarifications

- The sutta does not say that a developed person escapes the results of
  harm. It says the same small harm weighs very differently on a large,
  developed heart than on a small, undeveloped one.
- It pairs with MN 135: MN 135 says actions shape lives; AN 3.100 says the
  shape of the life also shapes how actions come back.

## Readability Review

- Standard: `plain-english-v1`
- Status: `provisional`
- Source check: drafted against the VRI text; every sentence is rendered,
  including the repeated paragraph.
- Automated governance review: complete; the full repository suite passed on
  2026-12-20.
- Human read-aloud usability review: optional, not recorded.
- Newcomer comprehension review: optional, not recorded.

## Wave 18 Role

AN 3.100 is the sixth Wave 18 queue item. It answers the question newcomers
ask after MN 135, and it joins reading set 2 after MN 135.
