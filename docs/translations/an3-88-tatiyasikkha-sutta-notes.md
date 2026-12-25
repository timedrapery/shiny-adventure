# AN 3.88 Translation Notes

This document records the source and editorial decisions for
[AN 3.88: Tatiyasikkhā Sutta](an3-88-tatiyasikkha-sutta.md).

## Source Base

- Primary source: SuttaCentral Bilara Mahāsaṅgīti root text, segment IDs
  `an3.88:1.1`–`an3.88:3.3`, stored locally in
  `.bilara-cache/an3.88_root-pli-ms.json`.
- Source check, 2026-12-25: the Pali text of AN 3.88 in the Chaṭṭha Saṅgāyana
  edition (VRI, Aṅguttaranikāya, Tikanipātapāḷi), read through
  `scripts/vri_source.py`. 230 Pali words.
- Canonical reader source: <https://suttacentral.net/an3.88/pli/ms>.
- Cross-check: Bhikkhu Sujato's published English segmentation in
  SuttaCentral's Bilara data was used to confirm the source boundary and the
  five non-returner categories. Its wording does not govern this edition.
- The source has about 230 Pali words after collection and chapter headings are
  excluded.
- The title `Tatiyasikkhāsutta` means "The Third Discourse on Training."

## Term-Family Inventory

The source brings several already-governed families together in running prose:

- `sikkhā` and `sikkhāpada`: `training` and `training rule`
- `adhisīla`, `adhicitta`, and `adhipaññā`: `higher conduct`, `higher
  mind`, and `higher discernment`
- `sīla`, `samādhi`, and `paññā`: `conduct`, `unification of mind`, and
  `discernment`
- `brahmacariya`: `spiritual life`
- `āsava`, `khaya`, `cetovimutti`, and `paññāvimutti`: `outflows`,
  `wearing away`, `release of mind`, and `release through discernment`
- `saṃyojana`, `loka`, and `dukkha`: `fetter`, `world`, and
  `dissatisfaction`

The main collision is structural rather than lexical. The compounds in the
opening are names of trainings, while the next paragraph uses their three
domains without the `adhi-` prefix. The translation therefore says `training
in higher conduct` but later says `fulfills conduct, unification of mind, and
discernment`.

## Governing Decisions

- **More than 150 rules are recited every two weeks.** `sādhika ...
  diyaḍḍhasikkhāpadasataṃ` is an amount above one and a half hundred.
  `anvaddhamāsaṃ` is the half-monthly recitation, expressed in ordinary English
  as `every two weeks` rather than `fortnightly`.
- **The people entering training are described, not labeled.** `attakāmā
  kulaputtā` is translated `young men from respectable families who want what
  is good for themselves`. This keeps the male historical setting while
  avoiding the opaque governed label `good-family sons` on the reader surface.
- **The three compounds stay visibly connected to training.** The list uses
  `training in higher conduct`, `training in higher mind`, and `training in
  higher discernment`. This applies the stable headword renderings without
  turning the compounds into three unexplained abstract qualities.
- **Minor faults do not erase the path.** `āpajjati ... vuṭṭhāti` refers to
  committing a lesser offense and completing the prescribed restoration.
  `Make things right and return to good standing` states both movements in
  language a reader does not need monastic legal training to understand.
- **`abhabbatā` is made explicit from context.** The Pali says the practitioner
  is not thereby incapable, without repeating the object. `Incapable of
  success` anticipates the closing contrast between complete and partial
  success and prevents a dangling `incapable of that` in English.
- **The release formula reuses the AN 4.5 control.** `āsavānaṃ khayā` is
  `with the wearing away of the outflows`; `cetovimutti` and
  `paññāvimutti` remain separately audible as `release of mind` and `release
  through discernment`; and the realization occurs `here and now`.
- **`taṃ ... anabhisambhavaṃ appaṭivijjhaṃ` is `if they do not get that
  far`.** This plain sentence carries the repeated pair of not attaining and
  not penetrating without making each rung sound like a legal formula.
- **The five non-returner types are translated as outcomes.** The source names
  `antarāparinibbāyī`, `upahaccaparinibbāyī`,
  `asaṅkhāraparinibbāyī`, `sasaṅkhāraparinibbāyī`, and
  `uddhaṃsoto akaniṭṭhagāmī`. The reader gets the distinctions—between
  lives, soon after rebirth, without extra effort, with extra effort, and
  upstream to Akaniṭṭha—without having to learn five Pali labels first.
  `Akaniṭṭha` is retained as a proper name and glossed as the Highest Realm.
- **The three stream-enterer outcomes are also descriptive.** `ekabījī`,
  `kolaṅkolo`, and `sattakkhattuparamo` become one more human life, rebirth
  in two or three families, and at most seven rebirths among gods and humans.
  The details are in the source itself, so the English foregrounds them rather
  than the traditional category names.
- **`avañjha` is `not wasted`.** The agricultural image literally says the
  rules are not barren or fruitless. `None of these training rules is wasted`
  states the practical force in contemporary English and joins it to the
  immediately preceding full/partial contrast.

## Repetition Handling

Segments `2.7`–`2.11` repeat the same lead-in and the complete wearing away of
the five lower fetters before naming one outcome each. The translation prints
that shared condition once and presents the five outcomes as a list. Segments
`2.13`–`2.15` similarly repeat the wearing away of three fetters; that shared
condition is also printed once before a list. No attainment or condition is
removed.

## Reader Placement

The discourse follows SN 45.8 in Stage 2. After the path has been named and
defined, AN 3.88 gives a second organizing frame: all the detailed training can
be gathered into conduct, the mind, and discernment. The newcomer introduction
explicitly tells readers that the technical middle ladder is evidence for the
closing point, not a list they must memorize.

## Wording Revision: 2026-11-08

- By explicit editorial decision, this translation follows Dhammarato's
  teaching usage, recorded in the
  [talk transcripts profile](../dhammarato-talk-transcripts-profile.md).
- `samādhi` and its compounds now use `unification of mind`, or the compact
  `unification` inside compounds (for example `right unification of mind`,
  `born of unification`), in place of `composure`.

## Wording Revision: 2026-12-20

- These changes apply the [December 2026 house term decisions](../house-term-decisions-2026-12.md).
- `samādhi` is `collectedness` (`right collectedness`, `born of collectedness`, `the collectedness awakening factor`), and `samāhita` is `collected`, in place of `unification of mind` and `unified`. The earlier wording notes above record the previous choice.
- `cetovimutti` now reads `release of heart` everywhere, in place of `release of mind` and `liberation of mind`; `vimutta` / `vimuccati` read `released`, in place of `freed`, `freedom`, or `liberation`; `cetaso ekodibhāva` now reads `singleness of heart`; and `citta` leaks that read `mind` now read `heart`. Earlier notes above keep the older wording as history.
- `sīla` now reads `habits` where it fits best, often `good habits` where the text praises it, with `conduct` kept where it reads better. How you conduct yourself is often your habit. `adhisīla` is `higher habits` and `adhicitta` is `higher heart`. Other words rendered `conduct` (`caraṇa`, `samācāra`, `duccarita`) are unchanged. Earlier notes above keep the older wording as history.
- `brahmacariya` now reads `holy life`, in place of `spiritual life`: what is more holy than to see dissatisfaction and bring it to an end? `Celibate life` stays where the Pali means abstaining from sex. Earlier notes above keep the older wording as history.
Word slips fixed under the December 2026 house term decisions (docs/house-term-decisions-2026-12.md): `kusala` and `akusala` read `wholesome` and `unwholesome` in place of `skillful` and `unskillful`; `saddhā` reads `confidence` in place of `faith`; `moha` reads `delusion` in place of `confusion`; `ottappa` reads `moral caution` in place of `concern`; `kamma` reads `action` in place of `kamma` or `deed`; `appamāda` and `pamāda` read `heedful` and `heedless` in place of `diligent` and `negligent`; and `anariya` reads `not noble` in place of `ignoble`.

## Source Check and Wording Revision: 2026-12-25

- Every sentence was compared with the Chaṭṭha Saṅgāyana text. Everything the
  Pali says is now said in full, also where the printed Pali has `…pe…`.
- Each attainment has its own sentence, and `If they do not reach that and do
  not penetrate it` is repeated each time. The five ways and the three kinds of
  stream-enterer had been two lists.
- The names `ekabījī`, `kolaṃkola`, and `sattakkhattuparama` are now translated:
  `one-seeder`, `family-to-family`, and `seven-times-at-most`.
- `Diṭṭheva dhamme` is `in this very life`. It had been `here and now`.
- `Na hi mettha abhabbatā vuttā` is `I have not said that this makes them
  incapable`. The words `of success` had been added.
- `Bhikkhus` is back wherever the Buddha says it.

## Stock Wording: 2026-12-25

- One wording was chosen for each stock phrase and used in every text. Where an
  earlier decision in this file quotes a wording that is listed here as changed,
  this section replaces it.
- `among gods and humans seven` is now `among devas and humans seven`.

## Readability Review

- Standard: `plain-english-v1`
- Status: `provisional`
- Source-fidelity check: made while drafting, against the cited segmented
  Pali. This was not an independent sign-off, and none is recorded in
  `reviews/newcomer-review-ledger.json`.
- Source check, 2026-12-25: complete; every sentence was compared with the VRI
  text, and the changes are listed in the section dated that day. This is not a
  source-fidelity sign-off, which is still pending.
- Automated governance review: complete; all 513 tests and the full repository
  suite passed on 2026-12-25.
- Human read-aloud usability review: pending.
- Newcomer comprehension review: pending.

This surface remains provisional until the human reviews are recorded.

## Wave 9 Role

AN 3.88 is the third Wave 9 surface. It anchors the previously orphaned major
term `adhicitta` in its full three-training context and replaces the false AN
4.41 leverage signal documented in the Wave 9 audit.
