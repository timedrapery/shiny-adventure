# Wave 17 Execution Plan

This is the working plan for the next translation wave. A contributor
should be able to clone the repository on another machine, confirm the
baseline, and continue without relying on chat history.

It follows the [Wave 16 execution plan](wave-16-execution-plan.md), which is
complete. This plan is written from a fresh audit run on 2026-12-20, not by
extending Wave 16's ranking.

Status: approved by the owner on 2026-12-20. All eight queue items are
published; the wave is complete.

## Baseline

Snapshot date: 2026-12-20.

- 106 governed translation surfaces and 106 generated sutta pages
- 1,162 governed term records
- 684 cited term records: 622 anchored by a translated surface and 62 orphaned
- 4 orphan major terms: `asaññā` (DN 1), `gantha` (SN 45.174), `appaṇihita`
  (SN 43.4), and `ariya-puggala` (AN 8.59)

Do not copy these numbers forward. Regenerate them:

```bash
python scripts/audit_surface_leverage.py --top 20
python scripts/next_sutta_priority_report.py
python scripts/verify_example_sources.py --strict --top 30
python scripts/audit_term_coverage.py
```

## What This Audit Found

- **The orphan majors have not moved.** Three sit in bare lists (SN 45.174,
  SN 43.4, AN 8.59). The fourth, `asaññā`, is in DN 1 at 7,727 Pali words.
- **Three short texts each anchor an orphan record.** AN 4.67 anchors
  `paritta`, AN 7.16 anchors `aniccānupassanā`, and SN 48.43 anchors
  `indriyabala`. Each is under 310 Pali words.
- **Term coverage has no gaps.** `audit_term_coverage.py` reports no partial
  or missing families and no ranked missing candidates. All 1,162 records are
  reviewed or stable.
- **The five texts held from Wave 16 still earn a place.** MN 107, MN 128,
  AN 3.33, Snp 2.1, and AN 5.161 fill gaps in the reading sets: the gradual
  training, meditation trouble, conceit, protection verses, and resentment.
- **This is the first wave written in the December 2026 house terms**
  ([decision record](../house-term-decisions-2026-12.md)). Every draft starts
  from those renderings.
- **Every claimed word below was counted in the VRI root text on
  2026-12-20.**

## Queue

Short texts come first, so the wave builds momentum before the longer
Majjhima texts.

1. **AN 5.161, Paṭhamaāghātapaṭivinaya Sutta.** 110 Pali words. Five ways to
   remove resentment when it arises: friendliness, compassion, equanimity,
   not attending to the person, and ownership of action (`āghāt-` verified 14
   times). It pairs with MN 21 and AN 5.57.
   **Published 2026-12-20** as "Five Ways to Let Go of Animosity".
2. **AN 7.16, Aniccānupassī Sutta.** 133 Pali words. Seven people worthy of
   gifts, each contemplating impermanence (`aniccānupass-` verified three
   times, `parinibb-` four). Anchors the orphan `aniccānupassanā` record.
   **Published 2026-12-20** as "Seven Who Watch Impermanence".
3. **AN 3.33, Sāriputta Sutta (VRI numbering).** 164 Pali words. The Buddha
   says he could teach briefly or in detail, but few understand. Sāriputta asks
   him to teach. The training is to have no I-making, mine-making, or
   underlying tendency to conceit about this conscious body or anything
   outside it (`ahaṅkār-`, `mamaṅkār-`, and `mānānusay-` each verified six
   times). It closes with a verse from the Pārāyana, Udaya's question.
   **Published 2026-12-20** as "No 'I', No 'Mine'".
4. **AN 4.67, Ahirāja Sutta.** 213 Pali words. After a bhikkhu dies of a
   snakebite, the Buddha teaches friendliness toward the four royal families
   of snakes, and a protection verse (`mett-` verified 13 times, `paritt-`
   twice). Anchors the orphan `paritta` record.
   **Published 2026-12-20** as "Friendliness for the Snakes".
5. **SN 48.43, Sāketa Sutta.** 308 Pali words. The five faculties are the five
   strengths, like one river seen as one stream or two (`indriy-` verified 27
   times, `bal-` 26). Anchors the orphan `indriyabala` record and tests the
   `strengths` rendering from the December decisions.
   **Published 2026-12-20** as "One Stream or Two".
6. **Snp 2.1, Ratana Sutta.** 346 Pali words. The Jewel verses, a protection
   chant still recited daily (`ratan-` verified 14 times). It tests the
   Dhamma, Saṅgha, and `nibbāna` renderings in verse.
   **Published 2026-12-20** as "The Three Jewels".
7. **MN 107, Gaṇakamoggallāna Sutta.** 1,117 Pali words. The gradual
   training, step by step, told to an accountant (`anupubb-` verified 18
   times; sense restraint, moderation in eating, wakefulness, and
   remembering with clear knowing each verified three or four times). The
   Buddha calls himself one who only shows the way (`maggakkhāyī` twice).
   **Published 2026-12-20** as "One Step at a Time".
8. **MN 128, Upakkilesa Sutta.** 2,244 Pali words. The quarrel at Kosambī,
   and the Buddha's own account of the defilements that broke up his light
   and collectedness before his awakening (`upakkiles-` verified 46 times,
   `obhās-` 40, `samādhi` 47). The eleven defilements test the `vicikicchā`,
   `thinamiddha`, and `amanasikāra` records.
   **Published 2026-12-20** as "When the Light Fades".

## Off The Queue, And Why

- **DN 1, DN 14, DN 33, MN 77** — real anchors, deferred on length again
  (4,351 to 8,574 Pali words). DN 1 holds the orphan major `asaññā`; MN 77
  holds the nine `kasiṇa` orphans. A long-text wave could take one of them.
- **SN 45.171-174, SN 43.4, AN 7.11, SN 22.105, AN 8.59, AN 10.13** — bare
  enumerations. They hold three of the four orphan majors. This is
  cluster-sheet work, not reader pages.
- **SN 50.1** — 152 Pali words, but VRI gives it as an abbreviated run of
  twelve discourses (`1-12`). It is list work, not a reader page.
- **SN 35.23, Sabba** — 65 Pali words. Famous, but short; better paired with
  its neighbors in a later batch.
- **Khp 1, AN 1.49-52, and the Vinaya citations** — still not located in the
  cached VRI books.
- **MN 123** — still waiting for a decision on Sanskrit spelling-pointer
  records (`bodhisattva`).

## Packet Required for Every Sutta

As in the [Wave 13 plan](wave-13-execution-plan.md#packet-required-for-every-sutta):
source and boundary, term-family inventory, translation, notes, `Before you
read` introduction and registry metadata, regenerated reader, roadmap and
changelog, clean gates. After merge, publish the same source revision to the
homepage reader.

## Validation Gates

```bash
python scripts/verify_example_sources.py --strict --top 30
python scripts/run_checks.py
python -m mkdocs build --strict
pnpm exec playwright test
```

## Definition of Wave Completion

Wave 17 is complete when all eight queue items are published on both
sites, their source examples pass the strict verifier, and the full checks
pass. After the last item, run a fresh audit and write a new plan from it.
