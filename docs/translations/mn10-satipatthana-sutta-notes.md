# MN 10 Translation Notes

This document is the companion rationale for
[MN 10: Satipaṭṭhāna Sutta](mn10-satipatthana-sutta.md). The main translation
is the primary study surface; this file records debated translation choices,
source-audit calls, and edition notes that govern it.

## Source Base

- First draft made from: the Pali text of MN 10 as segmented in SuttaCentral's
  Bilara data.
- Source check, 2026-12-25: the Pali text of MN 10 in the Chaṭṭha Saṅgāyana
  edition (VRI, Majjhimanikāya, Mūlapaṇṇāsapāḷi), read through
  `scripts/vri_source.py`. 3,796 Pali words.
- Control surface: the repository's current term policy, especially
  `satipaṭṭhāna`, `sati`, `sampajañña`, `kāya`, `vedanā`, `citta`, `dhamma`,
  `ajjhatta`, `bahiddha`, `nīvaraṇa`, `bojjhaṅga`, `ariyasacca`, `upādāna`,
  and `nibbāna`.
- Working method: the direct-path opening, the branch-defining qualifier line,
  and the repeated refrains are governed together so the discourse reads as one
  practical training system rather than as a pile of meditation fragments.

## Governing Decisions

- `Satipaṭṭhāna` is rendered `establishment of remembering`.
- `sati` remains `remembering`.
- `sampajañña` remains `clear knowing`.
- `vedanā` remains `feeling`, and the third kind is `feeling that is neither
  unpleasant nor pleasant`, as the Pali says.
- `citta` remains `heart`.
- `dhamma` is `thing` in `dhammānupassanā`: `observing things among things`.
- The five `nīvaraṇa` members are five kinds of thinking: wishful, angry,
  depressive, anxious, and doubtful.
- The opening `ekāyano ayaṁ ... maggo` line is governed here as `direct path`,
  not as an uncontrolled `the only way` slogan.
- The MN 10 opening line and the repeated practical qualifier line are now
  explicit phrase records in `terms/` rather than document-only choices.

## Re-audit Calls

- `so satova assasati satova passasati` is aligned with the current MN 118
  handling: `They breathe in remembering the Dhamma; they breathe out
  remembering the Dhamma.` That shared breathing-side line now has its own
  governed phrase record, so MN 10 and MN 118 can stay synchronized by live
  policy rather than by document-local memory.
- `ātāpī sampajāno satimā, vineyya loke abhijjhādomanassaṁ` is rendered
  `ardent, with clear knowing, with remembering, and with coveting and distress
  about the world put aside.` The line keeps `sati` and `sampajañña`
  distinct and does not slide back into mindfulness-jargon.
- The internal / external refrain is kept source-facing as `internal`,
  `external`, and `both internal and external`, not re-explained as subjective
  versus objective or as self versus other.
- `'Atthi kāyo'ti ... anissito ca viharati, na ca kiñci loke upādiyati` is
  handled as a practical anchor: `'There is body,' just enough for knowing and
  for remembering ... do not grasp at anything in the world.` It is not treated
  as a metaphysical existence statement.
- The citta-state list now uses `contracted / scattered`, `expanded /
  unexpanded`, `surpassable / unsurpassable`, `collected / uncollected`, and
  `released / unreleased`. Those choices fit the current house voice, but they
  are still more translation-local than the stronger cluster-governed families.
- `dhammesu dhammānupassī viharati` is `they remain observing things among
  things`, in line with the current `dhamma` record.
- `upādāna` force in the refrain ending is carried through as `do not grasp at
  anything in the world`, not generic non-attachment rhetoric.

## Practice Clarifications

- This edition does not treat MN 10 as a discourse about bare attention,
  passive noting, or technique collection.
- It is handled as a structured training in remembering and clear knowing across
  body, feeling, heart, and things.
- The body branch is not isolated from MN 118. The breathing subsection is
  translated so the family relation remains visible.
- The branch on things is not reduced to doctrinal study. The discourse keeps
  the hindrances, grasped-at heaps, sense fields, awakening factors, and noble
  truths inside active observation and discernment.
- The closing fruit formula is kept plain and practical rather than inflated
  into attainment rhetoric.

## Editorial Presentation

- The main translation file uses section headings so the discourse can function
  as a study text.
- Those headings are editorial aids, not claims that such headings stand in
  the root text itself.
- Every refrain is laid out in full each time it occurs, also where the printed
  Pali shortens it with `…pe…`.
- The nine charnel-ground reflections stand one by one, as in the Pali.

## Next Refinement Areas

- The MN 10 / MN 118 practice-text surface is now covered by a dedicated
  report. Extend that surface further if more refrain families become
  governance-critical across additional texts.
- The citta-state adjectives in the mind section would benefit from fuller
  upstream term support if more translations begin to depend on them.
- If later translations lean more heavily on the dhammānupassanā list-families,
  it may be worth adding dedicated phrase records for the five hindrances,
  six fields, and awakening-factor subsection templates rather than leaving
  those patterns translation-local.

## Wording Revision: 2026-11-08

- By explicit editorial decision, this translation follows Dhammarato's
  teaching usage, recorded in the
  [talk transcripts profile](../dhammarato-talk-transcripts-profile.md).
- `samādhi` and its compounds now use `unification of mind`, or the compact
  `unification` inside compounds (for example `right unification of mind`,
  `born of unification`), in place of `composure`.
- The participle `samāhita` and the verb `samādahati` follow it: `unified`
  and `unifying` in place of `composed` and `composing`.
- `nīvaraṇa` and the collective `five hindrances` now use `hindrance` in
  place of `distraction`.
- The five named members now use Dhammarato's names: `sensual desire`,
  `ill will`, `sloth and torpor`, `restlessness and worry`, and `doubt`, in
  place of the earlier distraction-family names.

## Edition Status

- This companion now supports the first stable study edition of the repo's
  MN 10 translation surface.
- Future revisions should be driven by source-audit gains, term-policy
  expansion, or real readability improvements, not routine word swapping.

## Wording Revision: 2026-12-20

- These changes apply the [December 2026 house term decisions](../house-term-decisions-2026-12.md).
- `samādhi` is `collectedness` (`right collectedness`, `born of collectedness`, `the collectedness awakening factor`), and `samāhita` is `collected`, in place of `unification of mind` and `unified`. The earlier wording notes above record the previous choice.
- `pīti` as a noun is `joy` (`joy and satisfaction born of seclusion`, `the joy awakening factor`, `the fading of joy`) in place of `rejoicing`; the verb stays `rejoice`. `sukha` in practice passages is `satisfaction`, replacing `ease` and `happiness` where they had crept in.
- `kāyasaṅkhāra`, `vacīsaṅkhāra`, and `cittasaṅkhāra` now read `what puts the body together`, `what puts speech together`, and `what puts the heart together`, in place of `body conditioner`, `verbal conditioner`, and `mind conditioner`. `padhānasaṅkhārā` in SN 51.13 now reads `the exertions that put it together`, and the DN 16 heading for `āyusaṅkhāra` now matches the body text, `force of vitality`. Earlier notes above keep the older wording as history.
- The five hindrances are now named as five kinds of thinking inside the hindrance lists: `kāmacchanda` is `wishful thinking` (the first list in a text gives the full phrase, `thinking about how you want things to be different from how they are right now`), `byāpāda` is `angry thinking`, `thīna-middha` is `depressive thinking`, `uddhacca-kukkucca` is `anxious thinking`, and `vicikicchā` is `doubtful thinking`. Stand-alone `ill will` and `doubt` outside the lists stay. Earlier notes above keep the older wording as history.
- `paṭipadā` now reads `method of practice` everywhere, in place of `path of practice`, `way of practice`, `way leading to`, and `practice leading to`. It is what you do again and again, as often as you remember, once you see the first three noble truths. Where `nirodha` read `cessation` in the four-truths lines, it now reads `quenching`. Earlier notes above keep the older wording as history.
`satipaṭṭhāna` now reads `establishment of remembering` (plural `establishments of remembering`) in place of `establishment of sati`. The Pali name stays in sutta titles. This follows the December 2026 house term decisions (docs/house-term-decisions-2026-12.md) and replaces the earlier wording recorded above where they conflict.
`saḷāyatana` now reads `six sense gates` in place of `six fields of experience` or `six sense fields`; the internal bases are the eye gate, ear gate, and so on. The outer side keeps `external sense fields`, and `sense doors` stays. This follows the December 2026 house term decisions (docs/house-term-decisions-2026-12.md) and replaces the earlier wording recorded above where they conflict.
Lower-case `dhamma` now reads `thing` and `dhammas` and `phenomena` read `things` ("All things are not-self", "observing things among things"); `Dhamma` with a capital (reality, the teaching, the Dhamma eye, a Dhamma exposition, the refuge) stays. This follows the December 2026 house term decisions (docs/house-term-decisions-2026-12.md) and replaces the earlier wording recorded above where they conflict.
Word slips fixed under the December 2026 house term decisions (docs/house-term-decisions-2026-12.md): `kusala` and `akusala` read `wholesome` and `unwholesome` in place of `skillful` and `unskillful`; `saddhā` reads `confidence` in place of `faith`; `moha` reads `delusion` in place of `confusion`; `ottappa` reads `moral caution` in place of `concern`; `kamma` reads `action` in place of `kamma` or `deed`; `appamāda` and `pamāda` read `heedful` and `heedless` in place of `diligent` and `negligent`; and `anariya` reads `not noble` in place of `ignoble`.

## Source Check and Wording Revision: 2026-12-25

- Every sentence was compared with the Chaṭṭha Saṅgāyana text. The earlier
  version gave the four noble truths in four lines, used bracketed cues in place
  of six refrains, and had one refrain for all nine charnel-ground reflections.
  It now says everything the Pali says.
- The four noble truths are explained in full, as the VRI text of this discourse
  does: birth to despair defined one by one, the five things that are not gained
  by wishing, the sixty places in the world where ignorant wanting arises and
  settles and where it is given up and ceases, and each factor of the path. The
  definitions share the wording of MN 141.
- The full refrain closes every section. Bracketed cues such as `[The same body
  refrain follows here]` are gone, and the line `This too, bhikkhus, is how a
  bhikkhu remains observing the body in relation to the body` is back wherever
  the Pali has it.
- The nine charnel-ground reflections stand one by one, each with its own
  reflection and refrain. They had been one list. The herons, tigers, and
  leopards are back among the animals, and the thirteen scattered bones are
  named.
- `apagatamaṃsalohitaṃ` is `without flesh and blood`. It had been `bloodless`.
- The second list of the parts of the body, the six pairs of sense gates and
  sense fields, the seven awakening factors, and the times from seven years down
  to seven days are written out. The Pali shortens some of these with `…pe…`.
- Each act of clear knowing and each act of discerning has its own sentence,
  because the Pali repeats the verb each time.
- The grains are `hill rice, rice in the husk, mung beans, black gram, sesame
  seeds, and husked rice`. `Māsa` had been `peas`, and `vīhi` and `taṇḍula` had
  both been rice grains.
- `Iti rūpaṃ, iti rūpassa samudayo` is `Such is form. Such is the arising of
  form`, the wording of AN 4.41 and MN 122.
- In the four truths, `samudaya` is `origin`, its governed rendering. It had
  been `arising`.
- `Iti` before the refrain is `In this way`. It had been `Then`, which made the
  refrain sound like a later step.
- `Diṭṭheva dhamme` is `in this very life`, and `sati vā upādisese anāgāmitā` is
  `if there is a remainder, the state of a non-returner`.
- `Bhikkhus` is back wherever the Buddha says it.
- `Loke piyarūpaṃ sātarūpaṃ` is new here: `delightful and pleasant in the
  world`. `Piyarūpa` is already `delightful` in SN 47.6 and AN 6.63.
- The closing lines of the sections (`The section on breathing is finished`) and
  of the discourse are translated. The VRI text calls the discourse the
  Mahāsatipaṭṭhāna Sutta. The summary verse for the chapter is not translated.

## Readability Review

- Standard: `plain-english-v1`
- Status: `provisional`
- Review result: the four establishments, the internal and external contrasts,
  and the full refrains keep the spoken rhythm of the Pali; every question is
  answered before the next one is asked, and headings mark each section, so a
  reader can go straight to one practice.
- Governed wording left unchanged: `remembering the Dhamma` in the breathing
  formula and `observing things among things` remain shared policy choices, even
  where a newcomer may initially find them unfamiliar.
- Source check, 2026-12-25: complete; every sentence was compared with the VRI
  text, and the changes are listed in the section dated that day. This is not a
  source-fidelity sign-off, which is still pending.
- Automated governance review: complete; the full repository verification suite
  passed on 2026-12-25.
- Human read-aloud usability review: pending.
- Newcomer comprehension review: pending.

This surface remains provisional until the human reviews are recorded.
