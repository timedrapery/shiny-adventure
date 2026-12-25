# Snp 2.4 Translation Notes

This document is the companion rationale for
[Snp 2.4: Maṅgala Sutta](snp2-4-mangala-sutta.md). The main translation is
the primary study surface; this file records debated translation choices,
source-audit calls, and edition notes that govern it.

## Source Base

- Primary source: the Pali text of Snp 2.4 in the Chaṭṭha Saṅgāyana edition
  (VRI, Khuddakanikāya, Suttanipātapāḷi, Cūḷavagga), read through
  `scripts/vri_source.py`. 162 Pali words.
- The discourse ends with `Maṅgalasuttaṁ catutthaṁ niṭṭhitaṁ`, rendered `The
  fourth discourse, on blessings, is finished.`, the shape of the Snp 1.8 and
  Snp 1.1 closes.
- Control surfaces: Snp 1.8 and Snp 1.1 for Sutta Nipāta framing; SN 1.1 for
  the deity's night visit; the `puñña`, `appamāda`, `khanti`, `santuṭṭhi`,
  `brahmacariya`, `ariyasacca`, `lokadhamma`, `dāna`, `vinaya`, `paṇḍita`,
  `pāpa`, and `samaṇa` records.

## Sutta Nipāta Framing

The framing settled in the Snp 1.8 notes holds: verses are numbered within
the discourse, one stanza per verse, under a `Verses` heading. Snp 2.4 is
the first Sutta Nipāta surface with a prose frame. The frame sits under its
own heading before the verses, so the verse rendering does not take it in.

## Governing Decisions

- **`maṅgala` is `blessing`.** The word names an auspicious sign or omen,
  the kind of thing people watched for to bring good luck. The deity asks
  which omens are best; the Buddha answers with ways of living. `blessing`
  keeps both sides. `maṅgalamuttamaṁ` is `the highest blessing`, the
  refrain of all eleven answers.
- `sotthāna` (1) and `sotthi` (12) are `well-being`.
- The night visit follows SN 1.1: `Late one night, a radiant deity lit up the
  whole of Jeta's Grove.`
- `bālā` are `fools` and `paṇḍitā` `the wise`, with `paṇḍita` as in its
  record. `pūjā ca pūjaneyyānaṁ` is `to honor those worthy of honor`.
- `pubbe ca katapuññatā` is `to have made benefit in the past`, with `puñña`
  as `benefit`. `attasammāpaṇidhi` is `to set oneself in the right
  direction`.
- `bāhusacca` is `much learning`, `sippa` `a craft`, and `vinayo ca
  susikkhito` `a discipline well trained`, with `vinaya` as `discipline`.
- `puttadārassa saṅgaho` is `looking after partner and children`. `dāra` is
  `wife`; the English names the household the line is about.
  `anākulā kammantā` is `work that is not chaotic`.
- `dāna` is `Giving` here, the act, beside `dhammacariyā` `living by the
  Dhamma`. The `dāna` record's `generosity` names the quality.
- `āratī viratī pāpā` is `Abstaining and refraining from harm`, with `pāpa`
  as `harm`. `majjapānā ca saṁyamo` is `restraint from drinking alcohol`.
- **`appamādo ca dhammesu` is `heedfulness in good qualities`.** `appamāda`
  is `heedfulness`, its record. `dhammesu` is `in qualities`; the commentary
  reads it as wholesome qualities, and the English says `good` so the line
  does not read as heedfulness about anything at all.
- `gāravo ca nivāto ca` is `Respect and humility`. `santuṭṭhi` is
  `contentment`, and `kataññutā` `gratitude`.
- `khanti` is `Patience`, and `sovacassatā` `being easy to correct`.
  `samaṇānañca dassanaṁ` is `seeing renunciants`.
- **`tapo` is `Ardent effort`.** In early texts `tapa` can mean
  self-mortification; here it stands beside the spiritual life and the noble
  truths, and means the heat of steady effort. `brahmacariya` is `the
  spiritual life`, and `ariyasacca` `noble truth`, their records.
  `nibbānasacchikiriyā` is `realizing nibbāna`.
- `phuṭṭhassa lokadhammehi` is `When touched by the worldly conditions`,
  with `lokadhamma` as `worldly condition`: gain and loss, fame and
  disrepute, blame and praise, pleasure and pain. `asokaṁ virajaṁ khemaṁ` is
  `sorrowless, stainless, secure`.
- `sabbatthamaparājitā` is `undefeated everywhere`.

## Practice Clarifications

- The list climbs. It starts with the company one keeps and ends with a
  heart that does not shake when gain turns to loss or praise to blame. Each
  step makes the next one easier.
- Most of the blessings are ordinary: caring for parents, orderly work,
  gratitude. The text treats them as part of the same path as seeing the
  noble truths.

## Wording Revision: 2026-12-20

- These changes apply the [December 2026 house term decisions](../house-term-decisions-2026-12.md).
- `brahmacariya` now reads `holy life`, in place of `spiritual life`: what is more holy than to see dissatisfaction and bring it to an end? `Celibate life` stays where the Pali means abstaining from sex. Earlier notes above keep the older wording as history.

## Stock Wording: 2026-12-25

- One wording was chosen for each stock phrase and used in every text. Where an
  earlier decision in this file quotes a wording that is listed here as changed,
  this section replaces it.
- `The deity approached the Buddha, bowed` is now `The deity went to the Buddha,
  bowed`.

## Readability Review

- Standard: `plain-english-v1`
- Status: `provisional`
- Source check: drafted against the VRI text; the prose frame, every line of
  the twelve verses, and the closing line are rendered.
- Automated governance review: complete; the full repository suite passed on
  2026-12-18.
- Human read-aloud usability review: optional, not recorded.
- Newcomer comprehension review: optional, not recorded.

## Wave 16 Role

Snp 2.4 is the second Wave 16 queue item and the third Sutta Nipāta surface.
It follows Snp 1.1 in reading set 2.
