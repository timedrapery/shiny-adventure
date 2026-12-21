# Wave 22 Execution Plan

This is the working plan for the next translation wave. A contributor
should be able to clone the repository on another machine, confirm the
baseline, and continue without relying on chat history.

It follows the [Wave 21 execution plan](wave-21-execution-plan.md), which is
complete. This plan is written from a fresh audit run on 2026-12-21, not by
extending Wave 21's ranking.

Status: approved by the owner on 2026-12-21. Complete on 2026-12-21: all ten
queue items are done.

## Baseline

Snapshot date: 2026-12-21.

- 146 governed translation surfaces and 146 generated sutta pages
- 1,162 governed term records
- 685 cited term records: 663 anchored by a translated surface and 22 orphaned
- 477 term records that cite no sutta at all
- 2 orphan major terms: `gantha` (SN 45.174) and `ariya-puggala` (AN 8.59)
- Example sources: 883 checked, 0 failed, 72 unresolved and inconclusive

Do not copy these numbers forward. Regenerate them:

```bash
python scripts/audit_surface_leverage.py --top 20
python scripts/next_sutta_priority_report.py
python scripts/verify_example_sources.py --strict --top 30
python scripts/audit_term_coverage.py
```

## What This Audit Found

- **Wave 21 did what it planned.** The orphan count fell from 33 to 22, as
  the plan said. Term coverage still has no gaps: no partial or missing
  families, and all 1,162 records are reviewed or stable.
- **The orphan measure has run its course.** Every one of the 22 orphans is
  now in one of four places: a bare enumeration (SN 45.174, AN 8.59, SN
  43.4, SN 45.171, AN 10.13, SN 22.15, AN 1.305, AN 7.17), a very long text
  (DN 1, DN 33), a Vinaya citation that is not in the cached VRI books, or
  MN 123, which waits on the `bodhisattva` decision. As in earlier waves,
  the audit searched the VRI text of every published surface for each
  orphan's Pali form. The only hits were not anchors: `appaṇihito phasso` in
  MN 44 is a kind of contact, not the wishless collectedness the record
  governs; `vandanā` in MN 135 is ordinary honor; `pārisuddhi` is the fourth
  jhāna's purity; and `nissaya` in MN 22 is `diṭṭhinissaya`.
- **The larger gap is records that cite nothing.** 477 records have an
  empty `sutta_references`. The leverage audit counts these as dark: no
  running text shows their policy, so nothing stops them drifting. The
  audit searched the published surfaces for each one's headword. After
  setting aside proper names, ordinary words (`atthi`, `purisa`, `satta`),
  and matches inside longer words, **63 records are already shown on a
  published page in the sense the record governs.** Each hit below was
  located in the VRI text of the page named:
  - **Feeling:** `sukha-vedana`, `dukkha-vedana`, and
    `adukkhamasukha-vedana`, in MN 44. These are the whole of the
    sensory-response cluster's dark terms.
  - **Awakening factors:** `sati-`, `dhammavicaya-`, `samadhi-`, and
    `upekkha-sambojjhanga`, with `vivekanissita` and `nirodhanissita`, in
    MN 118.
  - **Practice formulas:** `upekkha-sati-parisuddhi` and `vivekaja` in the
    jhāna formula, and `atappa`, `sampajano`, and `satima` in the
    satipaṭṭhāna formula, all in MN 10; `citta-sankhara` and
    `araddha-viriya` in MN 118; `samatha-vipassana` in AN 4.170;
    `samatha-nimitta` in SN 46.51; `cittabhavana` in MN 36.
  - **Release and the elements:** `nekkhamma-dhatu`, `abyapada-dhatu`, and
    `avihimsa-dhatu` in SN 14.12, published in Wave 21;
    `nirodha-samapatti` in MN 44; `ubhatobhaga-vimutti` in DN 15;
    `ceto-vimutti` in AN 4.5; `dhammaniyama` in SN 12.20.
  - **Conduct and the defilements:** `duccarita` and `sucarita` in SN 3.4;
    `mano-kamma` in MN 61; `makkha`, `thambha`, and `sarambha` in MN 7;
    `ahirika` in MN 8; `asappurisa` in MN 113.
  - **Precepts and rebirth:** `abrahmacariya`, `mala-gandha-vilepana`,
    `nacca-gita-vadita`, and `uccasayana-mahasayana` in AN 8.41; `apaya`
    and `vinipata` in AN 3.39; `tiracchana-yoni` and `pettivisaya` in AN
    6.63; `sagga` in AN 3.65.
  - **The body and the requisites:** `nakha`, `vakka`, `hadaya`, `yakana`,
    `kilomaka`, `pihaka`, `pitta`, `semha`, `udariya`, and `vipubbaka` in
    MN 10; `civara`, `pindapata`, `senasana`, `bhesajja`, and `parikkhara`
    in MN 2; `gilanapaccaya` in Ud 1.10.
  - **Lay life:** `upasaka` in MN 135, `upasika` in MN 122, `anagariya` in
    MN 26, and `kulaputta` in AN 8.54.

  Citing these needs no new translation. It takes the uncited count from
  477 to 414.
- **Two candidates did not hold up.** `anissita` and `santosa` matched only
  inside other words on the pages checked, so they are left out.
- **The emptiness cluster cannot be lit by translation.** Its six uncited
  records (`sunnata-`, `animitta-`, and `appanihita-vimokkha`,
  `sunnata-` and `appanihita-cetosamadhi`, and `vimokkhamukha`) do not
  occur in any sutta in the cached VRI books. `suññato samādhi` occurs only
  in bare lists. These terms come from later literature; their records need
  a note saying so, not a page.
- **`hadaya` is `heart` in MN 10's body list.** The house rendering of
  `citta` is also `heart`. In MN 10 the list makes the organ plain, so this
  plan cites the record as it stands and raises no change.
- **`bodhisatta` is still held for the owner.** It is on seven published
  pages, rendered two ways, and the record is spelled `bodhisattva`. This
  plan leaves it alone, as Wave 21 did.
- **Reading set 1 is still the smallest.** Set 1, Before Any Doctrine, has
  12 texts; sets 2 to 5 have 25 to 45. Every text in this queue is chosen
  for set 1, and each pairs with a published text.
- **Every draft starts from the December 2026 house terms**
  ([decision record](../house-term-decisions-2026-12.md)).
- **Every claimed word below was counted in the VRI root text on
  2026-12-21.**

## Queue

The citation work is split into two batches, so each review stays short.
Short texts follow each batch. No text in this wave is longer than 365 Pali
words.

1. **Citation repair, batch A: 34 practice and doctrine records.** The
   feeling, awakening-factor, practice-formula, release, element, conduct,
   and defilement records named above. Add an example to each record,
   quoting the published surface's Pali and its English as published, and
   add the surface to `sutta_references`. No page changes. The strict
   source verifier must pass for every new example, and the same Pali
   phrase must have the same English in every record that quotes it.
   **Done 2026-12-21** with 33 records. `dhammaniyama` is left out: SN 12.20
   has `dhammaniyāmatā`, which has its own record. The uncited count is 444.
2. **AN 4.55, Samajīvī Sutta.** 170 Pali words. Nakulapitā and Nakulamātā
   ask how they can see each other in the life to come. The Buddha says:
   by sharing confidence, good habits, generosity, and discernment
   (`samasaddh-` verified once, `samasīl-` three times, `abhisamparāy-`
   four). It pairs with SN 22.1, Nakulapitā's other visit, and joins
   reading set 1.
   **Published 2026-12-21** as "To Meet Again".
3. **SN 3.2, Purisa Sutta.** 106 Pali words. Pasenadi asks what arises
   inside a person to their harm. Greed, aversion, and delusion, which
   destroy a person as a bamboo is destroyed by its own fruit (`lobh-`,
   `dos-`, and `moh-` verified twice each, `ahitāya` six times). It pairs
   with AN 3.65 and joins reading set 1.
   **Published 2026-12-21** as "Harm from Within".
4. **AN 8.38, Sappurisa Sutta.** 158 Pali words. A good person born into a
   family is for the welfare of many: parents, partner and children,
   workers, friends, the dead, the king, the devas, and contemplatives,
   like a great rain cloud for the crops (`sappuris-` verified twice,
   `mahāmegh-` once). It pairs with AN 8.54 and joins reading set 1.
   **Published 2026-12-21** as "Like a Great Rain Cloud".
5. **SN 3.5, Attarakkhita Sutta.** 224 Pali words. Pasenadi asks who
   protects themselves. Not those with armies who do wrong: only those who
   act well (`rakkhit-` verified 14 times, `arakkhit-` six). It pairs with
   SN 3.4 and joins reading set 1.
   **Published 2026-12-21** as "Protection from Within".
6. **Citation repair, batch B: 29 records.** The precept, rebirth, body,
   requisite, and lay-life records named above, done as in item 1.
   **Done 2026-12-21** with all 29 records. The uncited count is 415.
7. **AN 3.79, Gandha Sutta.** 267 Pali words. Ānanda asks whether any
   scent goes against the wind. The scent of a good person does: one who
   has gone for refuge, keeps the precepts, and gives freely (`gandh-`
   verified 25 times, `paṭivāt-` 12). It pairs with AN 3.65 and joins
   reading set 1.
   **Published 2026-12-21** as "The Scent That Goes Against the Wind".
8. **AN 5.41, Ādiya Sutta.** 291 Pali words. Five good uses of honest
   wealth, from keeping oneself and one's family happy to giving to
   renunciants and brahmins (`ādiy-` verified 15 times, `bhog-` 23). It
   pairs with AN 4.62 and joins reading set 1.
   **Published 2026-12-21** as "Five Good Uses of Wealth".
9. **AN 5.43, Iṭṭha Sutta.** 307 Pali words. Long life, beauty, happiness,
   fame, and heaven are wished for and hard to get. They do not come from
   prayer, only from the practice that leads to them (`iṭṭh-` verified 10
   times, `āyācan-` and `patthan-` four). It pairs with AN 4.62 and joins
   reading set 1.
   **Published 2026-12-21** as "Not by Prayer".
10. **SN 3.1, Dahara Sutta.** 365 Pali words. Pasenadi doubts that a young
    teacher can be fully awakened. The Buddha names four things not to look
    down on for being young: a prince, a snake, a fire, and a bhikkhu
    (`dahar-` verified 16 times). It pairs with SN 3.25 and joins reading
    set 1.
    **Published 2026-12-21** as "Four Not to Look Down On".

Expected result: the uncited count falls from 477 to 414, the
sensory-response cluster has no dark terms, and reading set 1 grows from 12
texts to 20. The 22 orphans stay, for the reasons given above.

Result: the uncited count fell from 477 to 415, one short of the target
because `dhammaniyama` was left out of batch A. Reading set 1 grew from 12
texts to 20, and the 22 orphans stay.

## Off The Queue, And Why

- **DN 1, DN 14, DN 33** — real anchors, deferred on length again (7,727
  to 8,574 Pali words).
- **The bare enumerations** — they hold the two orphan majors and most of
  the remaining orphans. This is cluster-sheet work, not reader pages.
- **The emptiness `vimokkha` records** — no sutta source; they need a note
  in each record, which a later wave can add.
- **SN 47.7, AN 3.101, AN 4.159, SN 22.100, AN 4.95** — still good, still
  not filling a reading-set gap.
- **Khp 1 and the Vinaya citations** — not located in the cached VRI books.
- **MN 123** — still waiting for a decision on `bodhisattva`.

## Packet Required for Every Sutta

As in the [Wave 13 plan](wave-13-execution-plan.md#packet-required-for-every-sutta):
source and boundary, term-family inventory, translation, notes, `Before you
read` introduction and registry metadata, regenerated reader, roadmap and
changelog, clean gates. After merge, publish the same source revision to the
homepage reader.

The citation batches need only the record edits, the regenerated reports,
and clean gates. They change no page, so they need no homepage release.

## Validation Gates

```bash
python scripts/verify_example_sources.py --strict --top 30
python scripts/run_checks.py
python -m mkdocs build --strict
```
