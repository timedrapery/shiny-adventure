# SN 45.8 Translation Notes

This document records the source and editorial decisions for
[SN 45.8: Vibhaṅga Sutta](sn45-8-vibhanga-sutta.md).

## Source Base

- Primary source: SuttaCentral Bilara Mahāsaṅgīti root text, segment IDs
  `sn45.8:1.1`–`sn45.8:10.7`.
- Source check, 2026-12-25: the Pali text of SN 45.8 in the Chaṭṭha Saṅgāyana
  edition (VRI, Saṃyuttanikāya, Mahāvaggapāḷi), read through
  `scripts/vri_source.py`. 309 Pali words.
- Canonical reader source: <https://suttacentral.net/sn45.8/pli/ms>.
- Control surfaces: the matching path definitions in MN 141, the right-effort
  formula in SN 51.13, the remembering and unification of mind definitions in SN 48.10,
  and the governed path-factor records.
- The discourse has about 300 Pali words after front matter is excluded.

## Governing Decisions

- **`ariya` remains `noble`.** The adjective appears in the collective path
  name, in `noble disciple`, and in the noble ones' description of the third
  mental theme. The established compound `noble eightfold path` stays intact.
  This surface directly anchors the previously orphaned `ariya` major record.
- **The path-factor names follow current house policy.** In particular,
  `sammāsaṅkappa` is `right attitude`, `sammāsati` is `right remembering`, and
  `sammāsamādhi` is `right unification of mind`. The translation does not rotate back to
  `right intention`, `right mindfulness`, or `right concentration`.
- **The four-truth definition of right view follows the existing control
  passage.** Repeating `knowledge` preserves the four occurrences of `ñāṇa`
  and avoids confusing that term with the repository's separate `knowing`
  rendering for `viññāṇa`.
- **`abrahmacariyā veramaṇī` is `abstaining from sexual activity`.** This
  differs legitimately from MN 141, whose right-action definition uses
  `kāmesumicchācārā veramaṇī`, abstaining from sexual misconduct. The present
  discourse is addressed to bhikkhus and states the celibacy formula.
- **The right-effort wording follows SN 51.13.** `chandaṁ janeti vāyamati
  vīriyaṁ ārabhati cittaṁ paggaṇhāti padahati` is rendered `generates desire,
  makes an effort, arouses energy, takes hold of the heart, and exerts
  themselves`. The repeated tasks are formatted as a list so readers can see
  the four different jobs without losing the repeated governing action.
- **The four establishments of sati follow the existing control
  surfaces.** `kāya`, `vedanā`, and `citta` are `body`, `feeling`, and
  `heart`; the technical fourth object remains `dhammas` rather than being
  flattened into the same English used for wholesome and unwholesome mental
  qualities.
- **Right unification of mind is defined by the four mental themes.** The translation
  follows the current governed sequence: `pīti` is `rejoicing`, `sukha` is
  `satisfaction`, `upekkhā` is `dynamic balance`, and `jhāna` is `mental
  theme`. The passage stays practical and avoids trance or concentration
  language. `Somanassa` takes its controlled alternate `joy` in the direct
  pair `joy and sadness`; this prevents the line from being confused with the
  separate `muditā` use of `gladness`. The second theme's inner settling is
  expressed as a verb so it is not confused with `amoha`, governed elsewhere
  as `clarity`.

## Peyyāla Handling

The source abbreviates the opening factor list as `sammādiṭṭhi …pe…
sammāsamādhi`. Because all eight factors are then defined one by one, the
reader edition prints the complete list as a navigation aid.

The source also writes the first and fourth right-effort rounds in full while
abbreviating the two middle rounds. The edition expands those middle rounds
from the identical governed formula. No new doctrinal content is supplied;
only the repeated wording represented by the source's peyyāla is restored.

## Wording Revision: 2026-11-08

- By explicit editorial decision, this translation follows Dhammarato's
  teaching usage, recorded in the
  [talk transcripts profile](../dhammarato-talk-transcripts-profile.md).
- `samādhi` and its compounds now use `unification of mind`, or the compact
  `unification` inside compounds (for example `right unification of mind`,
  `born of unification`), in place of `composure`.
- `cetaso ekodibhāva` and related `ekodi` wording now use `singleness` or
  `single`, so it stays distinct from `unification`.

## Wording Revision: 2026-12-20

- These changes apply the [December 2026 house term decisions](../house-term-decisions-2026-12.md).
- `samādhi` is `collectedness` (`right collectedness`, `born of collectedness`, `the collectedness awakening factor`), and `samāhita` is `collected`, in place of `unification of mind` and `unified`. The earlier wording notes above record the previous choice.
- `pīti` as a noun is `joy` (`joy and satisfaction born of seclusion`, `the joy awakening factor`, `the fading of joy`) in place of `rejoicing`; the verb stays `rejoice`. `sukha` in practice passages is `satisfaction`, replacing `ease` and `happiness` where they had crept in.
Lower-case `dhamma` now reads `thing` and `dhammas` and `phenomena` read `things` ("All things are not-self", "observing things among things"); `Dhamma` with a capital (reality, the teaching, the Dhamma eye, a Dhamma exposition, the refuge) stays. This follows the December 2026 house term decisions (docs/house-term-decisions-2026-12.md) and replaces the earlier wording recorded above where they conflict.

## Source Check and Wording Revision: 2026-12-25

- Every sentence was compared with the Chaṭṭha Saṅgāyana text. Everything the
  Pali says is now said in full, also where the printed Pali has `…pe…`.
- The four right efforts use one wording in every text: `generates wise wanting
  so that unarisen harmful, unwholesome qualities do not arise`, with the
  effort, the energy, the heart, and the exertion repeated each time.
- `Chandaṃ janeti` is `generates wise wanting`. It had been `generates desire`,
  the word kept for the unwholesome kind.
- `Abstaining` is repeated for each kind of speech and action, `bhikkhus` is
  back wherever the Buddha says it, and the second mental theme uses the shared
  wording.

## Readability Review

- Standard: `plain-english-v1`
- Status: `provisional`
- Source-fidelity check: made while drafting, against the cited segmented
  Pali. This was not an independent sign-off, and none is recorded in
  `reviews/newcomer-review-ledger.json`.
- Source check, 2026-12-25: complete; every sentence was compared with the VRI
  text, and the changes are listed in the section dated that day. This is not a
  source-fidelity sign-off, which is still pending.
- Automated governance review: complete; the full repository suite passed on
  2026-12-25.
- Human read-aloud usability review: pending.
- Newcomer comprehension review: pending.

This surface remains provisional until the human reviews are recorded.

## Wave 9 Role

SN 45.8 is the first Wave 9 surface. The 2026-08-25 leverage audit selected it
because it anchors the orphan major `ariya` in a complete, manageable
explanation of the noble eightfold path and strengthens the only remaining
dark term in the governed path-factor cluster.
