# MN 20 Translation Notes

These notes record the source base, house decisions, source-audit calls, and
readability status that govern the
[MN 20 translation](mn20-vitakkasanthana-sutta.md).

## Source Base

- Primary source: the Pali text of MN 20 in the Chaṭṭha Saṅgāyana edition
  (VRI, Majjhimanikāya, Mūlapaṇṇāsapāḷi), read through
  `scripts/vri_source.py`. 876 Pali words.
- The discourse gives five methods. Each method has the same frame: the
  instruction, the result, the settling refrain, a simile, and the frame again
  after the simile. The closing passage repeats all five results. Every
  repetition is written out.
- The source compresses two of the simile frames. After the third simile
  (closing the eyes) and the fourth (slowing down), the printed text skips
  the instruction and jumps to the result. The translation restores the full
  frame, following the pattern of the other three methods.
- The vagga's summary verse (`Tassuddānaṁ`), which lists the ten discourses
  of the Sīhanāda Vagga, is not translated. It is an index to the chapter,
  not part of MN 20.

## Governing Decisions

- `vitakka` is `thinking` (its record), and `pāpakā akusalā vitakkā` is
  `bad, unwholesome thinking`, kept as a mass noun so the house word holds.
  `thought` appears only in the closing line, where the Pali uses the
  singular `yaṁ vitakkaṁ` (`whatever thought`).
- `adhicitta` is `higher mind` (its record).
- `nimitta` is `sign` (its record). `aññaṁ nimittaṁ ... kusalūpasaṁhitaṁ` is
  `a different sign, one connected with the wholesome`.
- `chandūpasaṁhita`, `dosūpasaṁhita`, `mohūpasaṁhita` are `connected with
  desire`, `with aversion`, `with delusion`. `chanda` keeps its record's
  `desire`; here it is the unwholesome kind, standing where `lobha` usually
  stands.
- `pahīyanti, abbhatthaṁ gacchanti` is `is abandoned and comes to an end`,
  matching MN 19's `abandoned it ... and brought it to an end`.
- The settling refrain `ajjhattameva cittaṁ santiṭṭhati sannisīdati ekodi
  hoti samādhiyati` is the intransitive form of MN 19's `ajjhattameva cittaṁ
  saṇṭhapemi sannisādemi ekodiṁ karomi samādahāmi`, which MN 19 renders `I
  stilled the heart inwardly, settled it down, made it direct, and brought it
  into unification of mind`. MN 20 follows it: `the heart becomes still
  inwardly, settles down, becomes direct, and comes into unification of mind`.
  MN 19 has read `made it single` since 2026-12-24. MN 20 still reads `direct`;
  see [open items](../open-items.md).
- `ādīnava` is `danger`. `sāvajja` is `blameworthy`, as in AN 3.65.
  `dukkhavipāka` is `ripens in pain`, the counterpart of AN 8.39's
  `sukhavipāka`, `ripen in ease`.
- `asati-amanasikāra` is `not remembering ... and not giving it attention`:
  `sati` is `remembering` and `manasikāra` is `attention`, their records. The
  point is the opposite of the third method's careful examination: stop
  feeding the thinking with attention.
- `vitakkasaṅkhārasaṇṭhāna` is `stilling what puts that thinking together`.
  `saṅkhāra` is `putting together` in house style, and `saṇṭhāna` here is
  stilling or calming, as the simile shows: the walker slows, stands, sits,
  and lies down. Other translations have `relaxing thought-fabrication` or
  `stilling the thought-formation`.
- `cetasā cittaṁ abhiniggaṇhitabbaṁ abhinippīḷetabbaṁ abhisantāpetabbaṁ` is
  `hold down, press down, and beat down the heart with the mind`. `citta` is
  `heart`; `cetas` is `mind`, as in `cetaso ekodibhāva`, `singleness of mind`.
  The three verbs are the same three the strong man uses in the simile, so
  the English repeats them exactly.
- `palagaṇḍa` is `carpenter`.
- `vasī vitakkapariyāyapathesu` is `a master of the ways of thinking`.
- The closing formula `acchecchi taṇhaṁ, vivattayi saṁyojanaṁ, sammā
  mānābhisamayā antamakāsi dukkhassa` follows MN 2: `cut off ignorant
  wanting, undone the fetter, and by rightly comprehending conceit ... made
  an end of dissatisfaction`. MN 2 has `He`; MN 20 uses `They`, as the rest of
  the corpus does for a bhikkhu.
- `Vitakkasaṇṭhānasuttaṁ niṭṭhitaṁ dasamaṁ` is `The Vitakkasaṇṭhāna Sutta, the
  tenth, is finished.`, as in MN 11 and MN 119.

## Practice Clarifications

- The five methods are a sequence, not a menu. Each one applies only "if,
  while" the one before it is being used, the thinking keeps arising "all
  the same". Force comes last.
- The fifth method is not repression as a habit. It is the last resort, and
  the simile is of a stronger person stopping a weaker one, not of a
  struggle between equals.
- The result of the training is freedom of choice, not the absence of
  thinking: the bhikkhu thinks whatever they want to think.

## Wording Revision: 2026-12-20

- These changes apply the [December 2026 house term decisions](../house-term-decisions-2026-12.md).
- `samādhi` is `collectedness` (`right collectedness`, `born of collectedness`, `the collectedness awakening factor`), and `samāhita` is `collected`, in place of `unification of mind` and `unified`. The earlier wording notes above record the previous choice.
- `cetovimutti` now reads `release of heart` everywhere, in place of `release of mind` and `liberation of mind`; `vimutta` / `vimuccati` read `released`, in place of `freed`, `freedom`, or `liberation`; `cetaso ekodibhāva` now reads `singleness of heart`; and `citta` leaks that read `mind` now read `heart`. Earlier notes above keep the older wording as history.

## Stock Wording: 2026-12-25

- One wording was chosen for each stock phrase and used in every text. Where an
  earlier decision in this file quotes a wording that is listed here as changed,
  this section replaces it.
- `bad, unwholesome thinking` is now `harmful, unwholesome thinking`.
- `becomes direct, and comes into collectedness` is now `becomes single, and
  comes into collectedness`.
- `"Bhadante," the bhikkhus replied` is now `"Bhante," they replied`.

## Readability Review

- Standard: `plain-english-v1`
- Status: `provisional`
- Source check: drafted against the VRI text; every sentence of the
  discourse is rendered, with the two compressed simile frames restored.
- Automated governance review: complete; the full repository suite passed on
  2026-12-16.
- Human read-aloud usability review: optional, not recorded.
- Newcomer comprehension review: optional, not recorded.

## Wave 14 Role

MN 20 is the first Wave 14 queue item. It anchors no orphan record; it was
chosen for reader value, as the practical sequel to MN 19 in the First 12,
and it follows MN 19 in reading set 3.
