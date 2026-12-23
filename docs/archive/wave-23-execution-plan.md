# Wave 23 Execution Plan

This is the working plan for the next translation wave. A contributor
should be able to clone the repository on another machine, confirm the
baseline, and continue without relying on chat history.

It follows the [Wave 22 execution plan](wave-22-execution-plan.md), which is
complete. This plan is written from a fresh audit run on 2026-12-22, not by
extending Wave 22's ranking.

Status: approved by the owner on 2026-12-22. Complete on 2026-12-23: all nine
queue items are done.

## Baseline

Snapshot date: 2026-12-22.

- 154 governed translation surfaces and 154 generated sutta pages
- 1,162 governed term records
- 747 cited term records: 725 anchored by a translated surface and 22 orphaned
- 415 term records that cite no sutta at all
- 2 orphan major terms: `gantha` (SN 45.174) and `ariya-puggala` (AN 8.59)
- Example sources: 945 checked, 0 failed, 72 unresolved and inconclusive

Do not copy these numbers forward. Regenerate them:

```bash
python scripts/audit_surface_leverage.py --top 20
python scripts/next_sutta_priority_report.py
python scripts/verify_example_sources.py --strict --top 30
python scripts/audit_term_coverage.py
```

## What This Audit Found

- **Wave 22 did what it planned, less one record.** The uncited count fell
  from 477 to 415. The 22 orphans are the same 22, for the same reasons.
- **Wave 22's search missed records spelled without diacritics.** It compared
  each headword with the Pali text letter by letter. The data dictionary asks
  for full diacritics in `term`, but about 160 records do not have them, and
  121 of those cite nothing: `pathavi-dhatu` for `pathavīdhātu`, `khelo` for
  `kheḷo`, `yonisomanasikara` for `yonisomanasikāra`. The search passed over
  them without a warning. This audit compared the letters without diacritics.
- **67 more records are already shown on a published page, with the page's
  wording the same as the record's.** Each was located in the VRI text of the
  page named, and the record's English was found in the translation:
  - **Conduct and speech:** `adinnadana-veramani`, `musavada-veramani`, and
    `panatipata-veramani` in MN 141; `abrahmacariya-veramani` in SN 45.8; `pharusa-vaca`, `pisuna-vaca`, and
    `samphappalapa` in MN 41; `ajiva`, `sankappa`, and `vayama` in MN 117;
    `kaya-kamma` and `vaci-kamma` in MN 61; `papa-kamma` in AN 3.100.
  - **The elements:** `pathavi-`, `apo-`, `tejo-`, and `akasa-dhatu` in MN
    62; `mahabhuta` in MN 9.
  - **Recognitions:** `asubha-`, `viraga-`, `nirodha-`, and
    `sabbaloke-anabhirata-sanna` in AN 10.60.
  - **The body:** `kesa`, `loma`, `danta`, `taco`, `mamsa`, `atthi`,
    `atthiminja`, `papphasa`, `anta`, `antaguna`, `karisa`, `pubba`, `medo`,
    `vasa`, and `mutta` in MN 10.
  - **Practice:** `yonisomanasikara` in SN 55.5 and `ayonisomanasikara` in
    MN 2; `viriya-sambojjhanga`, `viraganissita`, and `patinissagga` in MN
    118; `satta-bojjhanga` in SN 46.1; `cattaro-iddhipada` in MN 77;
    `cetosamadhi` in MN 121; `jagariya` in MN 107; `patisallana` in MN 62;
    `aveccappasada` in MN 7; `abhisamaya` in SN 12.65; `phassayatana` in AN
    4.10; `sakadagami-phala` and `anagami-phala` in AN 8.51.
  - **People and places:** `kalyana-mitta` in SN 45.2, `papaka-mitta` in MN
    2, `acariya` in SN 47.19, `paribbajaka` in MN 11, `gahapati` in SN 22.1,
    `khattiya` in SN 3.1, `upatthaka` in Ud 4.1, `devaputta` in AN 4.45,
    `itthi` and `purisa` in MN 135, `satta` in MN 9, `kutagara` in AN 8.51,
    `vassavasa` in MN 77, `manussaloka` and `devaloka` in AN 6.63.
- **27 more are shown on a page, but the page and the record do not agree.**
  This is the drift that an uncited record allows. The pages follow the house
  terms, and the records are old:

  | Record | Record says | Page says | Where |
  | --- | --- | --- | --- |
  | `rupa-`, `sadda-`, `gandha-`, `rasa-`, `photthabba-`, `dhamma-tanha` | craving for ... | ignorant wanting for ... | MN 9 |
  | `vayo-dhatu` | wind element | air element | MN 62 |
  | `nharu` | sinews | tendons | MN 10 |
  | `khelo` | spittle | saliva | MN 10 |
  | `singhanika` | nasal mucus | mucus | MN 10 |
  | `lasika` | joint fluid | joint-fluid | MN 10 |
  | `uddhumataka` | bloated corpse | bloated | MN 10 |
  | `vinilaka` | discolored corpse | livid | MN 10 |
  | `niramisa-sukha` | unworldly ease | unworldly pleasant feeling | MN 10 |
  | `kaya-passaddhi` | tranquility of the mental body | bodily relaxation | SN 46.51 |
  | `citta-passaddhi` | tranquility of mind | relaxation of the heart | SN 46.51 |
  | `ditthadhamma-sukha-vihara` | pleasant abiding here and now | living in satisfaction in this very life | AN 4.41 |
  | `patisankha-yoniso` | wise reflection | reflecting wisely | MN 2 |
  | `yoniso-patisankha` | careful consideration | reflecting wisely | MN 2 |
  | `satima-sampajano` | remembering and clearly aware | remembering and clearly knowing | SN 45.8 |
  | `upadhi-viveka` | seclusion from acquisitions | seclusion from supports | MN 64 |
  | `puggala` | individual | person | AN 3.100 |
  | `anagara` | homeless life | homelessness | AN 8.51 |
  | `bhikkhu-sangha` | bhikkhu sangha | Saṅgha of bhikkhus | MN 118 |
  | `rukkhamula` | foot of a tree | root of a tree | MN 118 |
  | `vikala-bhojana` | untimely eating | eating at the wrong time | AN 8.41 |
  | `kaya-gata` | gone to the body | directed to the body | MN 119 |

- **About 110 uncited records name terms that no sutta in the cached VRI books
  uses.** Most come from later literature: the conditional relations
  (`adhipati-paccaya` and its list), the insight knowledges, the `access` and
  `absorption` kinds of `samādhi`, and the six doors. Citing a sutta for them
  is not possible. Each needs a note that says where the term comes from.
- **Some hits did not hold up and are left out.** `arammana` is a `foothold`
  for Māra in SN 47.6, not the object of thought that the record governs.
  `kaya-viveka`, `kamma-paccaya`, `punna-kamma`, `parivasa`, and `upanissaya`
  matched only parts of other words.
- **Two short texts would each show a whole family of uncited records.** AN 7.6
  has all seven kinds of wealth. AN 4.19 has all four ways of going wrong
  through bias. No published page shows either family.
- **Reading set 1 now has 20 texts;** sets 2 to 5 have 45, 37, 27, and 25. So
  this queue is chosen for what each text adds, not to fill one set.
- **Every claimed word below was counted in the VRI root text on
  2026-12-22.**

## Queue

1. **Citation repair, batch A: the 67 records that agree.** Add an example to
   each record, quoting the published surface's Pali and its English as
   published, and add the surface to `sutta_references`. In the same edit,
   give each headword its diacritics. No page changes. The strict source
   verifier must pass for every new example. **Done 2026-12-22.** The uncited
   count is 348.
2. **AN 4.19, Tatiyaagati Sutta.** 67 Pali words. Four ways of going wrong, by
   desire, aversion, delusion, and fear, and the four ways of not going
   wrong, with a verse about the waning and the waxing moon (`chandāgat-` and
   `bhayāgat-` verified twice each). It shows `chandagati`, `dosagati`,
   `bhayagati`, and `mohagati`, pairs with AN 3.65, and joins set 1.
   **Published 2026-12-22** as "Four Ways Bias Leads Us Wrong".
3. **AN 7.6, Vitthatadhana Sutta.** 202 Pali words. Seven kinds of wealth that
   do not depend on money: confidence, good habits, conscience, caution,
   learning, generosity, and discernment (`dhan-` verified 29 times). It shows
   all seven `-dhana` records, pairs with AN 5.41, and joins set 1.
   **Published 2026-12-22** as "Seven Kinds of Wealth".
4. **Drift repair, batch B: the 27 records that do not agree.** Change each
   record to the published wording, keep the old wording as an alternative or
   discouraged rendering, then cite the page as in item 1. No page changes.
   **Done 2026-12-22.** The six kinds of craving moved to discouraged
   renderings. The other old wordings stay as alternatives.
5. **AN 4.37, Aparihāniya Sutta.** 277 Pali words. Four practices that keep a
   bhikkhu from falling away: good habits, guarded senses, moderation in
   eating, and wakefulness (`mattaññ-` and `jāgariy-` verified four times
   each). It shows `bhojane-mattannuta`, pairs with MN 107, and joins set 3.
   **Published 2026-12-22** as "Four Practices That Keep You From Falling Away".
6. **SN 47.7, Makkaṭa Sutta.** 262 Pali words. A monkey touches a tar trap
   with one hand, then with the other hand, its feet, and its mouth
   (`makkaṭ-` verified eight times). It is the next text after SN 47.6, the
   quail and the hawk, and joins set 3.
   **Published 2026-12-22** as "The Monkey and the Tar Trap".
7. **SN 46.2, Kāya Sutta.** 466 Pali words. The hindrances and the awakening
   factors each live on food, as the body does (`āhār-` verified 48 times,
   `yonisomanasikār-` 12, counting its negative). It pairs with SN 46.51 and
   joins set 3.
   **Published 2026-12-23** as "What the Mind Lives On".
8. **SN 22.100, Dutiyagaddulabaddha Sutta.** 276 Pali words. A dog on a leash
   runs around a post, and the mind paints pictures as a painter does
   (`gaddul-` verified once, `citt-` 25 times). It pairs with SN 22.95 and
   joins set 4.
   **Published 2026-12-23** as "The Dog on a Leash and the Painted Picture".
9. **Headword spelling.** Give full diacritics to the remaining records
   without them, about 95 after the items above. `normalized_term` and filenames
   do not change. Add a lint check for any headword whose spelling differs
   from the VRI text only in its diacritics.
   **Done 2026-12-23.** 134 records changed. The check compares each headword
   with the spelling of the same word in the other records, so it needs no
   copy of the VRI text.

Expected result: the uncited count falls from 415 to 309. Items 1 and 4 cite
94 records, and items 2, 3, and 5 show 12 more. No record without diacritics
remains, and the next audit cannot miss one for this reason. The 22 orphans
stay.

Result: the uncited count fell from 415 to 308, one more than the target.
Reading set 1 grew from 20 texts to 22, set 3 from 37 to 40, and set 4 from 27
to 28.

## Decision From The Owner

**`jarāmaraṇa` is `aging and dying` on every page.** Most pages had it, but
MN 38, MN 1, SN 3.25, and SN 12.15 said `aging and death`. The owner approved
this plan's recommendation on 2026-12-22, and those pages changed the same
day. Two places keep `aging and death`, because their Pali is two separate
words: MN 63 (`atthi jarā, atthi maraṇaṃ`), which this plan first listed by
mistake, and the closing verse of SN 3.25 (`jarā ca maccu ca`).

## Off The Queue, And Why

- **DN 1, DN 14, DN 33** — deferred on length again.
- **The bare enumerations**, now with AN 4.133 (23 words, four kinds of
  person) — cluster-sheet work, not reader pages.
- **The later-literature records** — each needs a source note. That is a wave
  of its own.
- **AN 5.28, AN 4.159, AN 4.95, SN 3.18** — good texts that show no uncited
  record this queue does not already reach.
- **Khp 1 and the Vinaya citations** — not located in the cached VRI books.
- **MN 123** — still waiting for a decision on `bodhisattva`.

## Packet Required for Every Sutta

As in the [Wave 13 plan](wave-13-execution-plan.md#packet-required-for-every-sutta):
source and boundary, term-family inventory, translation, notes, `Before you
read` introduction and registry metadata, regenerated reader, roadmap and
changelog, clean gates. After merge, publish the same source revision to the
homepage reader, with a preview image for each new text.

The record batches change no page, so they need no homepage release.

## Validation Gates

```bash
python scripts/verify_example_sources.py --strict --top 30
python scripts/run_checks.py
python -m mkdocs build --strict
```
