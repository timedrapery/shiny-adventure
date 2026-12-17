# SN 15.3 Translation Notes

These notes record the source base, house decisions, source-audit calls, and
readability status that govern the
[SN 15.3 translation](sn15-3-assu-sutta.md).

## Source Base

- Primary source: the Pali text of SN 15.3 in the Chaṭṭha Saṅgāyana edition
  (VRI, Saṁyuttanikāya, Nidānavaggapāḷi), read through `scripts/vri_source.py`.
  183 Pali words.
- The source abbreviates three passages, and the translation writes all
  three out:
  - The setting (`Sāvatthiyaṁ viharati…pe…`) is `At Sāvatthī, the Buddha
    said:`, following SN 22.22 and the other abbreviated Saṁyutta openings.
  - The list of losses gives the full refrain only for a mother's death and
    for illness. The father, brother, sister, son, daughter, relatives, and
    wealth lines (`…pe…`) are restored on the same pattern.
  - The closing refrain (`Anamataggoyaṁ, bhikkhave, saṁsāro …pe…
    yāvañcidaṁ`) is restored from the standard Anamatagga Saṁyutta close, as
    in SN 15.1: `evaṁ dīgharattaṁ vo, bhikkhave, dukkhaṁ paccanubhūtaṁ
    tibbaṁ paccanubhūtaṁ byasanaṁ paccanubhūtaṁ, kaṭasī vaḍḍhitā`.
- `Tatiyaṁ` is `The third discourse is finished.`

## Governing Decisions

- `saṃsāra` stays untranslated, as its record directs and as DN 15 prints
  it. The verbs around it carry the gloss: `sandhāvataṁ saṁsarataṁ` is
  `run on and wander on`, using the record's preferred explanation,
  `wandering on`.
- `anamataggoyaṁ saṁsāro` is `this saṃsāra has no known beginning`.
  `pubbā koṭi na paññāyati` is `no first point can be found`.
- `avijjānīvaraṇānaṁ sattānaṁ taṇhāsaṁyojanānaṁ` is `beings ... hindered by
  ignorance and fettered by ignorant wanting`, MN 43's wording for the same
  phrase.
- `amanāpasampayogā manāpavippayogā` is `joined with the disagreeable and
  parted from the agreeable`. `manāpa` is `agreeable`, as in AN 8.39 and MN 137. The
  four-truths line in SN 56.11 uses a different pair (`appiya` / `piya`,
  `disliked` / `liked`), so the two stay apart.
- `kandantānaṁ rodantānaṁ` is `crying and weeping`. `assu passannaṁ
  paggharitaṁ` is `the tears you have shed`; `assu` is `tears` (its record).
- `dīgharattaṁ ... paccanubhūtaṁ` is `for a long time you have experienced`.
  `mātumaraṇa` and the other deaths are `the death of a mother` and so on.
- `byasana` is `misfortune` throughout: `misfortune with relatives`,
  `misfortune with wealth`, `misfortune with illness`, and in the close
  `experienced misfortune`.
- In the close, `dukkhaṁ` is `dissatisfaction` (its record); `tibbaṁ` is
  `pain`; `kaṭasī vaḍḍhitā` is `swelled the cemeteries`.
- `alameva sabbasaṅkhāresu nibbindituṁ, alaṁ virajjituṁ, alaṁ vimuccituṁ`
  is `enough to grow disenchanted with all that has been put together, enough
  for passion for it to fade, enough to be freed from it`. `sabbe saṅkhārā`
  follows the `all that has been put together` record; `nibbidā` is
  `disenchantment`.
- `Sādhu sādhu ... evaṁ dhammaṁ desitaṁ ājānātha` is `Good, good, bhikkhus!
  It is good that you understand my teaching in this way.`, following MN 22
  and MN 38.
- `saṃsāra` is printed with `ṃ`, matching its term record and DN 15. Pali
  quoted in these notes keeps the edition's `ṁ`.

## Practice Clarifications

- The sutta is not meant to cause despair. It uses the size of past grief
  to make one point: this has gone on long enough.
- The last sentence turns grief into a reason for disenchantment, the
  cooling of fascination that leads toward release.

## Readability Review

- Standard: `plain-english-v1`
- Status: `provisional`
- Source check: drafted against the VRI text; every sentence is rendered,
  with all three abbreviated passages restored.
- Automated governance review: complete; the full repository suite passed on
  2026-12-17.
- Human read-aloud usability review: optional, not recorded.
- Newcomer comprehension review: optional, not recorded.

## Wave 14 Role

SN 15.3 is the seventh Wave 14 queue item. It is the queue's first
running-text anchor for `saṃsāra`. It follows SN 56.31 in reading set 2.
