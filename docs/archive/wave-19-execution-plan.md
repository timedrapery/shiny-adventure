# Wave 19 Execution Plan

This is the working plan for the next translation wave. A contributor
should be able to clone the repository on another machine, confirm the
baseline, and continue without relying on chat history.

It follows the [Wave 18 execution plan](wave-18-execution-plan.md), which is
complete. This plan is written from a fresh audit run on 2026-12-20, not by
extending Wave 18's ranking.

Status: complete. The owner approved it on 2026-12-20, and all eight texts
are published.

## Baseline

Snapshot date: 2026-12-20.

- 122 governed translation surfaces and 122 generated sutta pages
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

- **Wave 18 added eight surfaces but moved no orphan.** It was chosen for
  reader value, so the orphan count stayed at 59. Term coverage still has
  no gaps: no partial or missing families, and all 1,162 records are
  reviewed or stable.
- **Some orphans are already shown on published pages.** The audit searched
  the VRI text of every published surface for each orphan's Pali form.
  Seven orphan records cite only a bare list, yet a published text uses the
  same word in running prose:
  - `paṭigha-anusaya` and `avijjā-anusaya`: MN 44, MN 148, and SN 36.6, where
    each feeling has its underlying tendency.
  - `kāmarāga-anusaya` and `vicikicchā-anusaya`: MN 64, where a baby has
    no such thoughts but the tendency still lies within.
  - `sakkāyassa samudayo`, `sakkāyassa nirodho`, and `katamo ca, bhikkhave,
    sakkāyo`: MN 44, where Dhammadinnā defines identity, its origin, and its
    quenching.

  Adding these citations needs no new translation. It takes the orphan
  count from 59 to 52.
- **One short running text anchors a whole family.** AN 4.10, Yoga Sutta
  (434 Pali words), explains each of the four yokes and the release from
  them. It is not a bare list: each yoke gets its own account of not
  understanding the origin, ending, gratification, danger, and escape. It
  anchors the five `yoga` orphans that now cite only SN 45.172, a 36-word
  list. That takes the count to 47.
- **Hits that are not anchors.** `diṭṭhi-anusaya` appears in MN 64 only
  inside `sakkāyadiṭṭhānusaya`, a narrower term; it stays orphaned. The
  string search also matched `asañña` inside `nevasaññānāsañña`, and
  `āpatti`, `pārisuddhi`, `vassa`, and `nissaya` in ordinary senses, not
  the Vinaya senses their records govern. None of these is counted.
- **The rest of the wave is chosen for reader value,** as Waves 17 and 18
  were. Each translation below names the published text it pairs with.
- **Every draft starts from the December 2026 house terms**
  ([decision record](../house-term-decisions-2026-12.md)).
- **Every claimed word below was counted in the VRI root text on
  2026-12-20.**

## Queue

The citation repair comes first because it is quick and moves the most
records. Short texts follow, so the wave builds momentum before the two
longer Majjhima texts.

1. **Citation repair: seven orphans already on published pages.** Add an
   example to each of the seven records named above, quoting the published
   surface's Pali and its English as published, and add the surface to
   `sutta_references`. No page changes. The strict source verifier must
   pass for every new example.
   **Done 2026-12-20.** The orphan count is 52.
2. **AN 4.10, Yoga Sutta.** 434 Pali words. The four yokes (sensual
   pleasures, existence, views, not knowing) and the four releases from
   them (`yogo` verified 44 times, `visaṃyog-` 24, `sānuseti` four). It
   anchors five orphans and pairs with MN 2 and MN 64 on what binds and
   what lies latent.
   **Published 2026-12-20** as "The Four Yokes".
3. **Dhp 44-59, Pupphavagga.** 180 Pali words across 16 verses. The
   Dhammapada chapter on flowers: the bee takes nectar without harming the
   flower, and the scent of virtue goes against the wind (`puppha-` verified
   seven times, `gandh-` four). It is the next chapter after Dhp 33-43 and
   joins the six chapters already published.
   **Published 2026-12-20** as "The Scent That Goes Against the Wind".
4. **SN 35.23, Sabba Sutta.** 65 Pali words. "What is the all?" The eye and
   forms, the ear and sounds, through the mind and mental objects; anything
   else is beyond reach (`sabbaṃ` verified five times, `avisay-` once). It
   pairs with SN 35.28, the Fire Sermon, which sets the same all on fire.
   **Published 2026-12-20** as "What Is the All?".
5. **AN 4.45, Rohitassa Sutta.** 294 Pali words. A deity who once walked for
   a hundred years to find the end of the world. The Buddha answers that
   the world, its origin, its ending, and the way are found in this
   fathom-long body (`lok-` verified 18 times, `gaman-` seven). It pairs
   with SN 35.23.
   **Published 2026-12-20** as "The End of the World".
6. **SN 3.25, Pabbatūpama Sutta.** 393 Pali words. King Pasenadi is told of
   four mountains closing in from every side; aging and death close in the
   same way, and only the Dhamma is left to do (`pabbat-` verified four
   times, `jarā` ten, `dhammacariy-` four). It is the first Pasenadi text in
   the reader and pairs with SN 15.3 on urgency.
   **Published 2026-12-20** as "Mountains Closing In".
7. **SN 22.101, Vāsijaṭa Sutta.** 487 Pali words. The hen sitting on her
   eggs, and the carpenter's adze handle worn away by his fingers: progress
   in practice happens even when it cannot be seen (`kukkuṭ-` verified 14
   times, `bhāvanānuyog-` six, `vāsijaṭ-` twice). It pairs with AN 6.55 on
   steady effort.
   **Published 2026-12-20** as "The Hen and the Adze Handle".
8. **MN 24, Rathavinīta Sutta.** 1,266 Pali words. Sāriputta questions Puṇṇa
   Mantāṇiputta: the seven purifications are like seven relay chariots, each
   carrying the traveler only to the next (`visuddhi` verified 28 times,
   `anupādā` 31, `sāriputt-` 18). It pairs with MN 22: the raft and the
   chariots are both for getting somewhere, not for holding.
   **Published 2026-12-20** as "Seven Relay Chariots".
9. **MN 8, Sallekha Sutta.** 1,471 Pali words. Mahācunda asks how to be
   rid of views; the Buddha lists 44 ways of effacement and says thinking
   of them already helps (`sallekh-` verified 64 times, `parinibbān-` 45,
   `vihiṃs-` five). It pairs with MN 2 and MN 19 on working with the mind.
   **Published 2026-12-20** as "Forty-Four Ways Against the Current".

## Off The Queue, And Why

- **DN 1, DN 14, DN 33, MN 77** — real anchors, deferred on length again
  (4,351 to 8,574 Pali words). DN 1 holds the orphan major `asaññā`; MN 77
  holds the nine `kasiṇa` orphans. A long-text wave could take one of them.
- **SN 45.171-174, SN 43.4, AN 7.11, SN 22.105, AN 8.59, AN 10.13** — bare
  enumerations. After this wave they still hold three of the four orphan
  majors, the four `ogha` records, the `gantha` family, and the emptiness
  cluster's orphans. This is cluster-sheet work, not reader pages.
- **SN 35.24, Pahāna** (105 Pali words) — the natural sequel to SN 35.23,
  held so this wave adds one new text per pairing.
- **SN 47.6, Sakuṇagghi** (274) and **SN 47.7, Makkaṭa** (262) — good
  similes for the mindfulness set, held for a later wave.
- **AN 3.101, AN 4.159, SN 22.100** — checked and counted (276 to 659 Pali
  words); good texts, but none fills a reading-set gap this wave.
- **MN 27, Cūḷahatthipadopama** (1,793) — held so this wave keeps to two
  Majjhima texts.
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

The citation repair in item 1 needs only the record edits, the regenerated
reports, and clean gates. It changes no page, so it needs no homepage
release.

## Validation Gates

```bash
python scripts/verify_example_sources.py --strict --top 30
python scripts/run_checks.py
python -m mkdocs build --strict
pnpm exec playwright test
```

## Definition of Wave Completion

Wave 19 is complete when the seven citation repairs are merged, all eight
queue texts are published on both sites, their source examples pass the
strict verifier, and the full checks pass. The orphan count should then be
47. After the last item, run a fresh audit and write a new plan from it.
