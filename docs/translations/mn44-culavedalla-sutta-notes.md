# MN 44 Translation Notes

This document is the companion rationale for
[MN 44: Cūḷavedalla Sutta](mn44-culavedalla-sutta.md). The main translation is
the primary study surface; this file records debated translation choices,
source-audit calls, and edition notes that govern it.

## Source Base

- First draft made from: the Pali text of MN 44 as segmented in SuttaCentral's
  Bilara data.
- Source check, 2026-12-25: the Pali text of MN 44 in the Chaṭṭha Saṅgāyana
  edition (VRI, Majjhimanikāya, Mūlapaṇṇāsapāḷi), read through
  `scripts/vri_source.py`. 1,237 Pali words.
- Control surface: the repository's current term policy, especially
  `sakkāya`, `sakkāyadiṭṭhi`, `pañcupādānakkhandhā`, `upādāna`, `chanda`,
  `rāga`, `taṇhā`, `kāmataṇhā`, `bhavataṇhā`, `vibhavataṇhā`, `ariyasāvaka`,
  `sammādiṭṭhi`, `sammāsaṅkappa`, `sammāvācā`, `sammākammanta`,
  `sammāājīva`, `sammāvāyāma`, `sammāsati`, `sammāsamādhi`, `samādhi`,
  `ekaggatā`, `satipaṭṭhāna`, `sammappadhāna`, `kāyasaṅkhāra`,
  `vacīsaṅkhāra`, `cittasaṅkhāra`, `vitakka`, `vicāra`, `vedanā`, `saññā`,
  `sukha-vedanā`, `dukkha-vedanā`, `adukkhamasukha-vedanā`, `anusaya`,
  `rāga-anusaya`, `paṭigha-anusaya`, `avijjā-anusaya`, `jhāna`, `vimutti`,
  `vijjā`, and `nibbāna`.
- Working method: the dialogue was governed as one chain of definitions rather
  than as independent doctrinal snippets, because later answers about
  attainment, feeling, and release depend on the opening analysis of
  identity and grasping.

## Governing Decisions

- `sakkāya` is rendered `identity`, not body, personality, or self as an
  abstract doctrine.
- `sakkāyadiṭṭhi` remains `identity view`.
- `pañcupādānakkhandhā` remains `five grasped-at heaps`, and the individual
  members are rendered as `grasped-at heap of form`, `grasped-at heap of feeling`,
  `grasped-at heap of recognition`, `grasped-at heap of putting
  things together`, and `grasped-at heap of knowing`.
- `upādāna` remains `grasping`, so the answer about
  `chandarāga` reads as the desire-and-passion movement inside the five
  grasped-at heaps rather than as a separate substance called clinging.
- The ignorant-wanting formula stays aligned with SN 56.11, MN 9, and MN 141:
  `that ignorant wanting that leads to renewed becoming, accompanied by
  relishing and passion, delighting here and there`.
- The eight path factors stay aligned with MN 9 and MN 117: `right view`,
  `right attitude`, `right speech`, `right action`, `right livelihood`, `right
  effort`, `right remembering`, and `right unification of mind`.
- `saṅkhata` and `asaṅkhata` are rendered `conditioned` and `unconditioned` in
  the question about the noble eightfold path.
- `samādhi` is now `unification of mind`; `cittassa ekaggatā` is rendered
  `directness of the heart`.
- `satipaṭṭhāna` is rendered `establishments of sati` in the technical answer
  about signs of unification of mind, preserving the repository's refusal of
  mindfulness-language while keeping the framework recognizable.
- `kāyasaṅkhāra`, `vacīsaṅkhāra`, and `cittasaṅkhāra` are rendered `body
  conditioner`, `verbal conditioner`, and `mind conditioner`.
- `saññāvedayitanirodhasamāpatti` is rendered `attainment of cessation of
  recognition and feeling`. This is a controlled compound-specific use
  of cessation-language and does not alter the default `nirodha` policy of
  `quenching` in the identity and path formulas.
- `sukha-vedanā`, `dukkha-vedanā`, and `adukkhamasukha-vedanā` are rendered
  `pleasant feeling`, `unpleasant feeling`, and `feeling that is neither
  unpleasant nor pleasant`.
- The release-side close keeps the live sequence `ignorance`, `clear
  knowledge`, `release`, and `nibbāna`.

## Re-audit Calls

- Visākha's repeated respectful address to Dhammadinnā is left as `Ayye`. The
  choice parallels the repository's use of `Bhante` in Buddha-address formulas
  without forcing the feminine vocative into awkward English such as
  `Venerable sir`.
- Dhammadinnā's address `āvuso visākha` is rendered `friend Visākha`, matching
  the repository's handling of peer and non-Buddha dialogue address.
- The opening identity analysis keeps the five grasped-at heaps explicit rather
  than reducing the answer to a summary. MN 44 is valuable precisely because it
  says identity is the five grasped-at heaps and then distinguishes that from
  grasping.
- The answer on grasping is deliberately not rendered as "clinging is
  neither the same as nor different from the aggregates." The local policy
  requires both `upādāna` and `pañcupādānakkhandhā` to stay audible in their
  governed forms.
- The identity-view formula uses `regards ... as self`, following the existing
  `attā` examples, and then expands the fourfold pattern across all five
  heaps instead of leaving the root's ellipsis unresolved for readers.
- `sīlakkhandha`, `samādhikkhandha`, and `paññākkhandha` are rendered
  `conduct heap`, `unification heap`, and `discernment heap`. This keeps
  the `khandha` family visible while avoiding the inherited aggregate-language
  that the repository generally treats as a drift risk.
- The unification of mind answer keeps `signs` for `nimittā` and `equipment` for
  `parikkhārā`. These are document-level renderings because no current term
  record requires a broader policy change.
- The cessation-attainment section uses `quenched` and `arises` for the order
  of the three conditioners, while retaining `attainment of cessation` for the
  technical compound itself.
- `suññato phasso`, `animitto phasso`, and `appaṇihito phasso` are rendered
  `emptiness contact`, `signless contact`, and `wishless contact` so the
  release-side contemplative family stays compact and governed.
- The first and fourth mental-theme passages stay aligned with MN 19: thinking
  and pondering, rejoicing and satisfaction born of seclusion, and purity of
  remembering
  through dynamic balance are retained rather than converted to concentration
  or absorption language.
- `anuttaresu vimokkhesu pihaṁ upaṭṭhāpayato` is rendered with `longing for
  unsurpassed releases`. The line preserves the strange but important point
  that an unpleasant feeling can be present in a wholesome aspiration without
  the
  underlying tendency toward resistance lying there.
- `nibbānogadhaṁ`, `nibbānaparāyanaṁ`, and `nibbānapariyosānaṁ` are rendered
  `grounded in nibbāna`, `directed to nibbāna`, and `completed in nibbāna`.
  The sentence is meant to stop the counterpart-question chain without turning
  nibbāna into a further item that needs an opposite.

## Practice Clarifications

- MN 44 is one of the repository's strongest surfaces for distinguishing
  identity from grasping. The five grasped-at heaps are what the Buddha
  calls identity; the desire and passion in regard to them is the grasping there.
- The path is not presented as unconditioned. It is conditioned training that
  leads to the quenching of identity.
- The path factors are also not a fourth structure standing outside conduct,
  unification of mind, and discernment. MN 44 explicitly gathers the path factors
  into those three heaps.
- Unification of mind is not mere concentration. Dhammadinnā defines it through
  directness of the heart, signs, equipment, and development.
- The three-conditioner section is important for breathing practice because it
  directly connects in-breathing and out-breathing with the body conditioner,
  thinking and pondering with the verbal conditioner, and recognition and
  feeling with the mind conditioner.
- The cessation-attainment section should not be read as self-command. The
  bhikkhu does not enter or emerge by narrating the state to himself; the
  heart has already been developed in such a way that it leads there.
- The feeling section prevents two opposite mistakes: pleasant feeling
  is not automatically a problem, and unpleasant feeling is not automatically
  resistance. The underlying tendency depends on how the feeling is met and on
  the training context.
- The final counterpart sequence matters because it moves from feeling
  through ignorance, clear knowledge, release, and nibbāna, then refuses to
  make nibbāna another term in an endless chain of opposites.

## Editorial Presentation

- The main translation file uses section headings so the question-and-answer
  sequence can function as a study text.
- Those headings are editorial aids, not claims that such headings stand in the
  root text itself.
- Repeated question formulas are translated fully where they establish a new
  section, while some repeated vocative cadence is kept compact so the dialogue
  remains readable.
- The root's ellipses in the identity-view section are expanded in English
  because the five-heap pattern is the doctrinal point of the passage.

## Wording Revision: 2026-11-08

- By explicit editorial decision, this translation follows Dhammarato's
  teaching usage, recorded in the
  [talk transcripts profile](../dhammarato-talk-transcripts-profile.md).
- `samādhi` and its compounds now use `unification of mind`, or the compact
  `unification` inside compounds (for example `right unification of mind`,
  `born of unification`), in place of `composure`.
- The samādhi definition's `equipment` question and answer use `its
  equipment`, so the English does not stack `equipment of unification of
  mind`. `equipment` for `parikkhārā` is unchanged.

## Edition Status

- This companion now supports the first stable study edition of the repo's MN
  44 translation surface.
- Future revisions should be driven by source-audit gains, term-policy
  expansion, or real readability improvements, not routine wording churn.

## Wording Revision: 2026-12-20

- These changes apply the [December 2026 house term decisions](../house-term-decisions-2026-12.md).
- `samādhi` is `collectedness` (`right collectedness`, `born of collectedness`, `the collectedness awakening factor`), and `samāhita` is `collected`, in place of `unification of mind` and `unified`. The earlier wording notes above record the previous choice.
- `pīti` as a noun is `joy` (`joy and satisfaction born of seclusion`, `the joy awakening factor`, `the fading of joy`) in place of `rejoicing`; the verb stays `rejoice`. `sukha` in practice passages is `satisfaction`, replacing `ease` and `happiness` where they had crept in.
- `kāyasaṅkhāra`, `vacīsaṅkhāra`, and `cittasaṅkhāra` now read `what puts the body together`, `what puts speech together`, and `what puts the heart together`, in place of `body conditioner`, `verbal conditioner`, and `mind conditioner`. `padhānasaṅkhārā` in SN 51.13 now reads `the exertions that put it together`, and the DN 16 heading for `āyusaṅkhāra` now matches the body text, `force of vitality`. Earlier notes above keep the older wording as history.
- `sīla` now reads `habits` where it fits best, often `good habits` where the text praises it, with `conduct` kept where it reads better. How you conduct yourself is often your habit. `adhisīla` is `higher habits` and `adhicitta` is `higher heart`. Other words rendered `conduct` (`caraṇa`, `samācāra`, `duccarita`) are unchanged. Earlier notes above keep the older wording as history.
- `brahmacariya` now reads `holy life`, in place of `spiritual life`: what is more holy than to see dissatisfaction and bring it to an end? `Celibate life` stays where the Pali means abstaining from sex. Earlier notes above keep the older wording as history.
- `sakkāyadiṭṭhi` now reads `personality belief`, in place of `identity view`, and `sakkāya` reads `personality`, in place of `identity`. Believing you are your personality is living a limited life script. Earlier notes above keep the older wording as history.
`satipaṭṭhāna` now reads `establishment of remembering` (plural `establishments of remembering`) in place of `establishment of sati`. The Pali name stays in sutta titles. This follows the December 2026 house term decisions (docs/house-term-decisions-2026-12.md) and replaces the earlier wording recorded above where they conflict.
Lower-case `dhamma` now reads `thing` and `dhammas` and `phenomena` read `things` ("All things are not-self", "observing things among things"); `Dhamma` with a capital (reality, the teaching, the Dhamma eye, a Dhamma exposition, the refuge) stays. This follows the December 2026 house term decisions (docs/house-term-decisions-2026-12.md) and replaces the earlier wording recorded above where they conflict.
Word slips fixed under the December 2026 house term decisions (docs/house-term-decisions-2026-12.md): `dukkha` reads `dissatisfaction` (adjective `dissatisfying`) where `suffering`, `unsatisfactory`, or `dissatisfactory` had slipped in; `anicca` reads `impermanent` in place of `inconstant`; `nirodha` reads `quenching` in place of `cessation`; and `parinibbāyī` reads `fully cooled` in place of `extinguished`.

## Source Check and Wording Revision: 2026-12-25

- Every sentence was compared with the VRI text. The passages were already in
  full.
- `Sappurisa` is `good person`, and the passages on the ordinary person and the
  noble disciple have the shared wording.
- `Mixed feeling` is gone from the line on knowledge and no knowledge.
- `Pahātabba` is `should be given up`. `Nirujjhati` is `ceases`, and the noun
  `nirodha` stays `quenching`.
- The greeting, the leave-taking, and the Buddha's reply have the shared
  wording.

## Readability Review

- Standard: `plain-english-v1`
- Status: `provisional`
- Review: sharpened the opening definition sequence, the same/separate
  question, and the closing report; preserved `Ayye`, all governed headwords,
  conditioner order, underlying-tendency exceptions, and counterpart ladder.
- Source check, 2026-12-25: complete; every sentence was compared with the VRI
  text, and the changes are listed in the section dated that day. This is not a
  source-fidelity sign-off, which is still pending.
- Automated governance review: complete; the full repository verification suite
  passed on 2026-12-25.
- Human read-aloud usability review: pending.
- Newcomer comprehension review: pending.
- Governed wording retained: `attainment of cessation of recognition and
  feeling` remains unchanged as a controlled compound shared with MN 43.
