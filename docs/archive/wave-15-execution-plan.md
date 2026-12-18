# Wave 15 Execution Plan

This is the working plan for the next translation wave. A contributor
should be able to clone the repository on another machine, confirm the
baseline, and continue without relying on chat history.

It follows the [Wave 14 execution plan](wave-14-execution-plan.md), which is
complete. This plan is written from a fresh audit run on 2026-12-17, not by
extending Wave 14's ranking.

Status: approved by the owner on 2026-12-17. The queue is under way.

## Baseline

Snapshot date: 2026-12-17.

- 90 governed translation surfaces and 90 generated sutta pages
- 1,162 governed term records
- 661 cited term records: 596 anchored by a translated surface and 65 orphaned
- 5 orphan major terms

Do not copy these numbers forward. Regenerate them:

```bash
python scripts/audit_surface_leverage.py --top 20
python scripts/next_sutta_priority_report.py
python scripts/verify_example_sources.py --strict --top 30
```

## What This Audit Found

- **One orphan major is in reach.** `issā` is cited only by DN 21. Every
  other orphan major sits in a bare list or in a text of 7,000 words or more.
  `santi` was the second, but MN 86, translated by direct request on
  2026-12-17, now anchors it (`paramaṁ santiṁ`).
- **A Dhammapada chapter still earns a place.** The Happiness chapter
  (Dhp 197-208, 133 Pali words) holds Dhp 202 and Dhp 203, the citations for
  `santi`, `nibbāna`, and `sukha`. It is a test: verse 203 must say `nibbāna`
  is the highest satisfaction in the house wording.
- **The rest of the enumeration signals are unchanged.** SN 45.171 to 45.174,
  SN 43.4, AN 7.11, and SN 22.105 are 16 to 75 Pali words each. They belong
  on cluster sheets, not reader pages.
- **So this queue mixes one anchor with reader value.** Seven items anchor
  nothing new. They are here because newcomers ask for them. Every claimed
  word below was counted in the VRI root text on 2026-12-17.

## Queue

1. **Dhp 1-20, Yamakavagga.** 274 Pali words. The Pairs: the mind goes
   first, and enmity does not end through enmity (`verāni` verified). The
   best-known chapter of the Dhammapada; the corpus has three other chapters.
   **Published 2026-12-17** as "The Mind Goes First".
2. **Dhp 197-208, Sukhavagga.** 133 Pali words. The Happiness chapter.
   Adds chapter context for `santi` (`santiparaṁ` verified in verse 202) and
   for Dhp 203 (`nibbānaṁ` verified twice).
   **Published 2026-12-17** as "We Live Very Happily".
3. **Ud 1.10, Bāhiya Sutta.** 592 Pali words. "In the seen there will be only
   the seen" (`diṭṭhamatta` verified twice). The `atammayatā` record cites it
   but the word does not occur, so it anchors nothing; it is here for reader
   value.
   **Published 2026-12-17** as "In the Seen, Only the Seen". The
   `atammayatā` citation was removed.
4. **SN 35.95, Mālukyaputta Sutta.** 807 Pali words. The same instruction
   given to an older monk, followed by his verses (`diṭṭhamatta` verified
   twice). The companion to Ud 1.10.
   **Published 2026-12-17** as "An Old Monk Asks for a Short Teaching".
5. **SN 22.95, Pheṇapiṇḍūpama Sutta.** 465 Pali words. The five heaps as foam,
   a bubble, a mirage, a plantain trunk, and a magic trick (`pheṇapiṇḍa`
   verified three times). Joins the not-self texts in set 4.
   **Published 2026-12-17** as "Like a Lump of Foam".
6. **AN 4.170, Yuganaddha Sutta.** 211 Pali words. Four ways calm and
   insight work together (`vipassanā` verified six times, `yuganaddha` three
   times). Tests the `samatha` and `vipassanā` records.
   **Published 2026-12-18** as "Tranquility and Insight, Yoked Together".
   Both records read plainly; neither needed a change.
7. **Snp 1.1, Uraga Sutta.** 242 Pali words. Letting go like a snake sheds its
   old skin (`urago` and `jiṇṇamiva` verified 17 times each). The second
   Sutta Nipāta surface.
   **Published 2026-12-18** as "Like a Snake Shedding Its Skin".
8. **DN 21, Sakkapañha Sutta.** 3,216 Pali words. Sakka's questions: why
   beings live with hostility, traced back to envy and stinginess. Anchors
   `issā` (verified 12 times) and adds `macchariya` (verified 7 times). Last
   on the queue because of its length.
   **Published 2026-12-18** as "Where Enmity Comes From".

## Off The Queue, And Why

- **Dhp 360-382** — also cites `santi` (verse 368), which MN 86 now anchors.
  Keep it for a later Dhammapada batch.
- **DN 1, DN 14, DN 33, MN 77** — real anchors, deferred on length (4,351 to
  8,574 Pali words). DN 1 holds the orphan major `asaññā`.
- **MN 123** — `bodhisattva` is a Sanskrit spelling-pointer record; the text
  has `bodhisatta`. Still waiting for a decision on Sanskrit records.
- **AN 4.67, SN 50.1, AN 7.16, SN 48.43** — verified but short or low reader
  value; batch them later if at all.
- **AN 1.49-52, Khp 1, and the Vinaya citations** — not yet located in the
  cached VRI books.
- **Bare enumerations** — SN 45.171-174, SN 43.4, AN 7.11, SN 22.105,
  AN 10.13: cluster-sheet work.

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

Wave 15 is complete when all eight queue items are published on both
sites, their source examples pass the strict verifier, and the full checks
pass. After the last item, run a fresh audit and write a new plan from it.
