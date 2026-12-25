# MN 7 Translation Notes

This document is the companion rationale for
[MN 7: Vattha Sutta](mn7-vattha-sutta.md). The main translation is the primary
study surface; this file records debated translation choices, source-audit
calls, and edition notes that govern it.

## Source Base

- First draft made from: the Pali text of MN 7 as segmented in SuttaCentral's
  Bilara data.
- Source check, 2026-12-25: the Pali text of MN 7 in the Chaṭṭha Saṅgāyana
  edition (VRI, Majjhimanikāya, Mūlapaṇṇāsapāḷi), read through
  `scripts/vri_source.py`. 1,051 Pali words.
- Control surface: the repository's current term policy, especially `citta`,
  `kilesa`, `upakkilesa`, `aveccappasada`, `saddha`, `pasada`, `buddha`,
  `dhamma`, `sangha`, `sila`, `metta`, `karuna`, `mudita`, `upekkha`, and
  `asava`.
- Working method: the discourse was governed as the repo's first full
  cleansing-and-corruption surface, with DN 2 and MN 99 used for stock formula
  and divine-abiding style controls.

## Governing Decisions

- The four divine abidings use the house friendliness formula from AN 3.65
  (`a heart filled with ...: vast, expansive, measureless, without enmity and
  without ill will`). `abyāpajja` is `without ill will`, not `free from
  oppression`.
- `citta` remains `heart`.
- `cittassa upakkilesa` is rendered `corruption of the heart`.
- `upakkilesa` remains `corruption`, preserving the narrower surface distinct
  from the broader `kilesa` rendering `defilement`.
- `aveccappasada` remains `verified confidence`.
- `asava` remains `outflow`; the named compounds stay `sensual outflow`,
  `outflow of becoming`, and `outflow of ignorance`.
- `metta`, `karuna`, `mudita`, and `upekkha` remain `friendliness`, `kindness
  toward others`, `gladness`, and `dynamic balance`.
- The Buddha, Dhamma, and Sangha recollection formulas follow the existing DN 2
  voice where possible, with only local adjustments needed by the MN 7 frame.

## Corruption List

- `byapada` is rendered `ill will` in this list. The major-entry default
  `ill will` is retained for the five-hindrances framework, but
  this context is an ethical corruption list rather than a nivarana list.
- `kodha`, `upanaha`, `makkha`, `mada`, and `pamada` follow their reviewed
  supporting records: `anger`, `resentment`, `contempt`, `arrogant
  intoxication`, and `heedlessness`.
- `abhijjhavisamalobha`, `palasa`, `issa`, `macchariya`, `maya`, `satheyya`,
  `thambha`, `sarambha`, `mana`, and `atimana` are rendered in practical
  psychological English: `covetous distorted greed`, `rivalry`, `envy`,
  `stinginess`, `deceit`, `fraudulence`, `stubbornness`, `contentious
  aggression`, `conceit`, and `inflated conceit`.
- No new term records were added in this pass. The list is now visible enough
  that a later supporting-family refinement can promote the recurring items
  that prove useful beyond MN 7.

## Cleansing Imagery

- The opening cloth simile keeps `stained and soiled cloth`, matching the
  repo's practical image register and avoiding prestige diction.
- `durattavanna` and `surattavanna` are rendered `badly dyed` and `well dyed`
  so the dyeing image stays concrete.
- The gold-furnace and clear-water comparison remains short because its job is
  to support the food-obstacle statement, not to create a new metallurgy
  control surface.
- `sinato antarena sinanena` is rendered `bathed by inner bathing`, keeping
  the bathing contrast audible before the brahmin's river question.

## Formula And Practice Calls

- `atthaveda`, `dhammaveda`, and `dhammupasamhita pamojja` are rendered `a
  sense of the meaning`, `a sense of the Dhamma`, and `gladness connected with
  the Dhamma`, following the established MN 99 style.
- `piti` is rendered `delight` in the gladness-to-unification sequence, matching
  the current translation voice for positive meditative affect.
- `sabbattataya` is rendered `to all as to oneself`, preserving the universal
  scope without turning the phrase into a separate doctrine.
- `atthi idam, atthi hinam, atthi panitam, atthi imassa sannagatassa uttari
  nissaranam` is rendered as a compact discernment line: `There is this. There
  is what is low. There is what is refined. There is an escape beyond this
  field reached by recognition.` This keeps `sanna` connected to the
  repository's recognition policy while marking the phrase as a local
  interpretive pressure point for future review.

## Editorial Presentation

- The repeated abandoning list is mostly expanded, because MN 7 is now the
  outward-facing list surface for the corruptions of the heart.
- The second full repetition, after the corruptions have been abandoned, is
  compressed into one paragraph to keep the document readable while preserving
  every list member.
- Verse lines are broken for readability, but the meaning is kept direct and
  source-facing.

## Wording Revision: 2026-11-08

- By explicit editorial decision, this translation follows Dhammarato's
  teaching usage, recorded in the
  [talk transcripts profile](../dhammarato-talk-transcripts-profile.md).
- The participle `samāhita` and the verb `samādahati` follow it: `unified`
  and `unifying` in place of `composed` and `composing`.

## Edition Status

- This companion now supports the first stable study edition of the repo's
  MN 7 translation surface.
- Future revisions should focus on the corruption-list family, the `sannagata`
  escape line, or stock-formula synchronization if those areas gain stronger
  repository controls.

## Wording Revision: 2026-12-20

- These changes apply the [December 2026 house term decisions](../house-term-decisions-2026-12.md).
- `samādhi` is `collectedness` (`right collectedness`, `born of collectedness`, `the collectedness awakening factor`), and `samāhita` is `collected`, in place of `unification of mind` and `unified`. The earlier wording notes above record the previous choice.
- `pīti` as a noun is `joy` (`joy and satisfaction born of seclusion`, `the joy awakening factor`, `the fading of joy`) in place of `rejoicing`; the verb stays `rejoice`. `sukha` in practice passages is `satisfaction`, replacing `ease` and `happiness` where they had crept in.
- `sīla` now reads `habits` where it fits best, often `good habits` where the text praises it, with `conduct` kept where it reads better. How you conduct yourself is often your habit. `adhisīla` is `higher habits` and `adhicitta` is `higher heart`. Other words rendered `conduct` (`caraṇa`, `samācāra`, `duccarita`) are unchanged. Earlier notes above keep the older wording as history.
- `brahmacariya` now reads `holy life`, in place of `spiritual life`: what is more holy than to see dissatisfaction and bring it to an end? `Celibate life` stays where the Pali means abstaining from sex. Earlier notes above keep the older wording as history.
- `anukampā` now reads `care` / `caring`, in place of `compassion`, `compassionate`, and `sympathy`; `muditā` now reads `gladness for others`, so plain `gladness` stays for `pāmojja` and `somanassa`. Earlier notes above keep the older wording as history.
Lower-case `dhamma` now reads `thing` and `dhammas` and `phenomena` read `things` ("All things are not-self", "observing things among things"); `Dhamma` with a capital (reality, the teaching, the Dhamma eye, a Dhamma exposition, the refuge) stays. This follows the December 2026 house term decisions (docs/house-term-decisions-2026-12.md) and replaces the earlier wording recorded above where they conflict.
Word slips fixed under the December 2026 house term decisions (docs/house-term-decisions-2026-12.md): `kusala` and `akusala` read `wholesome` and `unwholesome` in place of `skillful` and `unskillful`; `saddhā` reads `confidence` in place of `faith`; `moha` reads `delusion` in place of `confusion`; `ottappa` reads `moral caution` in place of `concern`; `kamma` reads `action` in place of `kamma` or `deed`; `appamāda` and `pamāda` read `heedful` and `heedless` in place of `diligent` and `negligent`; and `anariya` reads `not noble` in place of `ignoble`.

## Source Check and Wording Revision: 2026-12-25

- Every sentence was compared with the Chaṭṭha Saṅgāyana text. Everything the
  Pali says is now said in full, also where the printed Pali has `…pe…`.
- The sixteen corruptions are written out in full three times. The earlier
  version shortened the third list.
- `Kālakā` are the dark grains that are picked out of the rice. The earlier
  version said that they were left in.
- `Pītimanassa kāyo passambhati` is `the body relaxes`, and `atthaveda` is
  `inspiration in the meaning`, as in AN 11.12.
- `Puñña` is `benefit`. It had been `merit`.
- The river is `Bāhukā` in the prose. The verses are unchanged.

## Stock Wording: 2026-12-25

- One wording was chosen for each stock phrase and used in every text. Where an
  earlier decision in this file quotes a wording that is listed here as changed,
  this section replaces it.
- The sentence on realizing the end of the holy life has the wording of MN 27.

## Second Pali Check: 2026-12-25

- `pahitatta` is `resolute` in the phrase `heedful, ardent, and resolute`, the one
  wording for this phrase in every text. It was `committed` here.

## Readability Review

- Standard: `plain-english-v1`
- Status: `provisional`
- Review result: broken pronouns in the recollection formulas were repaired,
  and the going-forth and ordination actions now arrive as separate spoken
  steps; the corruption list, recollections, and divine-abiding repetitions
  remain intact.
- Governed wording left unchanged: the divine-abiding cadence and `There is an
  escape beyond this field reached by recognition` remain family-level review
  points rather than local opportunities for paraphrase.
- Source check, 2026-12-25: complete; every sentence was compared with the VRI
  text, and the changes are listed in the section dated that day. This is not a
  source-fidelity sign-off, which is still pending.
- Automated governance review: complete; the full repository verification suite
  passed on 2026-12-25.
- Human read-aloud usability review: pending.
- Newcomer comprehension review: pending.

This surface remains provisional until the human reviews are recorded.
