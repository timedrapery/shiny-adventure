# Snp 1.1 Translation Notes

This document is the companion rationale for
[Snp 1.1: Uraga Sutta](snp1-1-uraga-sutta.md). The main translation is the
primary study surface; this file records debated translation choices,
source-audit calls, and edition notes that govern it.

## Source Base

- Primary source: the Pali text of Snp 1.1 in the Chaṭṭha Saṅgāyana edition
  (VRI, Khuddakanikāya, Suttanipātapāḷi, Uragavagga), read through
  `scripts/vri_source.py`. 242 Pali words.
- Snp 1.8 used SuttaCentral's Bilara segmentation. The two editions agree on
  these verses in sense.
- The discourse ends with `Uragasuttaṁ paṭhamaṁ niṭṭhitaṁ`, rendered `The
  first discourse, on the snake, is finished.`, the shape of Snp 1.8's close.
- Control surfaces: Snp 1.8 for Sutta Nipāta framing; the `kodha`, `rāga`,
  `taṇhā`, `māna`, `bhava`, `vitakka`, `papañca`, `anusaya`,
  `akusala-mūla`, and `nīvaraṇa` records.

## Sutta Nipāta Framing

The framing settled in the Snp 1.8 notes holds: the verses are numbered
within the discourse, one stanza per verse and one line per verse line,
under a `Verses` heading. This is the second Sutta Nipāta surface.

## Governing Decisions

- **The refrain.** `So bhikkhu jahāti orapāraṁ, urago jiṇṇamivattacaṁ
  purāṇaṁ` is `that bhikkhu gives up both the near shore and the far, / as a
  snake sheds its old, worn-out skin.` It is identical in all seventeen
  verses, as in the Pali.
- `orapāraṁ` is `both the near shore and the far`. The word joins `ora`
  (this side) and `pāra` (the far side). The commentary reads it as this
  world and the next, or the inner and outer sense fields. The point is that
  a person freed this way holds on to neither side; the English keeps the
  image and does not choose one reading.
- `kodha` is `anger` (verse 1) and `kopa` `anger` (verse 6). The Pali uses two
  words; English has one plain word for both.
- `visaṭaṁ sappavisaṁva osadhehi` is `as herbs check the spread of a snake's
  venom`.
- `bhisapupphaṁva saroruhaṁ vigayha` is `like someone wading in to cut a
  lotus from a lake`.
- `udacchidā` is `cut off`, and `udabbadhī` (verse 4) `swept away`, to fit the
  flood. `asesaṁ` is `without remainder`.
- `nājjhagamā bhavesu sāraṁ` is `found no core in any state of becoming`,
  with `sāra` as `core`, as in SN 22.95. `vicinaṁ pupphamiva udumbaresu` is
  `as someone searching fig trees finds no flower`: the fig's flowers are
  hidden inside the fruit and are never seen.
- `itibhavābhavatañca vītivatto` is `who has gone beyond becoming this or
  that`.
- `vitakkā vidhūpitā` is `thinking is burned away`, and `ajjhattaṁ
  suvikappitā` `cut off inwardly`.
- **`Yo nāccasārī na paccasārī` is `Whoever neither runs ahead nor falls
  behind`.** It names someone who neither overshoots nor lags: not straining
  ahead and not slipping back. It opens six verses in a row (8 to 13).
- `papañca` is `proliferation`, its record.
- `sabbaṁ vitathamidaṁ` is `All this is unreal`. `vitatha` is `not as it
  seems`, the opposite of `tatha` (true, as it is).
- `vītalobho`, `vītarāgo`, `vītadoso`, and `vītamoho` are `free of greed`,
  `free of passion`, `free of aversion`, and `free of delusion`.
- `mūlā ca akusalā samūhatāse` is `whose roots of the unwholesome are pulled
  out`, following the `akusala-mūla` record.
- `darathaja` is `born of distress`, and `vanathaja` `born of the thicket`. The
  thicket is the tangle of wanting, a common image in the suttas.
- `anigho tiṇṇakathaṁkatho visallo` is `untroubled, past doubt, free of
  arrows`, with `salla` as `arrow`, as in SN 36.6 and MN 63.

## Practice Clarifications

- The snake does not tear off its skin. The old skin has worn out, and the
  snake slips free. The verses describe letting go of this kind: what falls
  away when it no longer fits.
- Each verse names a different thing to give up, from anger in the first to
  the five hindrances in the last, but the result is always the same.

## Readability Review

- Standard: `plain-english-v1`
- Status: `provisional`
- Source check: drafted against the VRI text; every line of all seventeen
  verses is rendered, and the closing line.
- Automated governance review: complete; the full repository suite passed on
  2026-12-18.
- Human read-aloud usability review: optional, not recorded.
- Newcomer comprehension review: optional, not recorded.

## Wave 15 Role

Snp 1.1 is the seventh Wave 15 queue item and the second Sutta Nipāta
surface. It follows Snp 1.8 in reading set 2.
