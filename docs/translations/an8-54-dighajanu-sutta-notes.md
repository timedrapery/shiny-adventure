# AN 8.54 Translation Notes

This document is the companion rationale for
[AN 8.54: Dīghajāṇu Sutta](an8-54-dighajanu-sutta.md). The main translation
is the primary study surface; this file records debated translation choices,
source-audit calls, and edition notes that govern it.

## Source Base

- First draft made from: the Pali text of AN 8.54 as segmented in
  SuttaCentral's Bilara data (`an8.54:1.1` to `an8.54:18.5`), fetched from the
  upstream Bilara root and matching its hash in `reviews/source-pins.json`.
- Source check, 2026-12-25: the Pali text of AN 8.54 in the Chaṭṭha Saṅgāyana
  edition (VRI, Aṅguttaranikāya, Aṭṭhakanipātapāḷi), read through
  `scripts/vri_source.py`. 648 Pali words.
- Control surfaces: SN 45.2 for `kalyāṇamittatā`; AN 3.65 for `hitāya
  sukhāya` in lay teaching; SN 48.10 and AN 5.14 for the confidence and
  discernment definitions; AN 8.39 for the five precepts; AN 11.12 for the
  generosity formula; Dhp 21-32 for `appamatta`.
- Working method: two sets of four, each named and then defined, with the
  reservoir simile in the middle and closing verses. The source abbreviates
  the epithets and the five precepts (`…pe…`); the study edition writes both
  out.

## Governing Decisions

- `diṭṭhadhammahitāya diṭṭhadhammasukhāya` and `samparāyahitāya
  samparāyasukhāya` are `welfare and happiness in this life` and `welfare and
  happiness in the life to come`. `sukha` is `happiness` here, as in AN
  3.65's lay teaching, not the governed `satisfaction`: the householder is
  asking about a good life, and `satisfaction in this life` would narrow it.
  This is document-local.
- `kulaputta` is `a son of good family`. The record's `good-family son` is
  kept in sense; the word order reads as English.
- `Byagghapajja` (`Tiger's Path`) is Dīghajāṇu's clan name, used by the
  Buddha as a form of address. It is kept as a name.
- `uṭṭhānasampadā` is `accomplishment in initiative`; `uṭṭhāna` is getting up
  and getting on with it. `ārakkhasampadā` is `accomplishment in protection`,
  and `samajīvitā` is `balanced living`.
- `kalyāṇamittatā` is `good friendship`, as in SN 45.2. In the drains and
  inlets, `pāpamitto pāpasahāyo pāpasampavaṅko` is `bad friends, bad
  companions, and bad associates`, and `kalyāṇamitto kalyāṇasahāyo
  kalyāṇasampavaṅko` is `good friends, good companions, and good associates`.
  `pāpamitta` keeps its record, `bad friend`.
- `itthidhutto, surādhutto, akkhadhutto` is `chasing women, drinking,
  gambling`.
- `udumbarakhādī` is `like someone eating figs`: shaking a fig tree for one
  fig and letting the rest fall. `ajeṭṭhamaraṇaṁ marissati` is `will die like
  a starving man`, following the usual reading.
- The confidence definition follows SN 48.10 and AN 5.14, with the epithets
  written out. The conduct definition writes out the five precepts in AN
  8.39's wording, compressed into one sentence.
- The generosity formula follows AN 11.12: `free from the stain of
  stinginess. ... freely generous, openhanded, glad to let go, responsive when asked, and glad
  to give and share.`
- The discernment definition follows SN 48.10 and AN 5.14.
- `saccanāmena` is `the one truly named`, an epithet of the Buddha.
- `cāgo puññaṁ pavaḍḍhati` is `generosity and benefit grow`. `puñña` keeps its
  governed `benefit`.

## Re-audit Calls

- `Catutthaṁ` is rendered `The fourth discourse is finished.`

## Practice Clarifications

- The Buddha does not tell Dīghajāṇu to leave household life. He takes the
  householder's life as given and says what makes it go well now and later.
- Good friendship appears in both halves: as one of the four things for this
  life, and as the inlet that keeps wealth from draining away.

## Wording Revision: 2026-12-20

- These changes apply the [December 2026 house term decisions](../house-term-decisions-2026-12.md).
- `sīla` now reads `habits` where it fits best, often `good habits` where the text praises it, with `conduct` kept where it reads better. How you conduct yourself is often your habit. `adhisīla` is `higher habits` and `adhicitta` is `higher heart`. Other words rendered `conduct` (`caraṇa`, `samācāra`, `duccarita`) are unchanged. Earlier notes above keep the older wording as history.

## Source Check and Wording Revision: 2026-12-25

- Every sentence was compared with the Chaṭṭha Saṅgāyana text. Everything the
  Pali says is now said in full, also where the printed Pali has `…pe…`.
- `Refrains from` is repeated for each of the five precepts, and `Byagghapajja`
  is back wherever the Buddha says it.
- The epithets of the Buddha use the shared house wording.
- `Udayatthagāminiyā paññāya` is `the discernment that sees arising and passing
  away`, as in SN 48.10.

## Stock Wording: 2026-12-25

- One wording was chosen for each stock phrase and used in every text. Where an
  earlier decision in this file quotes a wording that is listed here as changed,
  this section replaces it.
- `happiness` is now `satisfaction`.

## Second Pali Check: 2026-12-25

- `muttacāgo` was missing from the English list of generous qualities. It is
  `freely generous`, before `openhanded` (`payatapāṇi`).

## Readability Review

- Standard: `plain-english-v1`
- Status: `provisional`
- Source check: drafted against the pinned segmented Pali; every segment from
  `an8.54:1.1` to `an8.54:18.5` is rendered, with the abbreviated passages
  expanded.
- Source check, 2026-12-25: complete; every sentence was compared with the VRI
  text, and the changes are listed in the section dated that day. This is not a
  source-fidelity sign-off, which is still pending.
- Automated governance review: complete; the full repository suite passed on
  2026-12-25.
- Human read-aloud usability review: optional, not recorded.
- Newcomer comprehension review: optional, not recorded.

## Wave 13 Role

AN 8.54 is the fourth Wave 13 queue item. It anchors `pāpamitta` and is the
repository's most practical text for lay life.
