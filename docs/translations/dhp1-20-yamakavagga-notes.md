# Dhp 1-20 Translation Notes

This document is the companion rationale for
[Dhp 1-20: Yamakavagga](dhp1-20-yamakavagga.md). The main translation is the
primary study surface; this file records debated translation choices,
source-audit calls, and edition notes that govern it.

## Source Base

- Primary source: the Pali text of Dhp 1-20 in the Chaṭṭha Saṅgāyana edition
  (VRI, Khuddakanikāya, Dhammapadapāḷi), read verse by verse through
  `scripts/vri_source.py`. 274 Pali words.
- The earlier Dhammapada chapters used SuttaCentral's Bilara segmentation.
  The two editions agree on these twenty verses apart from spelling (`ṃ` for
  `ṁ`); no reading differs in sense.
- Control surfaces: the `mano`, `dhamma`, `vera`, `rāga`, `citta`, `puñña`,
  `pāpa`, `saṅkappa`, `samaṇa`, and `upādāna` records; Dhp 21-32,
  Dhp 179-196, and Dhp 273-289 for verse register.
- Working method: twenty four-line or six-line verses, each translated as one
  stanza and kept line for line where English allows.

## Dhammapada Framing

The framing decisions recorded in the Dhp 21-32 notes hold here: one surface
per chapter, verse numbers kept, lines kept, commentary story titles
(`Cakkhupālattheravatthu` and the rest) not translated, and the chapter close
kept. `Yamakavaggo paṭhamo` is rendered `The first chapter, on pairs, is
finished.`

The chapter is built in pairs: most verses come as a negative and a positive
version of the same frame (1 and 2, 3 and 4, 7 and 8, and so on). The English
keeps the shared lines word for word inside each pair so that the contrast
stands out, as it does in the Pali.

## Governing Decisions

- `Manopubbaṅgamā dhammā, manoseṭṭhā manomayā` is `Mental qualities have the
  thinking mind in the lead. / Mind is their chief; they are made by mind.`
  `mano` keeps its governed `thinking mind` at first use; the record lists
  `mind` as an alternative, and the shortened form keeps the famous line
  speakable. `dhammā` here takes the `dhamma` record's rule for a mental
  characteristic (`quality`); `mental qualities` makes clear which kind.
- `paduṭṭha` is `corrupted` and `pasanna` `clear`, following the `pasāda`
  record (`clarity`).
- `dukkha` and `sukha` keep `dissatisfaction` and `satisfaction` (verses 1
  and 2). The pair is the point of the two verses.
- `cakkaṁva vahato padaṁ` is `as the wheel follows the foot of the ox that
  draws it`. `vahato` is the one who draws the cart; `ox` is the usual sense
  and the image needs a named animal.
- `upanayhanti` is `keep hold of that resentment`, following the `upanāha`
  record (`resentment`). `vera` is `enmity` throughout.
- `esa dhammo sanantano` is `this is a law that has always held`. `dhamma`
  takes the record's `law` here: the line names a pattern that holds, not a
  teaching.
- `mayamettha yamāmase` (verse 6) is `that here we are passing away`. The
  verb can be read from `yam` (to restrain) or from `yama` (death); the
  commentary takes it as `we are going toward death`, and the next lines
  (those who understand stop quarreling) fit that reading. `medhagā` is
  `quarrels`.
- `subhānupassī` and `asubhānupassī` are `focused on the attractive` and
  `focused on the unattractive`, using the `asubha` record.
  `indriyesu asaṁvuto` is `unrestrained in the faculties`, and `bhojanamhi
  mattaññū` is `moderate in eating`. `saddha` is `confidence`.
- `kasāva` (stain) and `kāsāva` (the ochre robe) are a pun in verses 9 and
  10. English cannot keep it; the translation says `inner stains` so the
  reader can see that the robe's dye and the stain are being compared.
  `damasacca` is `self-control and truth`. `vantakasāva` is `has thrown off
  the stains`; the Pali is `vomited`.
- `sīlesu susamāhito` is `well settled in conduct`. `samāhita` is rendered
  plainly here because the line is about conduct, not about unification of
  mind in meditation.
- `sāra` is `what is essential`. `micchāsaṅkappa` and `sammāsaṅkappa` keep
  `wrong attitude` and `right attitude`, and `gocara` keeps `range`.
- `rāga` is `passion`, `citta` is `heart`, and `abhāvita` / `subhāvita` are
  `undeveloped` / `well-developed`, following the `bhāvanā` record.
- `pāpakārī` is `the person who does harm` and `katapuñña` `the person who
  has done what is of benefit`, following `pāpa` (`harm`) and `puñña`
  (`benefit`). `socati` is `grieve` (the `soka` record), `tappati` `suffer
  remorse`, and `duggati` / `sugati` `bad destination` / `good destination`.
- `sāmañña` is `the renunciant life`, following `samaṇa` as `renunciant`.
  `saṁhita` is `sayings`, and `takkaro` is `act on them`.
- `dhammassa hoti anudhammacārī` is `live the Dhamma in line with the
  Dhamma`. `rāga`, `dosa`, and `moha` keep `passion`, `aversion`, and
  `delusion`. `sammappajāno` is `know rightly`, and `suvimuttacitto` is
  `with the heart well released` (`vimutti` as `release`).
- `anupādiyāno` is `take nothing personally`, following the `upādāna`
  record's default `taking personally`.

## Practice Clarifications

- Verse 1 does not say the world is made of mind. It says that what a person
  does starts in the mind, and the results follow from that.
- Verses 3 to 6 are practical. Holding on to a grievance keeps enmity alive;
  letting it go is what ends it.
- Verses 19 and 20 put practice above learning. Reciting many teachings is
  not the same as living them.

## Readability Review

- Standard: `plain-english-v1`
- Status: `provisional`
- Source check: drafted against the VRI text; every line of verses 1 to 20
  is rendered, and the chapter close.
- Automated governance review: complete; the full repository suite passed on
  2026-12-17.
- Human read-aloud usability review: optional, not recorded.
- Newcomer comprehension review: optional, not recorded.

## Wave 15 Role

Dhp 1-20 is the first Wave 15 queue item, approved by the owner on
2026-12-17. It is the opening chapter of the Dhammapada and the corpus's
fourth Dhammapada chapter. It sits before Dhp 21-32 in reading set 2.
