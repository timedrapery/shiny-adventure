# Wave 16 Execution Plan

This is the working plan for the next translation wave. A contributor
should be able to clone the repository on another machine, confirm the
baseline, and continue without relying on chat history.

It follows the [Wave 15 execution plan](wave-15-execution-plan.md), which is
complete. This plan is written from a fresh audit run on 2026-12-18, not by
extending Wave 15's ranking.

Status: approved by the owner on 2026-12-18. The queue is under way.

## Baseline

Snapshot date: 2026-12-18.

- 98 governed translation surfaces and 98 generated sutta pages
- 1,162 governed term records
- 681 cited term records: 618 anchored by a translated surface and 63 orphaned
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

- **No orphan major is in reach.** DN 21 anchored `issā`. Of the four that
  remain, three sit in bare lists (SN 45.174 at 30 Pali words, SN 43.4 at 16,
  AN 8.59 at 55). The fourth, `asaññā`, is in DN 1 at 7,727 Pali words.
- **The substantive orphan texts are all long.** MN 77 holds nine orphan
  `kasiṇa` records (4,351 words). DN 33 holds five (8,441 words), and DN 14
  holds one (8,574 words). None is a good next reader page.
- **Term coverage has no gaps.** `audit_term_coverage.py` reports no partial
  or missing families and no ranked missing candidates. All 1,162 records are
  reviewed or stable.
- **So this wave is for reader value.** The eight items below anchor nothing
  new. They are texts newcomers ask for, and each one fills a gap in a reading
  set: anger, blessings, remembering under pressure, friendliness, the
  Buddha's own awakening, meditation instructions for his son, ethics, and
  kamma.
- **Every claimed word below was counted in the VRI root text on
  2026-12-18.**

## Queue

Short texts come first, so the wave builds momentum before the longer
Majjhima texts.

1. **Dhp 221-234, Kodhavagga.** 160 Pali words. The Anger chapter. Anger
   words (`kodh-`) verified four times, and `akkodha` once. It pairs with
   DN 21 and MN 21 and tests the `kodha` record in verse.
   **Published 2026-12-18** as "Win Over Anger with Non-Anger".
2. **Snp 2.4, Maṅgala Sutta.** 162 Pali words. The highest blessings
   (`maṅgalamuttamaṁ` verified eleven times). One of the best-known texts in
   the canon; the third Sutta Nipāta surface.
   **Published 2026-12-18** as "The Highest Blessings".
3. **SN 47.20, Janapadakalyāṇī Sutta.** 163 Pali words. A man carries a full
   bowl of oil through a crowd watching a beauty queen dance, with a swordsman
   behind him (`janapadakalyāṇī` verified four times, `kāyagatā sati` twice).
   Tests `sati` as `remembering` under pressure.
   **Published 2026-12-18** as "The Bowl of Oil".
4. **Iti 27, Mettābhāvanā Sutta.** 255 Pali words. All other kinds of benefit
   are not worth a sixteenth part of friendliness (`soḷasiṁ` verified six
   times, `mettā` nine). Tests `puñña` as `benefit` against `mettā`.
   **Published 2026-12-18** as "Brighter Than All the Stars".
5. **SN 12.65, Nagara Sutta.** 546 Pali words. The Buddha tells how he found
   dependent arising, like a man who finds an ancient path to a lost city
   (`purāṇaṁ maggaṁ` verified three times, `nagaraṁ` five). Joins the
   dependent-arising texts in set 4.
   **Published 2026-12-18** as "The Ancient City".
6. **MN 62, Mahārāhulovāda Sutta.** 1,169 Pali words. The Buddha teaches his
   son Rāhula to make his mind like earth, water, fire, air, and space, and
   then gives the breath meditation (`ānāpānassati` verified eight times).
   **Published 2026-12-19** as "A Mind Like the Earth".
7. **MN 41, Sāleyyaka Sutta.** 1,295 Pali words. The ten unwholesome and ten
   wholesome courses of action, for householders (`dhammacariyā` verified 22
   times, `visamacariyā` 11). Already cited by the six bodily, verbal, and
   mental conduct records.
   **Published 2026-12-19** as "Ten Ways of Acting Well".
8. **MN 135, Cūḷakammavibhaṅga Sutta.** 1,450 Pali words. Why some people
   live long and some die young, some are healthy and some sick
   (`kamm-` verified 27 times, `kammassakā` twice). The kamma text newcomers
   ask for most.
   **Published 2026-12-20** as "Heirs to Our Actions".

## Off The Queue, And Why

- **DN 1, DN 14, DN 33, MN 77** — real anchors, deferred on length again
  (4,351 to 8,574 Pali words). DN 1 holds the orphan major `asaññā`; MN 77
  holds the nine `kasiṇa` orphans. A long-text wave could take one of them.
- **SN 45.171-174, SN 43.4, AN 7.11, SN 22.105, AN 8.59, AN 10.13** — bare
  enumerations. They hold three of the four orphan majors. This is
  cluster-sheet work, not reader pages.
- **SN 35.23, Sabba** — 65 Pali words. Famous, but short; better paired with
  its neighbors in a later batch.
- **MN 107, MN 128, AN 3.33, Snp 2.1, AN 5.161** — verified, with reader
  value, but lower than the eight above. Keep them for Wave 17.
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

Wave 16 is complete when all eight queue items are published on both
sites, their source examples pass the strict verifier, and the full checks
pass. After the last item, run a fresh audit and write a new plan from it.
