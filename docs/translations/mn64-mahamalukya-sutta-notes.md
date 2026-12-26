# MN 64 Translation Notes

This document is the companion rationale for
[MN 64: Mahāmālukya Sutta](mn64-mahamalukya-sutta.md). The main translation is
the primary study surface; this file records debated translation choices,
source-audit calls, and edition notes that govern it.

## Source Base

- First draft made from: the Pali text of MN 64 as segmented in SuttaCentral's
  Bilara data.
- Source check, 2026-12-25: the Pali text of MN 64 in the Chaṭṭha Saṅgāyana
  edition (VRI, Majjhimanikāya, Majjhimapaṇṇāsapāḷi), read through
  `scripts/vri_source.py`. 1,007 Pali words.
- Control surface: the repository's current term policy, especially
  `saṃyojana`, `orambhāgiya-saṃyojana`, `anusaya`, `sakkāyadiṭṭhi`,
  `vicikicchā`, `sīlabbata-parāmāsa`, `kāmacchanda`, `kāma-rāga`, `byāpāda`,
  `nissaraṇa`, `yathābhūtaṃ pajānāti`, `jhāna`, `vitakka`, `vicāra`, `pīti`,
  `sukha`, `rūpa`, `vedanā`, `saññā`, `saṅkhārā`, `viññāṇa`, `anicca`,
  `dukkha`, `anattā`, `suññatā`, `amata`, `upadhi`, `paṭinissagga`,
  `taṇhā`, `khaya`, `virāga`, `nirodha`, `nibbāna`, `āsava`, `cetovimutti`,
  `paññāvimutti`, and the generated bondage-residue, jhāna, five-heaps,
  consummation-interface, and three-marks control sheets.
- Working method: the discourse was governed as one argument about how lower
  fetters become active and how their underlying tendencies are abandoned,
  rather than as a loose collection of similes and meditative attainments.

## Governing Decisions

- `saṃyojana` remains `fetter`.
- `pañcorambhāgiyāni saṃyojanāni` is rendered `the five lower fetters`.
- `anusaya` remains `underlying tendency`, preserving the latent force that the
  infant simile is designed to expose.
- Mālukyaputta's initial `kāmacchanda` is rendered `sensual desire`, while
  the Buddha's later `kāma-rāga` is rendered `passion for sensuality`. The
  distinction is kept because the source itself shifts terms.
- `byāpāda` is rendered `ill will` in both the list and the
  later lower-fetter analysis. This keeps the text aligned with the live
  `byāpāda` record while preserving the fetter context in the notes.
- The infant-simile tendency lines render direct compounds as:
  `underlying tendency toward identity view`, `underlying tendency toward
  doubt`, `underlying tendency toward grasping at habits and observances`,
  `underlying tendency toward sensual passion`, and `underlying tendency toward
  ill will`.
- `nissaraṇaṃ yathābhūtaṃ pajānāti` is rendered `discerns its escape as it has
  come to be`, preserving both the escape-family and the processive
  yathābhūta language.
- `jhāna` remains `mental theme`, with the first four members coordinated with
  the existing DN 2, MN 19, MN 44, MN 99, and MN 141 surfaces.
- `ākāsānañcāyatana`, `viññāṇañcāyatana`, and `ākiñcaññāyatana` are rendered
  `sphere of boundless space`, `sphere of boundless knowing`, and `sphere of
  nothingness`.
- `amatā dhātu` is rendered `element of the deathless`, so `amata` remains
  distinct from `nibbāna` and from `asaṅkhata`.
- The consummation formula is rendered from the existing local controls:
  `the calming of all constructions, the relinquishment of all supports, the
  wearing away of ignorant wanting, fading, quenching, nibbāna`.
- `dhammarāga` and `dhammanandī` are rendered `passion for the Dhamma` and
  `relishing in the Dhamma` as document-level renderings. No new term record
  is added because this surface does not yet prove a repeated family need.
- `cetovimutti` and `paññāvimutti` are rendered `release of mind` and `release
  through discernment`.

## Re-audit Calls

- The translation keeps `Bhante` in the replies to the Buddha, matching
  the repo's governed dialogue voice.
- The Buddha's rebuke of Mālukyaputta is not treated as a rejection of
  the lower-fetter list itself. The problem is that a merely active-state list
  leaves the infant-simile challenge unanswered unless underlying tendencies
  are distinguished from manifest fetters.
- `vicikicchā` is `doubt` when it is active and overwhelming
  the heart. The compound `vicikicchānusaya` is rendered with the
  existing minor-entry wording `underlying tendency toward doubt`.
- `kāmacchanda` appears only in Mālukyaputta's opening list and the infant
  challenge. The main analysis uses `kāma-rāga`, so the translation shifts
  there to `passion for sensuality`.
- `thāmagata appaṭivinīta` is rendered `firmly established, not brought under
  training`. The point is that the arisen state has strength and has not been
  disciplined or removed.
- The learned noble disciple's refrain uses `abandoned together with its
  underlying tendency` for `sānusayā pahīyati`, because the discourse is about
  abandoning both the active manifestation and the latent residue.
- The tree simile uses `bark`, `sapwood`, and `heartwood`. It supports the
  practical point that lower fetters are not reached by skipping the path that
  cuts through the outer layers first.
- The Ganges simile renders `cittaṃ pakkhandati pasīdati santiṭṭhati
  vimuccati` as the heart leaping forward, becoming confident,
  settling, and being released. This keeps four movements audible rather than
  flattening the line into generic faith.
- `upadhivivekā` is rendered `with seclusion from supports`. This keeps the
  connection to the `upadhi` headword while avoiding a premature metaphysical
  expansion.
- `sabbaso kāyaduṭṭhullānaṃ paṭippassaddhiyā` is rendered `with the complete
  calming of bodily heaviness`. This is a local readability choice because no
  current term record requires a broader policy change.
- The first mental-theme analysis keeps the five experiential categories in
  their broad process forms: form, feeling, recognition, putting
  things together, and knowing.
- The formless-sphere analyses omit form from the contemplated categories,
  following the root's shift from `rūpagataṃ ... viññāṇagataṃ` to
  `vedanāgataṃ ... viññāṇagataṃ`.
- The root abbreviates the repeated mental-theme and formless-sphere analyses
  with ellipses. The translation expands only enough to keep the argument
  readable while making clear that the same deathless-element turn and the same
  two outcomes govern each attainment.
- The formless sequence stops at the sphere of nothingness because the Pali
  source stops there in this discourse.
- `dhammarāga` and `dhammanandī` are kept positive-but-still-conditioned. The
  line explains non-returning when the outflows have not yet worn away; it does
  not make passion or relishing into the final release itself.
- Ānanda's final question keeps the pair `release of mind` and `release
  through discernment` visible. The Buddha's answer attributes the
  difference to faculties, not to two unrelated paths.

## Practice Clarifications

- MN 64 is a key surface for keeping `anusaya` and `saṃyojana` apart. A fetter
  can be actively overwhelming the heart, while an underlying tendency
  can lie underneath even when the active object has not yet appeared.
- The infant simile matters because it blocks a shallow reading in which only
  currently manifest states count. The child does not yet have identity,
  dhammas, rules, sensualities, or beings in the relevant practical sense, but
  tendencies still lie underneath.
- The learned noble disciple is not merely suppressing lower fetters. The
  refrain says the state is abandoned together with its underlying tendency.
- The path cannot be skipped. The tree simile and the Ganges simile both make
  the point that knowing, seeing, and abandoning the lower fetters requires the
  path and way of practice.
- The mental themes and formless spheres are not treated as final destinations.
  In each case the bhikkhu turns the heart back from whatever dhammas
  are present there and brings it to the element of the deathless.
- The analysis of form, feeling, recognition, putting things together,
  and knowing keeps refined meditative experience inside the same
  impermanence, dissatisfaction, emptiness, and not-self scrutiny as ordinary
  experience.
- The fallback outcome is still high but not final arahantship: because of
  passion for the Dhamma and relishing in the Dhamma, one may become a
  non-returner through the complete wearing away of the five lower fetters.

## Editorial Presentation

- The main translation file uses section headings so the rebuke, similes, path
  analysis, and final distinction between release of mind and release through
  discernment can function as a study text.
- Those headings are editorial aids, not claims that such headings stand in the
  root text itself.
- The repeated lower-fetter analysis is translated in full because it is the
  doctrinal center of the discourse.
- The repeated practice formula is translated in full once and then compressed
  where the Pali itself abbreviates with ellipses.

## Wording Revision: 2026-12-20

- These changes apply the [December 2026 house term decisions](../house-term-decisions-2026-12.md).
- `pīti` as a noun is `joy` (`joy and satisfaction born of seclusion`, `the joy awakening factor`, `the fading of joy`) in place of `rejoicing`; the verb stays `rejoice`. `sukha` in practice passages is `satisfaction`, replacing `ease` and `happiness` where they had crept in.
- `cetovimutti` now reads `release of heart` everywhere, in place of `release of mind` and `liberation of mind`; `vimutta` / `vimuccati` read `released`, in place of `freed`, `freedom`, or `liberation`; `cetaso ekodibhāva` now reads `singleness of heart`; and `citta` leaks that read `mind` now read `heart`. Earlier notes above keep the older wording as history.
- `paṭipadā` now reads `method of practice` everywhere, in place of `path of practice`, `way of practice`, `way leading to`, and `practice leading to`. It is what you do again and again, as often as you remember, once you see the first three noble truths. Where `nirodha` read `cessation` in the four-truths lines, it now reads `quenching`. Earlier notes above keep the older wording as history.
- `sakkāyadiṭṭhi` now reads `personality belief`, in place of `identity view`, and `sakkāya` reads `personality`, in place of `identity`. Believing you are your personality is living a limited life script. Earlier notes above keep the older wording as history.
Lower-case `dhamma` now reads `thing` and `dhammas` and `phenomena` read `things` ("All things are not-self", "observing things among things"); `Dhamma` with a capital (reality, the teaching, the Dhamma eye, a Dhamma exposition, the refuge) stays. This follows the December 2026 house term decisions (docs/house-term-decisions-2026-12.md) and replaces the earlier wording recorded above where they conflict.

## Source Check and Wording Revision: 2026-12-25

- Every sentence was compared with the Chaṭṭha Saṅgāyana text. Everything the
  Pali says is now said in full, also where the printed Pali has `…pe…`.
- The second, third, and fourth mental themes and the three formless spheres
  each have the full reflection and the full result. The earlier version joined
  the themes with `in each case` and shortened the spheres.
- `Pariyuṭṭhitena cetasā` is `with the heart taken over by`, as in AN 3.69 and
  AN 11.9.
- `Tattha parinibbāyī` is `attain final nibbāna there`, as in MN 118 and AN 4.5.
  `Sugata` is `Sugata`. It had been `Fortunate One`.
- `Sabbasaṅkhārasamatha` is `the calming of all putting-things-together`, as in
  MN 22 and MN 26. It had been `the calming of all constructions`.
- `Salla` is `arrow`. It had been `dart`.
- The closing line no longer repeats the title, as in the other texts.

## Readability Review

- Standard: `plain-english-v1`
- Status: `provisional`
- This pass made the opening exchange, tree simile, and final question and
  answer easier to hear, and repaired two broken verb sequences. It preserved
  the lower-fetter, underlying-tendency, mental-theme, formless-sphere, and
  release formulas and their intentional repetition.
- Governed wording left unchanged: `discerns its escape as it has come to be`
  remains source-facing pending any future policy-level revision.
- Source check, 2026-12-25: complete; every sentence was compared with the VRI
  text, and the changes are listed in the section dated that day. This is not a
  source-fidelity sign-off, which is still pending.
- Automated governance review: complete; the full repository verification suite
  passed on 2026-12-25.
- Human read-aloud usability review: pending.
- Newcomer comprehension review: pending.

## Wording Revision: 2026-11-08

- By explicit editorial decision, this translation follows Dhammarato's
  teaching usage, recorded in the
  [talk transcripts profile](../dhammarato-talk-transcripts-profile.md).
- The five named members now use Dhammarato's names: `sensual desire`,
  `ill will`, `sloth and torpor`, `restlessness and worry`, and `doubt`, in
  place of the earlier distraction-family names.

## Edition Status

- This companion now supports the first stable study edition of the repo's MN
  64 translation surface.
- Future revisions should be driven by source-audit gains, term-policy
  expansion, or real readability improvements, not routine wording churn.
- Revision: `Bhagavā` was harmonized from `the Buddha` to `Blessed One`
  throughout the translation text and this notes file, to match the current
  house default confirmed across AN 3.65, SN 12.15, MN 22, and MN 63. This
  closed the cross-surface inconsistency flagged in the MN 63 notes between
  the two Mālukyaputta discourses.
- Later revision: that change has been reversed. `Bhagavā` is now `the Buddha`
  again, here and across every surface, under
  [`terms/major/bhagava.json`](../../terms/major/bhagava.json). The earlier
  harmonization picked the wrong side: it followed the most recent surfaces
  rather than the corpus majority, and it settled a translation-surface
  question inside a notes file, where no check could see it. The rendering is
  now governed in the lexicon and enforced by
  `scripts/check_translation_formula_consistency.py`.
