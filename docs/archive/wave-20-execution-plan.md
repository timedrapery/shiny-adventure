# Wave 20 Execution Plan

This is the working plan for the next translation wave. A contributor
should be able to clone the repository on another machine, confirm the
baseline, and continue without relying on chat history.

It follows the [Wave 19 execution plan](wave-19-execution-plan.md), which is
complete. This plan is written from a fresh audit run on 2026-12-20, not by
extending Wave 19's ranking.

Status: complete. The owner approved it on 2026-12-20, and all eight texts
are published.

## Baseline

Snapshot date: 2026-12-20.

- 130 governed translation surfaces and 130 generated sutta pages
- 1,162 governed term records
- 685 cited term records: 638 anchored by a translated surface and 47 orphaned
- 4 orphan major terms: `asaññā` (DN 1), `gantha` (SN 45.174), `appaṇihita`
  (SN 43.4), and `ariya-puggala` (AN 8.59)
- Example sources: 858 checked, 0 failed, 72 unresolved and inconclusive

Do not copy these numbers forward. Regenerate them:

```bash
python scripts/audit_surface_leverage.py --top 20
python scripts/next_sutta_priority_report.py
python scripts/verify_example_sources.py --strict --top 30
python scripts/audit_term_coverage.py
```

## What This Audit Found

- **Wave 19 did what it planned.** The orphan count fell from 59 to 47, as
  the plan said it would. Term coverage still has no gaps: no partial or
  missing families, and all 1,162 records are reviewed or stable.
- **Two orphan majors are already shown on published pages.** As in Wave
  19, the audit searched the VRI text of every published surface for each
  orphan's Pali form, then read each hit in the published English. Five
  orphan records cite only a bare list or an untranslated text, yet a
  published page uses the term in the sense the record governs:
  - `asaññā` (major): DN 15, `asaññasattāyatanaṃ`, published as `the field
    of non-recognizing beings`. The record's own examples are the same
    compound from DN 1.
  - `appaṇihita` (major): MN 44, `appaṇihito phasso`, published as
    `wishless contact`, one of the three contacts after the attainment of
    quenching.
  - `animitta-samādhi`: DN 16, `animittaṃ cetosamādhiṃ`, published as `the
    signless collectedness`; MN 121 has the same phrase.
  - `vassa`: DN 16, where the Buddha enters his last rains retreat at
    Beluva, and AN 8.51, whose second principle of respect governs where a
    bhikkhunī spends the rains retreat.
  - `anattānupassanā`: AN 10.60, `anattānupassī viharati`, published as
    `remain observing not-self`.

  Adding these citations needs no new translation. It takes the orphan
  count from 47 to 42, and the orphan majors from four to two.
- **Hits that are not anchors.** `āpatti` matched inside `samāpatti`;
  `pārisuddhi` matched inside the fourth mental theme
  (`upekkhāsatipārisuddhi`); `nissaya` in MN 22 is `diṭṭhinissaya`, not the
  Vinaya dependence its record governs; `pabhassara` in MN 99 describes a
  fire, not the mind; `dhammatā` in DN 21 is `sudhammatā`; and `vandanā` in
  MN 135 is ordinary honor in a list, not the chanting formula its record
  covers. None of these is counted.
- **One long text anchors a whole family.** MN 77, Mahāsakuludāyi Sutta,
  names the ten kasiṇas in running text: `Pathavīkasiṇameko sañjānāti
  uddhamadho tiriyaṃ advayaṃ appamāṇaṃ`. It anchors the nine kasiṇa orphans,
  which cite MN 77 and nothing else. It has been deferred on length since
  Wave 16. Taking it as this wave's last item takes the count to 33.
- **Reading set 1 is thin.** Set 1, Before Any Doctrine, has six texts;
  sets 2 to 5 have 24 to 43. Two items below are chosen for set 1.
- **The rest of the wave is chosen for reader value,** as Waves 17 to 19
  were. Each translation below names the published text it pairs with.
- **Every draft starts from the December 2026 house terms**
  ([decision record](../house-term-decisions-2026-12.md)).
- **Every claimed word below was counted in the VRI root text on
  2026-12-20.**

## Queue

The citation repair comes first because it is quick and moves the most
records. Short texts follow, so the wave builds momentum before the two
longer Majjhima texts.

1. **Citation repair: five orphans already on published pages.** Add an
   example to each of the five records named above, quoting the published
   surface's Pali and its English as published, and add the surface to
   `sutta_references`. No page changes. The strict source verifier must
   pass for every new example.
   **Done 2026-12-20.** The orphan count is 42, with two orphan majors.
2. **SN 35.24, Pahāna Sutta.** 105 Pali words. The teaching for giving up
   the all: the eye is to be given up, forms are to be given up, and so on
   through the mind (`pahātabb-` verified 18 times, `sabbappahān-` three).
   It is the natural sequel to SN 35.23, held from Wave 19.
   **Published 2026-12-20** as "Abandoning the All".
3. **Ud 5.1, Piyatara Sutta.** 168 Pali words. King Pasenadi and Queen
   Mallikā agree that no one is dearer to them than themselves; the Buddha
   answers that so it is for everyone, so one who loves himself should not
   harm another (`piyatar-` verified nine times, `mallik-` ten). It pairs
   with SN 3.25, the first Pasenadi text, and joins reading set 1.
   **Published 2026-12-20** as "No One Dearer Than Yourself".
4. **SN 47.6, Sakuṇagghi Sutta.** 274 Pali words. A quail caught by a hawk
   outside its own ground; a bhikkhu's own ground is the four
   establishments of remembering (`gocar-` verified 12 times, `pettik-`
   six). It pairs with SN 47.19 and SN 47.20, held from Wave 19.
   **Published 2026-12-20** as "The Quail and the Hawk".
5. **AN 4.111, Kesi Sutta.** 340 Pali words. A horse trainer asks how the
   Buddha trains people: gently, harshly, or both, and someone who cannot
   be trained is "killed" by no longer being spoken to (`saṇh-` verified 16
   times, `pharus-` 16, `assadamm-` seven). It pairs with MN 21 on speech.
   **Published 2026-12-20** as "The Horse Trainer".
6. **AN 3.39, Sukhumāla Sutta.** 426 Pali words. The Buddha remembers his
   delicate youth, then the three intoxications of youth, health, and life
   that aging, illness, and death undo (`mad-` verified 15 times, `maraṇ-`
   nine, `sukhumāl-` four). It pairs with MN 26 and joins reading set 1.
   **Published 2026-12-20** as "Three Kinds of Pride".
   VRI and SuttaCentral both number it AN 3.39.
7. **SN 22.1, Nakulapitā Sutta.** 761 Pali words. An old, sick householder
   is told to keep his mind well though his body is ill, and Sāriputta
   explains how (`ātur-` verified 20 times, `nakulapit-` six, `sāriputt-`
   nine). It pairs with SN 36.6, the two arrows.
   **Published 2026-12-20** as "Sick in Body, Not in Heart".
8. **MN 27, Cūḷahatthipadopama Sutta.** 1,793 Pali words. The elephant's
   footprint: the gradual training from hearing the Dhamma to release, and
   why only then is the disciple sure (`hatthipad-` verified nine times,
   `nāgavan-` 15). It pairs with DN 2, held from Wave 19.
   **Published 2026-12-20** as "The Elephant's Footprint".
9. **MN 77, Mahāsakuludāyi Sutta.** 4,351 Pali words. Why the Buddha's
   disciples honor him: five qualities, then the methods of practice he has
   taught, including the ten kasiṇas, the eight spheres of mastery, and the
   eight liberations (`kasiṇ-` verified 11 times, `abhibhāyatan-` nine,
   `vimokkh-` nine). It anchors nine orphans and pairs with MN 26 and MN 36.
   If the owner prefers a shorter wave, it can be held, and the wave ends
   at 42.
   **Published 2026-12-20** as "Why His Disciples Honor Him".

## Off The Queue, And Why

- **DN 1, DN 14, DN 33** — real anchors, deferred on length again (7,727
  to 8,574 Pali words). After item 1, DN 1 no longer holds an orphan major.
- **SN 45.171-174, SN 43.4, AN 7.11, AN 7.17, AN 7.18, AN 8.59, AN 10.13,
  AN 1.305, AN 5.36, SN 22.15** — bare enumerations. After this wave they
  hold the two remaining orphan majors (`gantha` and `ariya-puggala`), the
  four `ogha` records, the `gantha` family, and most of the emptiness
  cluster's orphans. This is cluster-sheet work, not reader pages.
- **SN 47.7, Makkaṭa** (262 Pali words) — the monkey caught in a trap,
  a second take on SN 47.6's point; held so this wave adds one text per
  pairing.
- **AN 4.62, Ānaṇya** (204) — four kinds of happiness for a householder;
  a good set 1 or 2 text for a later wave.
- **AN 3.101, AN 4.159, SN 22.100** — still good, still not filling a
  reading-set gap.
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

Wave 20 is complete when the five citation repairs are merged, all eight
queue texts are published on both sites, their source examples pass the
strict verifier, and the full checks pass. The orphan count should then be
33, with two orphan majors. After the last item, run a fresh audit and
write a new plan from it.
