# MN 19 Translation Notes

This document is the companion rationale for
[MN 19: Dvedhāvitakka Sutta](mn19-dvedhavitakka-sutta.md). The main
translation is the primary study surface; this file records debated
translation choices, source-audit calls, and edition notes that govern it.

## Source Base

- First draft made from: the Pali text of MN 19 as segmented in SuttaCentral's
  Bilara data.
- Source check, 2026-12-24: the Pali text of MN 19 in the Chaṭṭha Saṅgāyana
  edition (VRI, Majjhimanikāya, Mūlapaṇṇāsapāḷi), read through
  `scripts/vri_source.py`. 1,120 Pali words.
- Control surface: the repository's current term policy, especially
  `vitakka`, `vicāra`, `nekkhamma`, `byāpāda`, `abyāpāda`, `avihiṁsā`,
  `samādhi`, `ekaggatā`, `citta`, `jhāna`, and `jhāyati`.
- Working method: the repeated formula families are checked together so the
  sutta reads as one governed practical discourse rather than as a sequence of
  disconnected stock passages.

## Governing Decisions

- `vitakka` remains `thinking`, not `thought`.
- In this discourse the six ethical `vitakka` compounds are rendered with
  explicit practical force:
  `thinking of sensuality`, `thinking of ill will`, `thinking of harming`,
  `thinking of renunciation`, `thinking of non-ill-will`, and `thinking of
  non-harming`.
- Those six compounds are now also explicit supporting minor records in the
  repo rather than remaining document-only translation decisions.
- `samādhi` is now `unification of mind`.
- `ekaggatā` family language in this discourse remains governed by
  `directness`, not one-pointedness.
- `jhāna` remains `mental theme`.
- `jhāyatha` remains `think like this`, not meditate or practice absorption.
- `citta` remains `heart` in the explanatory and practical lines of the
  discourse.

## Re-audit Calls

- `dvidhā katvā dvidhā katvā vitakke vihareyyaṁ` is rendered with explicit
  class-language: `keep dividing thinking into two classes`.
  The point is practical sorting, not mystical inwardness.
- `yaññadeva ... bahulamanuvitakketi anuvicāreti, tathā tathā nati hoti
  cetaso` is rendered `Whatever a bhikkhu frequently thinks and ponders,
  toward that the heart inclines` so the line stays active, practical,
  and closer to the directional force of the source.
- The `viharantaṁ` lines are rendered with direct timing language such as
  `while I was diligent, ardent, and resolute` rather than inherited
  dwelling-language. That keeps the cadence modern without weakening the
  practical force of the line.
- `satikaraṇīyameva ahosi: ete dhammā` is rendered `I only needed to remember:
  'These dhammas are here.'` The line is kept tied to remembering-language
  rather than recast as bare awareness.
- `samāhitaṁ cittaṁ ekaggaṁ` is rendered `the heart was well-unified
  and direct` so the line stays aligned with current repo handling of
  `samādhi` and `ekaggatā`.
- The three-knowledges section now uses `With the heart well-unified
  ...` as its repeated cadence so the stock formula remains
  visible without sounding mechanically copied.
- `vimuttasmiṁ vimuttamiti ñāṇaṁ ahosi` is rendered `When it was freed, there
  came the knowledge: 'It is freed.'` to keep the liberation-knowledge line
  exact and readable.
- `jhāyatha, bhikkhave, mā pamādattha` is rendered `Think like this,
  bhikkhus; do not be negligent.` That is a governing repository decision for
  this verb-family and one of the reasons MN 19 matters so much.

## Practice Clarifications

- This edition treats MN 19 as a path-training discourse, not as a neutral
  report on whatever thoughts happen to arise.
- The sutta is one of the repository's clearest sources for rejecting passive
  equality among all kinds of thinking. Some kinds of thinking are to be
  abandoned because they lead to distress; others are to be cultivated because
  they nourish discernment and lead to nibbāna.
- This means the discourse is not governed here as a doctrine of staring at
  mental content without judgment. The one intent on awakening actively discerns, abandons,
  and cultivates.
- The second half of the discourse is equally important. Once wholesome
  thinking is established, the training is not endless discursiveness. The
  heart is stilled, settled, made single, and brought into collectedness.
- The first mental theme is therefore not treated in this repository as a
  separate trance system disconnected from right thinking. In MN 19 the line
  runs from ethical sorting of thinking to gatheredness, unification of mind,
  directness, and the fourfold jhāna sequence.
- The final exhortation to `jhāyatha` is consequently kept practical. The
  Buddha is not telling the bhikkhus to vanish into a mystical state. He is
  telling them to think in the right way and not be negligent.

## Editorial Presentation

- The main translation file uses section headings so the discourse can function
  as a study text.
- Those headings are editorial aids, not claims that such headings stand in
  the root text itself.
- This companion file should preserve rationale for contested renderings,
  source-audit judgments, and future edition decisions rather than repeat the
  main file line by line.

## Wording Revision: 2026-11-08

- By explicit editorial decision, this translation follows Dhammarato's
  teaching usage, recorded in the
  [talk transcripts profile](../dhammarato-talk-transcripts-profile.md).
- `samādhi` and its compounds now use `unification of mind`, or the compact
  `unification` inside compounds (for example `right unification of mind`,
  `born of unification`), in place of `composure`.
- The participle `samāhita` and the verb `samādahati` follow it: `unified`
  and `unifying` in place of `composed` and `composing`.
- `cetaso ekodibhāva` and related `ekodi` wording now use `singleness` or
  `single`, so it stays distinct from `unification`.

## Edition Status

- This companion now supports the first stable study edition of the repo's
  MN 19 translation surface.
- Future revisions should be driven by source-audit gains, policy changes, or
  real readability improvements, not routine word swapping.

## Wording Revision: 2026-12-20

- These changes apply the [December 2026 house term decisions](../house-term-decisions-2026-12.md).
- `samādhi` is `collectedness` (`right collectedness`, `born of collectedness`, `the collectedness awakening factor`), and `samāhita` is `collected`, in place of `unification of mind` and `unified`. The earlier wording notes above record the previous choice.
- `pīti` as a noun is `joy` (`joy and satisfaction born of seclusion`, `the joy awakening factor`, `the fading of joy`) in place of `rejoicing`; the verb stays `rejoice`. `sukha` in practice passages is `satisfaction`, replacing `ease` and `happiness` where they had crept in.
- `cetovimutti` now reads `release of heart` everywhere, in place of `release of mind` and `liberation of mind`; `vimutta` / `vimuccati` read `released`, in place of `freed`, `freedom`, or `liberation`; `cetaso ekodibhāva` now reads `singleness of heart`; and `citta` leaks that read `mind` now read `heart`. Earlier notes above keep the older wording as history.
- `brahmacariya` now reads `holy life`, in place of `spiritual life`: what is more holy than to see dissatisfaction and bring it to an end? `Celibate life` stays where the Pali means abstaining from sex. Earlier notes above keep the older wording as history.
- `paṭipadā` now reads `method of practice` everywhere, in place of `path of practice`, `way of practice`, `way leading to`, and `practice leading to`. It is what you do again and again, as often as you remember, once you see the first three noble truths. Where `nirodha` read `cessation` in the four-truths lines, it now reads `quenching`. Earlier notes above keep the older wording as history.
- Lower-case `dhamma` now reads `thing` and `dhammas` and `phenomena` read
  `things` ("All things are not-self", "observing things among things");
  `Dhamma` with a capital (reality, the teaching, the Dhamma eye, a Dhamma
  exposition, the refuge) stays. This follows the December 2026 house term
  decisions (docs/house-term-decisions-2026-12.md) and replaces the earlier
  wording recorded above where they conflict.
- Word slips fixed under the December 2026 house term decisions
  (docs/house-term-decisions-2026-12.md): `kusala` and `akusala` read
  `wholesome` and `unwholesome` in place of `skillful` and `unskillful`;
  `saddhā` reads `confidence` in place of `faith`; `moha` reads `delusion` in
  place of `confusion`; `ottappa` reads `moral caution` in place of `concern`;
  `kamma` reads `action` in place of `kamma` or `deed`; `appamāda` and `pamāda`
  read `heedful` and `heedless` in place of `diligent` and `negligent`; and
  `anariya` reads `not noble` in place of `ignoble`.

## Source Check and Wording Revision: 2026-12-24

- Every sentence was compared with the Chaṭṭha Saṅgāyana text. The earlier
  version had shortened or summarized several passages. They are now given in
  full, including the ones the Pali abbreviates with `…pe…`.
- Thinking of ill will, of harming, of non-ill-will, and of non-harming each
  have their full round again. They had been replaced by `The same was true for
  thinking of ill will and thinking of harming.` and `The same was true for
  thinking of non-ill-will and thinking of non-harming.`
- `nibbāna` is back in the lines about the two classes. `anibbānasaṃvattaniko`
  is `does not lead to nibbāna`, and `nibbānasaṃvattaniko` is
  `leads to nibbāna`. Both had read `quenching`, which is the house word for
  `nirodha`.
- The passages on past lives and on the divine eye, which the Pali abbreviates,
  are given in full.
- `dukkhasamudaya` and `āsavasamudaya` are `the origin of dissatisfaction` and
  `the origin of the outflows`. Both had read `arising`.
- `ekodiṃ karomi` is `made it single`, so that it matches `singleness of heart`
  in the second mental theme. `ekagga` stays `direct`.
- `vijjā` in the three knowledges is `clear knowledge`.
- `pītigamanīyo` is said of the path: `path that leads to joy`, with the house
  word for `pīti`. It had been `path leading to delight`.
- `Māra pāpimā` is `Māra the Wicked One`, and `anukampaṃ upādāya` is
  `out of care`, the house wordings. They had been `Māra the Evil One` and
  `out of kindness`.
- The Buddha's `bhikkhave` is translated more often, 23 times instead of 9. The
  Pali has it 59 times, and not every one can be carried in plain English.
- The closing line `The ninth discourse is finished.` gives the number the VRI
  text gives.

## Stock Wording: 2026-12-25

- One wording was chosen for each stock phrase and used in every text. Where an
  earlier decision in this file quotes a wording that is listed here as changed,
  this section replaces it.
- `in Jeta's Grove, in Anāthapiṇḍika's monastery` is now `in Jeta's Grove,
  Anāthapiṇḍika's monastery`.
- `I directly understood as it really is: '` is now `I discerned it as it has
  come to be: '`.
- `the outflow of sensuality` is now `the sensual outflow`.
- The three clear knowledges have the wording of MN 36, and each number of
  births is named in full.

## Second Pali Check: 2026-12-25

- `pahitatta` is `resolute` in the phrase `heedful, ardent, and resolute`, the one
  wording for this phrase in every text. It was `committed` and `resolved` here.

## Readability Review

- Standard: `plain-english-v1`
- Status: `provisional`
- Review result: a broken class label was repaired, and the cowherd and
  wholesome-thinking conditionals now keep a consistent spoken tense; the two
  classes, repeated consequences, similes, and knowledge sequence remain
  intact.
- Governed wording left unchanged: the final `Think like this` instruction and
  `heart` / `mental theme` vocabulary remain repository-level choices
  and were not replaced with more familiar meditation language.
- Source check, 2026-12-24: complete; every sentence was compared with the VRI
  text, and the changes are listed in the section dated that day. This is not a
  source-fidelity sign-off, which is still pending.
- Automated governance review: complete; the full repository verification
  suite passed on 2026-12-24.
- Human read-aloud usability review: pending. The earlier read was for an
  earlier body; the 2026-12-16 mental-theme ruling reopened it. The 2026-12-24
  repair changed the text again, so it needs a fresh full read. See
  `reviews/newcomer-review-ledger.json`.
- Newcomer comprehension review: pending.

This surface remains provisional until the human reviews are recorded.
