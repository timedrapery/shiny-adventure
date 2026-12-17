# Wave 14 Execution Plan

This is the working plan for the active translation wave. A contributor
should be able to clone the repository on another machine, confirm the
baseline, and continue without relying on chat history.

It replaces the [Wave 13 execution plan](wave-13-execution-plan.md), which is
complete. This plan is written from a fresh audit run on 2026-12-16, not by
extending Wave 13's ranking. The owner approved the queue on 2026-12-16.

## Baseline

Snapshot date: 2026-12-16.

- 81 governed translation surfaces and 81 generated sutta pages
- 1,162 governed term records
- 649 cited term records: 581 anchored by a translated surface and 68 orphaned
- 7 orphan major terms

Do not copy these numbers forward. Regenerate them:

```bash
python scripts/audit_surface_leverage.py --top 20
python scripts/next_sutta_priority_report.py
python scripts/verify_example_sources.py --strict --top 30
```

## What This Audit Found

- **The orphan ranking is spent.** Its top signals are bare enumerations:
  SN 45.171 to 45.174 (floods, bonds, ties), SN 43.4, AN 7.11, and SN 22.105
  are 16 to 75 Pali words each. They belong on cluster sheets, not reader
  pages. The substantive texts with an orphan major (DN 1, DN 21) are 3,216
  to 7,727 words.
- **So this queue is ranked on reader value**, with every claimed anchor
  checked against the VRI root text. Five items anchor nothing new; they are
  here because newcomers ask for them, and because they test house wording
  settled this year (the four mental themes and the friendliness formula).

## Committed Queue

1. **MN 20, Vitakkasaṇṭhāna Sutta.** 876 Pali words. Five ways to deal with
   unwanted thoughts. The companion to MN 19, which is in the First 12.
   **Published 2026-12-16** as "Five Ways to Still a Thought".
2. **MN 21, Kakacūpama Sutta.** 1,965 Pali words. The saw simile: keeping
   friendliness under attack. Contains `mettāsahagatena` (verified), so it
   must use the house friendliness formula. **Published 2026-12-16** as
   "The Simile of the Saw".
3. **AN 5.57, Upajjhatthabba Sutta.** 802 Pali words. The five things to
   reflect on often: aging, illness, death, separation, and ownership of
   one's actions.
   **Published 2026-12-16** as "Five Things to Reflect On Often".
4. **SN 56.31, Siṁsapā Sutta.** 146 Pali words. The handful of leaves.
   **Published 2026-12-17** as "The Handful of Leaves".
5. **SN 47.19, Sedaka Sutta.** 193 Pali words. The acrobats: guarding
   oneself guards others.
   **Published 2026-12-17** as "The Acrobats".
6. **AN 4.41, Samādhibhāvanā Sutta.** 231 Pali words. Four developments of
   unification of mind; `samādhibhāvanā` verified 14 times. Uses the house
   mental-theme wording.
   **Published 2026-12-17** as "Four Ways to Develop Unification of Mind".
7. **SN 15.3, Assu Sutta.** 183 Pali words. Tears and the oceans. First
   running-text anchor for `saṁsāra` in this queue (`saṁsāro` verified).
   **Published 2026-12-17** as "Tears".
8. **AN 8.51, Gotamī Sutta.** 893 Pali words. The founding of the nuns'
   order. Anchors `bhikkhunī` (verified 14 times).
   **Published 2026-12-17** as "How the Order of Nuns Began".

## Off The Queue, And Why

- **MN 123** — `bodhisattva` is a Sanskrit spelling-pointer record; the text
  has `bodhisatta`. Leave it for a decision on Sanskrit records.
- **Ud 1.10** — high reader value, but `atammayatā`, the record that cites
  it, does not occur in it (`na tena` only).
- **DN 1, DN 14, DN 16, DN 21, DN 33, MN 77** — real anchors, deferred on
  length. DN 21 anchors `issā` and `macchariya`.
- **AN 1.49–52** — still spans two upstream bundle files.
- **Bare enumerations** — SN 45.171–174, SN 43.4, AN 7.11, SN 22.105,
  AN 10.13: cluster-sheet work.
- **AN 4.67, AN 7.16, SN 48.43, Khp 1** — verified but short or low reader
  value; batch them later if at all.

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

Wave 14 is complete when all eight queue items are published on both
sites, their source examples pass the strict verifier, and the full checks
pass. After the last item, run a fresh audit and write a new plan from it.
