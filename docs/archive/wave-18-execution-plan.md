# Wave 18 Execution Plan

This is the working plan for the next translation wave. A contributor
should be able to clone the repository on another machine, confirm the
baseline, and continue without relying on chat history.

It follows the [Wave 17 execution plan](wave-17-execution-plan.md), which is
complete. This plan is written from a fresh audit run on 2026-12-20, not by
extending Wave 17's ranking.

Status: approved by the owner on 2026-12-20. Complete: all eight texts are
published.

## Baseline

Snapshot date: 2026-12-20.

- 114 governed translation surfaces and 114 generated sutta pages
- 1,162 governed term records
- 684 cited term records: 625 anchored by a translated surface and 59 orphaned
- 4 orphan major terms: `asaññā` (DN 1), `gantha` (SN 45.174), `appaṇihita`
  (SN 43.4), and `ariya-puggala` (AN 8.59)
- Example sources: 850 checked, 0 failed, 72 unresolved and inconclusive

Do not copy these numbers forward. Regenerate them:

```bash
python scripts/audit_surface_leverage.py --top 20
python scripts/next_sutta_priority_report.py
python scripts/verify_example_sources.py --strict --top 30
python scripts/audit_term_coverage.py
```

## What This Audit Found

- **The orphan ranking is spent.** Wave 17 anchored three orphans
  (`paritta`, `aniccānupassanā`, `indriyabala`), taking the count from 62 to
  59. Every remaining orphan sits in a bare enumeration or in a text of
  4,351 Pali words or more (DN 1, MN 77, DN 33, DN 14).
- **Term coverage has no gaps.** `audit_term_coverage.py` reports no partial
  or missing families and no ranked missing candidates. All 1,162 records are
  reviewed or stable.
- **The emptiness cluster stays dark for a structural reason.** Its orphan
  records (`suññata-samādhi`, `animitta-samādhi`, `appaṇihita-samādhi`) cite
  only SN 43.4, a 16-word list, and DN 33. No short running text rescues
  them; this is cluster-sheet work.
- **So Wave 18 is chosen for reader value, as Wave 17 was.** The audit
  looked for well-known texts that fill gaps in the reading sets and pair
  with texts already published. Each queue item below names its pair.
- **Every draft starts from the December 2026 house terms**
  ([decision record](../house-term-decisions-2026-12.md)).
- **Every claimed word below was counted in the VRI root text on
  2026-12-20.**

## Queue

Short texts come first, so the wave builds momentum before the longer
Majjhima texts.

1. **Dhp 33-43, Cittavagga.** 111 Pali words across 11 verses. The
   Dhammapada chapter on the heart: hard to guard, quick to flit, made
   straight by the wise like an arrow (`citt-` verified 12 times). It is the
   first place `citta` as `heart` carries a whole chapter, and it joins the
   five Dhammapada chapters already published.
   **Published 2026-12-20** as "Guarding the Heart".
2. **AN 8.53, Saṅkhitta Sutta (Gotamī).** 149 Pali words. Mahāpajāpatī
   Gotamī asks for a short teaching; the Buddha gives eight tests for what is
   and is not the Dhamma (`virāg-` verified twice, `saṃyog-` four times,
   `apacay-` twice). It pairs with AN 3.65, the other "how do I know what to
   trust" text.
   **Published 2026-12-20** as "Where Does It Lead?".
3. **Iti 22, Mettā Sutta.** 161 Pali words. "Do not be afraid of merit,
   bhikkhus": the Buddha recalls seven years of developing friendliness and
   what came of it (`puññ-` verified four times, `mett-` twice). It pairs
   with Iti 27 and AN 4.67.
   **Published 2026-12-20** as "Do Not Be Afraid of Doing Good".
4. **Ud 4.1, Meghiya Sutta.** 763 Pali words. Meghiya leaves the Buddha to
   meditate alone in a mango grove and is overrun by thoughts. The Buddha
   names five things that ripen release of heart, starting with a good
   friend (`kalyāṇamitt-` verified five times, `cetovimutt-` seven). It joins
   Ud 1.10 and Ud 8.3 and pairs with SN 45.2.
   **Published 2026-12-20** as "Before You Go Off Alone".
5. **AN 6.55, Soṇa Sutta.** 817 Pali words. Soṇa has worked so hard at
   walking meditation that his feet bleed. The Buddha asks how a lute sounds
   when its strings are too tight or too loose (`vīṇ-` verified seven
   times, `vīriy-` six, `samat-` four). It pairs with MN 128's quail similes
   on too much and too little energy.
   **Published 2026-12-20** as "Tuning the Strings".
6. **AN 3.100, Loṇakapalla Sutta.** 822 Pali words. A pinch of salt makes a
   cup of water undrinkable but does nothing to the river Ganges: the same
   bad action weighs differently on different people (`loṇ-` verified ten
   times, `kamm-` 29, `appamāṇ-` five). It pairs with MN 135 and answers the
   question newcomers ask after reading it.
   **Published 2026-12-20** as "A Pinch of Salt".
7. **MN 58, Abhayarājakumāra Sutta.** 960 Pali words. Prince Abhaya is sent
   with a trick question about harsh speech. The Buddha answers with a child
   who has swallowed a stick, and sorts speech by whether it is true,
   beneficial, and welcome, and by timing (`vāc-` verified 32 times,
   `appiy-` 12, `kālaññ-` twice). It fills the right-speech gap in the
   ethics set.
   **Published 2026-12-20** as "True, Helpful, and Well Timed".
8. **MN 72, Aggivaccha Sutta.** 1,516 Pali words. Vacchagotta asks the ten
   questions the Buddha sets aside, including where a Tathāgata goes after
   death. The answer is a fire that has gone out: it does not go east or
   west (`aggi` verified 18 times, `tathāgat-` 38, `diṭṭhigat-` six,
   `gambhīr-` six). It pairs with MN 63 and is the text readers ask for
   after it.
   **Published 2026-12-20** as "The Fire That Went Out".

## Off The Queue, And Why

- **DN 1, DN 14, DN 33, MN 77** — real anchors, deferred on length again
  (4,351 to 8,574 Pali words). DN 1 holds the orphan major `asaññā`; MN 77
  holds the nine `kasiṇa` orphans. A long-text wave could take one of them.
- **SN 45.171-174, SN 43.4, AN 7.11, SN 22.105, AN 8.59, AN 10.13** — bare
  enumerations. They hold three of the four orphan majors and the emptiness
  cluster's orphans. This is cluster-sheet work, not reader pages.
- **SN 35.23, Sabba** — 65 Pali words. Still better paired with its
  neighbors in a later batch.
- **MN 24, Rathavinīta** (1,266 Pali words) and **MN 8, Sallekha** (1,471) —
  strong candidates for Wave 19; held so this wave keeps to two Majjhima
  texts.
- **AN 3.101, AN 4.159, SN 22.101, SN 3.25** — checked and counted (393 to
  659 Pali words); good texts, but none fills a reading-set gap this wave.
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

Wave 18 is complete when all eight queue items are published on both
sites, their source examples pass the strict verifier, and the full checks
pass. After the last item, run a fresh audit and write a new plan from it.
