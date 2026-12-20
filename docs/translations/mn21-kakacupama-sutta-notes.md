# MN 21 Translation Notes

These notes record the source base, house decisions, source-audit calls, and
readability status that govern the
[MN 21 translation](mn21-kakacupama-sutta.md).

## Source Base

- Primary source: the Pali text of MN 21 in the Chaṭṭha Saṅgāyana edition
  (VRI, Majjhimanikāya, Mūlapaṇṇāsapāḷi), read through
  `scripts/vri_source.py`. 1,965 Pali words.
- The discourse has three parts: the Buddha's advice to Moḷiya Phagguna; his
  address to the bhikkhus, with the chariot, the sal grove, and the story of
  Vedehikā; and the five ways of speaking, with four similes and the saw.
- The source abbreviates the space and Ganges sections with `…pe…` and
  `‘na ceva…`. The translation writes both out in full, following the earth
  and catskin-bag sections, which the source prints in full.
- In the Vedehikā story the source has `divā` (late) in the first and third
  exchanges and `divātaraṁ` (later) in the second, though Kāḷī gets up
  `divātaraṁyeva` (later still) before the third. The translation follows the
  printed words of each exchange.

## Governing Decisions

- `mettā` is `friendliness` (its record). `mettacitta` is `with a heart of
  friendliness`, and `dosantara` is `with aversion inside`, keeping `dosa` as
  `aversion` (its record). The refrain's `mettacitto, na dosantaro` is `with a
  heart of friendliness, and with no aversion inside`.
- The pervading lines use the house friendliness formula (see
  `terms/minor/mettasahagatena-cetasa-pharitva-viharati.json`), in the form
  MN 21 gives it: no directions, but one person first, then the whole world.
  `tañca puggalaṁ mettāsahagatena cetasā pharitvā viharissāma` is `We will
  keep pervading that person with a heart filled with friendliness`;
  `tadārammaṇañca` is `starting from them`; the five qualities are `vast,
  expansive, measureless, without enmity and without ill will`, one for one.
- The four simile sections replace `mettāsahagatena` with `pathavisamena`,
  `ākāsasamena`, `gaṅgāsamena`, and `biḷārabhastāsamena`. These are `a heart
  like the earth`, `like space`, `like the Ganges`, and `like a catskin bag`.
  The first and last pervading passages keep `filled with friendliness`.
- `citta` is `heart`. `na ceva me cittaṁ vipariṇataṁ bhavissati` is `My heart
  will not be changed`. `mano padūseyya` is `let their mind turn hostile`:
  `mano` is `mind`, and `padussati` is the turning bad of the mind, not
  outward violence.
- `hitānukampī` is `with sympathy for their welfare`: `anukampā` is
  `sympathy`, as in the AN 8.54 notes.
- `gehasitā chandā, gehasitā vitakkā` is `desires tied to the household life`
  and `thinking tied to the household life`, matching the `gehasita` records
  (`gladness tied to the household life`). `vitakka` is `thinking`, as in
  MN 19 and MN 20.
- `kupito anattamano` is `angry and displeased`, as in MN 99.
  `adhikaraṇa` is `case` (its record); `adhikaraṇampi karoti` is `even brings
  a case against him`.
- `kulaputto saddhā agārasmā anagāriyaṁ pabbajito` is `a son of good family
  who has gone forth from home into homelessness out of confidence`.
  `kulaputta` follows AN 8.54; `saddhā` is `confidence` (its record).
- `satuppādakaraṇīya` is `I only needed to rouse their remembering`. `sati`
  is `remembering` (its record), and the contrast is with `anusāsanī`,
  `instruct`: the bhikkhus needed no new instruction, only a reminder.
- `kusalesu dhammesu āyogaṁ karotha` is `devote yourselves to wholesome
  qualities`. `vuddhiṁ virūḷhiṁ vepullaṁ` is `growth, increase, and
  fullness`. `dhammavinaya` is `teaching and discipline` (its record).
- `soratā, nivātā, upasantā` is `gentle`, `meek`, and `peaceful`; their
  opposites `caṇḍī, anivātā, anupasantā` are `fierce`, `not meek`, and `not
  peaceful`. `soratasorato` and the like are `ever so gentle` and so on.
- `vacanapatha` is `way of speaking`. `amanāpā vacanapathā` is
  `disagreeable ways of speaking`.
- `suvaca` and `sovacassataṁ āpajjati` are `easy to speak to` and `make
  themselves easy to speak to`, as in Snp 1.8.
- The five ways of speaking (`kālena vā akālena vā ...`) use AN 3.69's words
  for speech (`at the wrong time, falsely, harmfully`): `at the right time or
  at the wrong time; truthfully or falsely; gently or harshly; beneficially
  or harmfully`.
- `appameyya` (of the earth and the Ganges) is `beyond measure`, kept apart
  from the formula's `appamāṇa`, `measureless`. `kilamathassa vighātassa
  bhāgī` is `would only get weariness and frustration for his trouble`.
- `arūpī anidassano` (of space) is `formless and invisible`.
- `sāsanakara` is `carrying out my instruction`. `sāsana` is `instruction`,
  as in MN 122.
- `ovāda` is `exhortation` (its record). `hitāya sukhāya` is `for your
  welfare and satisfaction`, keeping `sukha` as `satisfaction`, as in the
  AN 8.54 notes.
- The four requisites are `robes, almsfood, lodgings, and medicines and
  supplies for the sick`, as elsewhere in the corpus.
- `bhikkhunī` stays `bhikkhunī` (its record).
- `Kakacūpamasuttaṁ niṭṭhitaṁ paṭhamaṁ` is `The Kakacūpama Sutta, the first,
  is finished.` MN 21 opens the Opamma Vagga.

## Practice Clarifications

- The standard is not silence or holding back. It is a heart that does not
  change. The words come from a heart that has not turned.
- The friendliness does not wait for the other person to change. It starts
  with the very person who is speaking or striking, and spreads from there.
- The similes are about size, not hardness. The earth, space, the Ganges, and
  the soft bag are not hard against attack. They are too large, or too soft,
  for the attack to make any mark.
- Vedehikā is the warning: calm that holds only while nothing disagreeable
  happens is not yet calm. It is tested when disagreeable words come.

## Wording Revision: 2026-12-20

- These changes apply the [December 2026 house term decisions](../house-term-decisions-2026-12.md).
- `anukampā` now reads `care` / `caring`, in place of `compassion`, `compassionate`, and `sympathy`; `muditā` now reads `gladness for others`, so plain `gladness` stays for `pāmojja` and `somanassa`. Earlier notes above keep the older wording as history.

## Readability Review

- Standard: `plain-english-v1`
- Status: `provisional`
- Source check: drafted against the VRI text; every sentence of the
  discourse is rendered, with the two abbreviated simile sections restored.
- Automated governance review: complete; the full repository suite passed on
  2026-12-16.
- Human read-aloud usability review: optional, not recorded.
- Newcomer comprehension review: optional, not recorded.

## Wave 14 Role

MN 21 is the second Wave 14 queue item. It was chosen for reader value and
to test the house friendliness formula in a second form: one person first,
then the whole world, with four similes in place of `friendliness`. It
follows Snp 1.8 in reading set 2.
