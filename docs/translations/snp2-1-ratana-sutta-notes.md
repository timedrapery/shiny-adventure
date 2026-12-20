# Snp 2.1 Translation Notes

These notes record the source base, house decisions, source-audit calls, and
readability status that govern the
[Snp 2.1 translation](snp2-1-ratana-sutta.md).

## Source Base

- Primary source: the Pali text of Snp 2.1 in the Chaṭṭha Saṅgāyana edition
  (VRI, Khuddakanikāya, Suttanipātapāḷi), read through
  `scripts/vri_source.py`. 346 Pali words.
- The text is seventeen stanzas. Stanzas 3 to 14 end with the refrain `idampi
  … ratanaṁ paṇītaṁ, etena saccena suvatthi hotu`. The English keeps the
  refrain every time.
- The edition gives no prose frame. The commentary's story of the plague at
  Vesālī is not part of the root text and is not added.
- `Ratanasuttaṁ paṭhamaṁ niṭṭhitaṁ` is `The Jewel Discourse, the first, is
  finished.`
- Control surfaces: Snp 2.4 and Snp 1.8 for Sutta Nipāta verse style;
  AN 11.12 for the eight persons and four pairs; MN 64 and the December 2026
  decisions for the three fetters.

## Governing Decisions

- **`ratana` is `jewel`, and `paṇīta` is `precious`** in the refrain and
  `sublime` for the Dhamma in stanza 4. `etena saccena suvatthi hotu` is `By
  this truth may there be well-being`.
- `bhūta` is `beings`. `bhummāni vā yāni va antalikkhe` is `of the earth or
  of the sky`.
- `khaya`, `virāga`, and `amata` are `wearing away`, `fading`, and `the
  deathless`, from their records.
- `samādhi` is `collectedness`. `samādhimānantarika` is `collectedness with
  immediate result`.
- `nibbuti` is `cooling`, and `nibbanti … yathāyaṁ padīpo` is `are cooled, as
  this lamp goes out`. These follow the December 2026 decision that the
  nibbāna family means cooling.
- `sakkāyadiṭṭhi`, `vicikicchā`, and `sīlabbata` are `personality belief`,
  `doubt`, and `habits and observances`, from the December decisions.
- `ariyasacca` is `noble truth`, and `sappurisa` is `good person`.
- `appamatta` and `pamatta` are `heedful` and `heedless`. `bhava` is
  `becoming`: `na te bhavaṁ aṭṭhamamādiyanti` is `do not take up an eighth
  becoming`.
- `chaccābhiṭhānāni` is `the six grave wrongs`. `diṭṭhapada` is `one who has
  seen the path`.
- `chanda` in `avirūḷhichandā` is `desire`, the default rendering, since it
  is the desire that no longer grows.

## Practice Clarifications

- The verses praise the three jewels one by one, and each praise is offered
  as a truth that can protect. The protection rests on what is true about the
  Buddha, the Dhamma, and the Saṅgha.
- Most stanzas are about the Saṅgha, and they describe what a person who has
  seen the truths is like: unshaken, unable to hide a wrong, and cooled.

## Readability Review

- Standard: `plain-english-v1`
- Status: `provisional`
- Source check: drafted against the VRI text; every line is rendered.
- Automated governance review: complete; the full repository suite passed on
  2026-12-20.
- Human read-aloud usability review: optional, not recorded.
- Newcomer comprehension review: optional, not recorded.

## Wave 17 Role

Snp 2.1 is the sixth Wave 17 queue item. It joins reading set 2 after
Snp 2.4, the other well-known Sutta Nipāta chant.
