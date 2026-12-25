# Dhp 197-208 Translation Notes

This document is the companion rationale for
[Dhp 197-208: Sukhavagga](dhp197-208-sukhavagga.md). The main translation is
the primary study surface; this file records debated translation choices,
source-audit calls, and edition notes that govern it.

## Source Base

- Primary source: the Pali text of Dhp 197-208 in the Chaṭṭha Saṅgāyana
  edition (VRI, Khuddakanikāya, Dhammapadapāḷi), read verse by verse through
  `scripts/vri_source.py`. 133 Pali words.
- Verse 199's third line reads `Ussukesu manassesu` in the VRI text. Every
  other verse of the set has `manussesu` (people) in that place, and the
  translation follows that reading. The difference is a spelling slip, not a
  variant in sense.
- Verse 208 opens with `Tasmā hi`, rendered `So:`.
- Control surfaces: the `sukha`, `santi`, `nibbāna`, `vera`, `pīti`,
  `khandha`, `saṅkhāra`, `santuṭṭhi`, `paviveka`, `upasama`, `ariya`, and
  `sappurisa` records; Dhp 1-20, Dhp 21-32, Dhp 179-196, and Dhp 273-289 for
  verse register.

## Dhammapada Framing

The framing decisions recorded in the Dhp 21-32 notes hold here: one surface
per chapter, verse numbers kept, lines kept, commentary story titles not
translated, and the chapter close kept. `Sukhavaggo pannarasamo` is rendered
`The fifteenth chapter, on happiness, is finished.` The English chapter name
is `Happiness`, the plain word a reader would look for.

## Governing Decisions

- **`sukha` is split by use, and the split is recorded here.** The house
  default `satisfaction` holds in the three teaching verses, where `sukha` is
  a noun set against `dukkha` (`dissatisfaction`): `no satisfaction higher
  than peace` (202) and `nibbāna is the highest satisfaction` (203, 204).
  These match the `nibbāna` and `sukha` records' Dhp 203 examples.
  Elsewhere the word describes how someone lives or sleeps, and
  `satisfaction` would read as a mistake:
  - `susukhaṁ vata jīvāma` (197 to 200) is `We live very happily indeed`.
  - `dukkhaṁ seti` and `sukhaṁ seti` (201) are `sleep badly` and `sleeps
    well`.
  - `sannivāso sadā sukho` (206), `dukkho bālehi saṁvāso`, and
    `sukhasaṁvāso` (207) are `pleasant` and `unpleasant`.
  - `sukhī siyā` (206) is `could always be happy`.
  This follows the Dhp 179-196 precedent (`sukha` in verse 194 as `happy`)
  and is document-local.
- The `santi` record's Dhp 202 example read `peace is the highest ease`. It
  now reads `no satisfaction higher than peace`, matching this surface and
  the `sukha` record.
- `vera` is `enmity` (197, 201), as in Dhp 1-20. `ātura` is `affliction`, and
  `ussuka` is `anxiety`: the word is eager, restless striving, and the verse
  sets it against a mind at rest.
- `yesaṁ no natthi kiñcanaṁ` is `we who own nothing`. `kiñcana` is a
  possession or attachment; the verse is about having nothing to hold.
- `pītibhakkhā` is `feed on rejoicing`, keeping `pīti` as `rejoicing`, and
  `devā ābhassarā` is `the devas of streaming radiance`.
- `upasanto` is `someone at peace`. `kali` is `losing throw`, the losing
  throw at dice.
- `khandhasamā dukkhā` is `no dissatisfaction like the heaps`, with
  `khandha` as `heap`.
- `saṅkhāraparamā dukhā` is `what has been put together the worst
  dissatisfaction`, following `saṅkhāra` in Dhp 277 (`all that has been put
  together`). `paramā` is `worst` where the list is of ills (203) and
  `highest` where it is of goods (204).
- `santuṭṭhi` is `contentment`, `paviveka` `deep seclusion`, and `upasama`
  `calming`, each its record.
- `niddaro hoti nippāpo` is `free of distress and free of harm`, with `pāpa`
  as `harm`. `dhammapītirasaṁ` is `the taste of rejoicing in the Dhamma`.
- `ariya` is `noble`, `bāla` `fool`, and `dhīra` `the steadfast`, as in the
  earlier chapters.
- In verse 208, `paññaṁ` is `the discerning`, `bahussuta` `the learned`,
  `dhorayhasīla` `those who carry the load`, and `vatavanta` `keep their
  practices`. `sappurisa` is `a good person`, and `sumedha` `of good
  understanding`, as in Dhp 21-32.

## Practice Clarifications

- Verses 197 to 199 do not describe withdrawal from other people. The
  speakers live among the hostile, the afflicted, and the anxious, and are
  not caught by what is around them.
- Verse 203 places `nibbāna` against hunger and against what has been put
  together: the highest satisfaction is the one that does not depend on
  either.

## Wording Revision: 2026-12-20

- These changes apply the [December 2026 house term decisions](../house-term-decisions-2026-12.md).
- `pīti` as a noun is `joy` (`joy and satisfaction born of seclusion`, `the joy awakening factor`, `the fading of joy`) in place of `rejoicing`; the verb stays `rejoice`. `sukha` in practice passages is `satisfaction`, replacing `ease` and `happiness` where they had crept in.

## Stock Wording: 2026-12-25

- One wording was chosen for each stock phrase and used in every text. Where an
  earlier decision in this file quotes a wording that is listed here as changed,
  this section replaces it.
- `as it really is` is now `as it has come to be`.

## Readability Review

- Standard: `plain-english-v1`
- Status: `provisional`
- Source check: drafted against the VRI text; every line of verses 197 to
  208 is rendered, and the chapter close.
- Automated governance review: complete; the full repository suite passed on
  2026-12-17.
- Human read-aloud usability review: optional, not recorded.
- Newcomer comprehension review: optional, not recorded.

## Wave 15 Role

Dhp 197-208 is the second Wave 15 queue item. It gives chapter context for
`santi` (verse 202) and for Dhp 203, both already cited by term records. It
follows Dhp 179-196 in reading set 2.
