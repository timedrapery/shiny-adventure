# Wave 21 Execution Plan

This is the working plan for the next translation wave. A contributor
should be able to clone the repository on another machine, confirm the
baseline, and continue without relying on chat history.

It follows the [Wave 20 execution plan](wave-20-execution-plan.md), which is
complete. This plan is written from a fresh audit run on 2026-12-20, not by
extending Wave 20's ranking.

Status: complete. The owner approved it on 2026-12-20, and all eight texts
are published. The orphan count is 22, with two orphan majors.

## Baseline

Snapshot date: 2026-12-20.

- 138 governed translation surfaces and 138 generated sutta pages
- 1,162 governed term records
- 685 cited term records: 652 anchored by a translated surface and 33 orphaned
- 2 orphan major terms: `gantha` (SN 45.174) and `ariya-puggala` (AN 8.59)
- Example sources: 873 checked, 0 failed, 72 unresolved and inconclusive

Do not copy these numbers forward. Regenerate them:

```bash
python scripts/audit_surface_leverage.py --top 20
python scripts/next_sutta_priority_report.py
python scripts/verify_example_sources.py --strict --top 30
python scripts/audit_term_coverage.py
```

## What This Audit Found

- **Wave 20 did what it planned.** The orphan count fell from 47 to 33 and
  the orphan majors from four to two, as the plan said. Term coverage still
  has no gaps: no partial or missing families, and all 1,162 records are
  reviewed or stable.
- **Three orphans are already shown on published pages.** As in Waves 19
  and 20, the audit searched the VRI text of every published surface for
  each orphan's Pali form, then read each hit in the published English:
  - `diṭṭhi-anusaya` and `bhavarāga-anusaya`: MN 18 lists the seven
    underlying tendencies, published as `the underlying tendency to views`
    and `the underlying tendency to passion for becoming`. The records' only
    citation is the bare list in AN 7.11.
  - `anumodanā`: DN 16, `imāhi gāthāhi anumodi`, published as `expressed his
    appreciation to them with these verses`, after Sunidha and Vassakāra
    feed the Saṅgha. That is the after-meal appreciation the record
    governs. The record's only citation is AN 5.36.

  Adding these citations needs no new translation. It takes the orphan
  count from 33 to 30.
- **Hits that are not anchors.** `āpatti` matched only inside `sotāpatti`
  and `samāpatti`; `pārisuddhi` matched only inside the fourth mental theme;
  `nissaya` in MN 22 is `diṭṭhinissaya`; `dhammatā` in DN 21 is
  `sudhammatā`; `pabhassara` in MN 99 describes a fire; `vandanā` in MN 135
  is ordinary honor; `ogha` in SN 1.1 is the flood in general, not one of
  the four named floods; and `anumodati` after a talk (`abhinanditvā
  anumoditvā`) is agreement, not the after-meal appreciation. None of these
  is counted.
- **`bodhisatta` is on seven published pages, but it is not counted.** MN
  19, MN 26, MN 36, MN 128, SN 12.65, SN 22.26, and DN 16 all have it. The
  record is `bodhisattva`, a Sanskrit spelling, and the Wave 20 plan held it
  for a decision on Sanskrit spelling-pointer records. The published pages
  also render it two ways: MN 128 says `still a bodhisatta`, and the others
  say `unawakened but intent on awakening`. Both points are the owner's to
  decide, so this plan leaves the record alone.
- **Five short texts each anchor an orphan in running text, not in a bare
  list.** The leverage audit lists their records under bare enumerations or
  long texts, but each also appears in a short discourse that teaches
  something:
  - SN 35.238, Āsīvisopama: the four floods, `kāmogha`, `bhavogha`,
    `diṭṭhogha`, and `avijjogha`, as the river in the raft simile.
  - SN 14.12, Sanidāna: `kāmadhātu`, the sensuality element that sensual
    thoughts arise from.
  - AN 5.200, Nissāraṇīya: `nissāraṇīyā dhātuyo`, the elements of escape.
  - AN 10.2, Cetanākaraṇīya: `dhammatā esā`, it is natural that one good
    quality leads to the next.
  - AN 1.49-52, Pabhassara: `pabhassaramidaṃ cittaṃ`, the luminous mind.
    The Wave 20 plan says it is not in the cached VRI books. It is: each of
    the four short suttas is located on its own as AN 1.49 to AN 1.52.
- **VRI and SuttaCentral number the two orphan-major lists differently.**
  The `gantha` and `ogha` records cite SN 45.174 and SN 45.171, the
  SuttaCentral numbers. In the VRI edition those lists are SN 45.175 and SN
  45.172, and VRI's SN 45.174 is the list of four kinds of grasping. Both
  lists are bare enumerations, so this does not change the queue.
- **Reading set 1 is still the smallest.** Set 1, Before Any Doctrine, has
  eight texts; sets 2 to 5 have 25 to 45. Four items below are chosen for
  set 1.
- **Every draft starts from the December 2026 house terms**
  ([decision record](../house-term-decisions-2026-12.md)).
- **Every claimed word below was counted in the VRI root text on
  2026-12-20.**

## Queue

The citation repair comes first because it is quick. Short texts follow, so
the wave builds momentum before the longer ones. No text in this wave is
longer than 519 Pali words.

1. **Citation repair: three orphans already on published pages.** Add an
   example to each of the three records named above, quoting the published
   surface's Pali and its English as published, and add the surface to
   `sutta_references`. No page changes. The strict source verifier must
   pass for every new example.
   **Done 2026-12-20.** The orphan count is 30, with two orphan majors.
2. **AN 1.49-52, Pabhassara Suttas.** 55 Pali words in four short suttas.
   The mind is luminous, but defiled by passing defilements; the unlearned
   person does not see this, so does not develop the mind, and the learned
   noble disciple does (`pabhassar-` verified four times, `upakkiles-`
   four). It anchors `pabhassara-citta` and pairs with MN 7, the cloth that
   takes the dye. It joins reading set 3.
   **Published 2026-12-20** as "The Mind Is Luminous".
3. **SN 3.17, Appamāda Sutta.** 133 Pali words. King Pasenadi asks for one
   quality that secures good both now and later: heedfulness, which holds
   all the others as the elephant's footprint holds all other footprints
   (`appamād-` verified three times, `hatthipad-` two). It pairs with SN 3.25
   and MN 27, and joins reading set 1.
   **Published 2026-12-20** as "The One Quality That Holds the Rest".
4. **AN 10.2, Cetanākaraṇīya Sutta.** 195 Pali words. Someone with good
   habits does not need to wish for freedom from regret: it is natural.
   Each good quality leads to the next, up to knowing and seeing release
   (`dhammatā` verified nine times, `cetanāya karaṇīy-` nine). It anchors
   `dhammatā`, pairs with SN 12.23, and joins reading set 1.
   **Published 2026-12-20** as "No Need to Wish".
5. **AN 4.62, Ānaṇya Sutta.** 204 Pali words. Four kinds of happiness for a
   householder: owning, enjoying, being free of debt, and blamelessness, the
   best of the four (`sukh-` verified 22 times, `aṇaṇ-` four). It pairs with
   AN 8.54 and joins reading set 1.
   **Published 2026-12-20** as "Four Kinds of Happiness".
6. **SN 3.4, Piya Sutta.** 281 Pali words. Pasenadi asks who holds
   themselves dear. Those who do wrong are their own enemies, whatever they
   say; those who do good hold themselves dear (`piyo` verified 22 times,
   `appiyo` 11). It pairs with Ud 5.1 and joins reading set 1.
   **Published 2026-12-20** as "Who Holds Themselves Dear".
7. **AN 5.200, Nissāraṇīya Sutta.** 317 Pali words. Five elements of
   escape: from sensuality by renunciation, from ill will by good will, from
   harming by compassion, from form by the formless, and from identity by
   its quenching (`nissāraṇīy-` verified three times, `dhātu` two). It
   anchors `nissaraṇa-dhātu` and pairs with MN 20.
   **Published 2026-12-20** as "Five Ways Out".
8. **SN 14.12, Sanidāna Sutta.** 365 Pali words. Sensual, ill-willed, and
   harmful thoughts arise from a source, not without one. A burning grass
   torch dropped in dry grass spreads fire unless it is put out at once, and
   so do these thoughts (`sanidān-` verified 12 times, `kāmadhātu` once). It anchors `kāma-dhātu`
   and pairs with MN 19.
   **Published 2026-12-20** as "Put Out the Grass Torch".
9. **SN 35.238, Āsīvisopama Sutta.** 519 Pali words. Four vipers, five
   killers, a sixth with a raised sword, an empty village, and a flood: the
   person crosses on a raft they make themselves (`āsīvis-` verified eight
   times, `kull-` five). It anchors the four flood records and pairs with
   MN 22, the raft.
   **Published 2026-12-20** as "Vipers, Killers, and a Raft".

Expected result: 33 orphans become 22. The two orphan majors stay, because
both appear only in bare lists.

## Off The Queue, And Why

- **DN 1, DN 14, DN 33** — real anchors, deferred on length again (7,727
  to 8,574 Pali words). After item 4, DN 14 holds no orphan.
- **SN 45.171-174, SN 43.4, AN 7.11, AN 7.17, AN 8.59, AN 10.13, AN 1.305,
  AN 5.36, SN 22.15** — bare enumerations. After this wave they hold the two
  orphan majors (`gantha` and `ariya-puggala`), the `gantha` family, the
  record for the four floods as a list, and most of the emptiness cluster's
  orphans. This is cluster-sheet work, not reader pages.
- **SN 47.7, Makkaṭa** (262 Pali words) — still a second take on SN 47.6.
- **AN 3.101, AN 4.159, SN 22.100** — still good, still not filling a
  reading-set gap.
- **Khp 1 and the Vinaya citations** — not located in the cached VRI books.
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

AN 1.49-52 is one surface built from four located suttas. Its label must
match the `pabhassara-citta` record's citation, `AN 1.49-52`, so the record
is anchored.

## Validation Gates

```bash
python scripts/verify_example_sources.py --strict --top 30
python scripts/run_checks.py
python -m mkdocs build --strict
```
