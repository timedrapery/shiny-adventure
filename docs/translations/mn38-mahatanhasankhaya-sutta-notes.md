# MN 38 Translation Notes

This document is the companion rationale for
[MN 38: Mahātaṇhāsaṅkhaya Sutta](mn38-mahatanhasankhaya-sutta.md). The main
translation is the primary study surface; this file records debated translation
choices, source-audit calls, and edition notes that govern it.

## Source Base

- First draft made from: the Pali text of MN 38 as segmented in SuttaCentral's
  Bilara data.
- Source check, 2026-12-25: the Pali text of MN 38 in the Chaṭṭha Saṅgāyana
  edition (VRI, Majjhimanikāya, Mūlapaṇṇāsapāḷi), read through
  `scripts/vri_source.py`. 3,356 Pali words.
- Control surface: the repository's current term policy, especially `viññāṇa`,
  `taṇhā`, `āhāra`, `upādāna`, `nīvaraṇa`, `nandī`, `cetovimutti`,
  `paññāvimutti`, `gandhabba`, `sati`, `sampajañña`, `jhāna`, `pīti`, `sukha`,
  `samādhi`, `paññā`, `āsava`, and the standard dependent-arising chain.
- Working method: the discourse was governed as the repository's control
  surface for the conditioned arising of knowing, the four nutriments as
  doorways into dependent arising, and the structured parallel between the
  ordinary person's response to sense contact (relishing → grasping →
  suffering) and the trained practitioner's response (no relishing → cessation
  of grasping → cessation of suffering).

## Governing Decisions

- `viññāṇa` is rendered `knowing` (house default). The central teaching of
  MN 38 is that knowing arises in dependence on a condition — `paṭiccasamuppannaṁ
  viññāṇaṁ` — and is named by that condition: eye-knowing, ear-knowing, etc.
  Sāti's error is treating knowing as a self-same entity that persists and
  transmigrates; the Buddha's correction is that knowing is always named by
  and conditioned by its object-field pair. `Knowing` rather than
  `consciousness` preserves the active, event-character of the Pali and
  connects to the sense-field family.
- `taṇhā` is rendered `ignorant wanting` (house default). The sutta closes by
  naming Sāti as caught in `mahātaṇhājāla` — a vast net of ignorant wanting.
  The closing formula is rendered: "Bhikkhus, hold this brief statement on
  freedom through the ending of ignorant wanting. But the bhikkhu Sāti is
  caught up in a vast net of ignorant wanting, entangled in a tangle of
  ignorant wanting."
- `āhāra` is rendered `nutriment` (major lexicon entry). The four nutriments
  are: (1) `kabaḷīkāro āhāro oḷāriko vā sukhumo vā` — edible-food nutriment,
  whether coarse or subtle; (2) `phasso` — contact nutriment; (3)
  `manosañcetanā` — mental-intention nutriment; (4) `viññāṇa` — knowing
  nutriment. Each member takes the rendering its own major entry records for
  the four-nutriments framework: `kabalinkara-ahara`, `phassa-ahara`,
  `manosancetana-ahara`, and `vinnana-ahara`. The nutriment teaching is the
  hinge between the Sāti episode and the full dependent-arising exposition:
  each nutriment traces back through the chain to ignorant wanting, and
  ignorant wanting traces back through feeling and contact to ignorance.
- `upādāna` is rendered `grasping` (house default). The
  dependent-arising chain reads: `ignorant wanting is the condition for grasping; grasping is the condition for becoming`. The ordinary
  person's response pattern: `The relishing of feeling — that is grasping`. This rendering captures the self-referential grip — taking the
  feeling as mine, as belonging to me.
- `nīvaraṇa` is rendered `hindrance` (house default). The five are named
  individually: coveting (`abhijjhā`), ill will and malevolence
  (`byāpādapadosa`), dullness and drowsiness (`thinamiddha`), restlessness
  and remorse (`uddhaccakukkucca`), doubt (`vicikicchā`). The
  summary formula: "Having abandoned these five hindrances — corruptions of
  the heart that weaken discernment."
- `nandī` is rendered `relishing` (major lexicon entry). The key pivot in
  the ordinary-course section: "From this, relishing arises. The relishing of
  feeling — that is grasping." And the cessation arc: "As a
  result, the relishing of feeling ceases. With the cessation of
  relishing, grasping ceases."
- `cetovimutti` is rendered `release of mind` (major lexicon entry).
  `paññāvimutti` is rendered `release through discernment` (major lexicon
  entry). The formula appears in both the ordinary-person passage (does not
  understand) and the trained-practitioner passage (truly understands): "that
  release of mind and release through discernment where those arisen bad,
  unwholesome qualities cease without remainder."
- `gandhabba` is rendered `gandhabba` (untranslated; minor lexicon entry).
  The term names the being-seeking-rebirth that must be present — alongside
  mother, father, and the mother's fertile period — for conception to occur.
  No satisfying single English word captures the full sense; keeping the Pali
  avoids importing loaded terms like "spirit" or "soul."
- `manosañcetanā` is rendered `mental volition` (local decision; no separate
  lexicon entry). The compound: `mano` (mental/mind) + `cetanā` (volition,
  intention). As the third nutriment it names the volitional activity of mind
  — deliberate intention — that sustains becoming alongside physical food,
  contact, and knowing.
- `moghapurisa` is rendered `stupid man`, as governed by
  [`terms/minor/moghapurisa.json`](../../terms/minor/moghapurisa.json). The
  Pali literally means "empty/hollow man" — one whose mind is without
  substance or right understanding. This surface previously read `misguided
  man` on the grounds that it carried the reproach without sounding archaic;
  the governed record rejects that reading, because "misguided" assesses the
  direction a man has taken rather than delivering the rebuke the Pali
  delivers. Every occurrence here is the vocative singular addressed to Sāti,
  so all four take the singular `stupid man`.
- The fire simile for conditioned knowing (mn38:8) connects directly to SN
  35.28. In SN 35.28, the six sense fields are burning with the three fires
  of passion, aversion, and delusion. In MN 38, fire is used as the simile
  for conditioned knowing: a fire is reckoned by its fuel, just as knowing is
  reckoned by its condition. The two surfaces are complementary: SN 35.28
  names the quality of burning, MN 38 names the conditioned naming-by-fuel
  structure.
- The `sandiṭṭhika` formula (mn38:25.1-2) is rendered: "this teaching that
  is apparent in the present life, immediately effective, inviting inspection,
  leading inward — to be known for themselves by those with discernment."
  `Sandiṭṭhika` = apparent in the present life (not requiring delay or future
  payoff); `akālika` = immediately effective; `ehipassika` = inviting
  inspection (come-and-see); `opaneyyika` = leading inward; `paccattaṁ
  veditabbo viññūhi` = to be known for themselves by the wise.

## Existing Control Records Reused

All governing terms for MN 38 are covered by existing lexicon records:

- `viññāṇa` → `knowing` (major)
- `taṇhā` → `ignorant wanting` (major)
- `āhāra` → `nutriment` (major)
- `upādāna` → `grasping` (major)
- `nīvaraṇa` → `hindrance` (major)
- `nandī` → `relishing` (major)
- `abhijjhā` → `coveting` (minor)
- `byāpāda` → `ill will` (major)
- `vicikicchā` → `doubt` (major)
- `cetovimutti` → `release of mind` (major)
- `paññāvimutti` → `release through discernment` (major)
- `gandhabba` → `gandhabba` (minor, untranslated)
- `vedanā` → `feeling` (major)
- `phassa` → `contact` (major)
- `saḷāyatana` → `six sense fields` (major)
- `nāmarūpa` → `name-and-form` (major)
- `saṅkhārā` → `putting things together` (major)
- `avijjā` → `ignorance` (major)
- `bhava` → `becoming` (major)
- `jāti` → `birth` (major)
- `pīti` → `rejoicing` (major)
- `sukha` → `satisfaction` (major)
- `sati` → `remembering` (major)
- `sampajañña` → `clear knowing` (major)
- `samādhi` → `unification of mind` (major)
- `jhāna` → `mental theme` (major)
- `paññā` → `discernment` (major)
- `āsava` → `outflow` (major)
- `citta` → `heart` (major)
- `sīla` → `conduct` (major)
- `indriya` → `faculty` (major)

## Re-audit Calls

- `thinamiddha` (dullness and drowsiness) and `uddhaccakukkucca` (restlessness
  and remorse) have no standalone lexicon entries. They are rendered with the
  established conventional English equivalents used throughout the repository's
  other surfaces. Future revisions should create minor entries if the hindrance
  cluster develops a full governed record.
- Resolved: `moghapurisa` is no longer a local rendering. It now has a minor
  entry, [`terms/minor/moghapurisa.json`](../../terms/minor/moghapurisa.json),
  which governs MN 22, MN 38, and MN 63 together and renders the word `stupid
  man` in the singular. The count recorded here was also wrong: the Buddha
  uses the vocative four times in direct address to Sāti (mn38:5.12, 5.13,
  5.14, and 6.8), not twice, and speaks of him once more in the genitive
  (`tassa moghapurisassa`, mn38:7.9), where this translation names Sāti
  instead of carrying the epithet.
- The `imasmiṁ sati idaṁ hoti / imassuppādā idaṁ uppajjati` formula (mn38:19.3)
  is rendered "When this exists, this comes to be; from the arising of this,
  this arises." Similarly, `imasmiṁ asati idaṁ na hoti / imassa nirodhā idaṁ
  nirujjhati` (mn38:22.3) is rendered "When this does not exist, this does not
  come to be; from the cessation of this, this ceases." These are the
  fundamental conditional-arising and conditional-cessation formulas. They
  appear here for the first time in the repository's surfaces and should be
  treated as governing renderings for these formulas in future surfaces.
- The ordinary-person section (mn38:30) and the trained-practitioner section
  (mn38:40) use parallel language with opposite outcomes. The key pair:
  `anupaṭṭhitakāyasati ca viharati parittacetaso` (unestablished remembering,
  diminished heart) versus `upaṭṭhitakāyasati ca viharati appamāṇacetaso`
  (established remembering, boundless heart). `Parittaceta` = diminished /
  limited heart; `appamāṇaceta` = boundless / immeasurable heart.
- The `anurodhavirodha` pair (favoring and opposing; mn38:30.3, mn38:40.3) is
  rendered `favoring and opposing`. `Anurodha` = going with, favoring what
  arises; `virodha` = opposing, resisting what arises. Together they name
  the two reactive poles — desire and aversion — that characterize the ordinary
  person's relationship to feeling.
- The jhāna formulas in mn38:39.2-5 are abbreviated in the Bilara
  (`…pe…` for the second, third, and fourth mental themes). These are expanded
  in full in the translation, using the house wording for the four mental
  themes (ruling of 2026-12-16; see `docs/open-items.md`).
- The five senses of the ordinary person (mn38:30.7-10) and trained
  practitioner (mn38:41.1-4) are abbreviated in the Bilara as `…pe…` for
  ear through body. These are preserved as abbreviated sequences in the
  translation, with the mind-sense given in full (mn38:30.11-16 and
  mn38:41.5-10), following the Bilara's own structural pattern.
- The fourfold source question at mn38:16 is governed by
  `kim-nidana-kim-samudaya-kim-jatika-kim-pabhava-formula`, promoted to a
  formula record on 2026-08-21. This surface previously re-solved it locally,
  rendering the question as `what is the origin, arising, birth, and source
  of`, answering it with `have ignorant wanting as their source`, and then
  compressing the remaining seven links into a prose chain
  (`And feeling — from contact`). The Pali of mn38:15.1-16.16 is
  word-for-word identical to sn12.11:1.3-2.16, so the repository held one
  passage in two renderings. The passage now follows the governed formula and
  reads as SN 12.11 reads. The compression was also inconsistent with this
  file's own recorded policy of preserving repetition for study readability;
  the Pali here carries no `…pe…` at all, so nothing was being expanded --
  the translation was abbreviating a text that is already written out in full.
- Two wordings in that block remain local to this surface because no record
  governs them: `oḷāriko vā sukhumo vā` as `coarse or subtle` where SN 12.11
  has `coarse or fine`, and `bhūtānaṁ vā sattānaṁ ṭhitiyā sambhavesīnaṁ vā
  anuggahāya` as `sustain beings that have come to be and support those
  seeking to come to be` where SN 12.11 has `keep beings going once they have
  come to be, and that support those looking to come to be`. Both are the same
  Pali rendered two ways and should be settled when `oḷārika`, `sukhuma`, and
  `sambhavesī` are governed.
- `saḷāyatana` stays `six sense fields` throughout this surface, including in
  the fourfold block, rather than moving to the headword default `six fields of
  experience`. That is a recorded controlled alternate carried consistently by
  this surface, not drift, so the formula pass left it alone.

## Editorial Presentation

- The main translation is divided into ten sections: `The Setting`, `Sāti's
  Wrong View`, `Knowing Named by Its Condition`, `What Has Come to Be`, `The
  Four Nutriments`, `The Arising Chain`, `The Cessation Chain`, `Known and Seen
  for Yourselves`, `How a Being Is Conceived`, `The Ordinary Course`, `The
  Arising of the Tathāgata`, `Going Forth and the Training`, `Guarding the Faculties
  and Clear Knowing`, `Abandoning the Hindrances and Entering the Mental
  Themes`, and `Freedom Through the Ending of Craving`.
- The arising-chain and cessation-chain Q&A sections (mn38:18 and mn38:21)
  are expanded in full — all eleven links confirmed individually. The Bilara
  collapses these to `…pe…` except the first and last link, but the
  repository's policy of preserving repetition for study readability applies.
  The full Q&A makes audible the Buddha's method: he confirms each link with
  the bhikkhus rather than simply asserting it.
- The "What Has Come to Be" dialogue (mn38:9-13) is preserved in its full
  three-round structure: is it so? / doubt when uncertain / doubt given up
  when seen with right discernment / free of doubt / well seen. This
  epistemological ladder — from uncertainty to doubt-free clear seeing — is
  pedagogically central and is not abbreviated.

## Wording Revision: 2026-11-08

- By explicit editorial decision, this translation follows Dhammarato's
  teaching usage, recorded in the
  [talk transcripts profile](../dhammarato-talk-transcripts-profile.md).
- `samādhi` and its compounds now use `unification of mind`, or the compact
  `unification` inside compounds (for example `right unification of mind`,
  `born of unification`), in place of `composure`.
- `cetaso ekodibhāva` and related `ekodi` wording now use `singleness` or
  `single`, so it stays distinct from `unification`.
- `nīvaraṇa` and the collective `five hindrances` now use `hindrance` in
  place of `distraction`.
- The five named members now use Dhammarato's names: `sensual desire`,
  `ill will`, `sloth and torpor`, `restlessness and worry`, and `doubt`, in
  place of the earlier distraction-family names.

## Edition Status

- This companion supports the first stable study edition of the repo's
  MN 38 translation surface.
- Future revisions should focus on `thinamiddha` and `uddhaccakukkucca` if
  those terms gain lexicon entries within the hindrance cluster; on
  `manosañcetanā` if a `cetanā` (volition) major entry is added; and on the
  `imasmiṁ sati` / `imasmiṁ asati` formulas if a formula record is created
  for the fundamental conditional-arising expression.

## Wording Revision: 2026-12-20

- These changes apply the [December 2026 house term decisions](../house-term-decisions-2026-12.md).
- `samādhi` is `collectedness` (`right collectedness`, `born of collectedness`, `the collectedness awakening factor`), and `samāhita` is `collected`, in place of `unification of mind` and `unified`. The earlier wording notes above record the previous choice.
- `pīti` as a noun is `joy` (`joy and satisfaction born of seclusion`, `the joy awakening factor`, `the fading of joy`) in place of `rejoicing`; the verb stays `rejoice`. `sukha` in practice passages is `satisfaction`, replacing `ease` and `happiness` where they had crept in.
- `cetovimutti` now reads `release of heart` everywhere, in place of `release of mind` and `liberation of mind`; `vimutta` / `vimuccati` read `released`, in place of `freed`, `freedom`, or `liberation`; `cetaso ekodibhāva` now reads `singleness of heart`; and `citta` leaks that read `mind` now read `heart`. Earlier notes above keep the older wording as history.
- The five hindrances are now named as five kinds of thinking inside the hindrance lists: `kāmacchanda` is `wishful thinking` (the first list in a text gives the full phrase, `thinking about how you want things to be different from how they are right now`), `byāpāda` is `angry thinking`, `thīna-middha` is `depressive thinking`, `uddhacca-kukkucca` is `anxious thinking`, and `vicikicchā` is `doubtful thinking`. Stand-alone `ill will` and `doubt` outside the lists stay. Earlier notes above keep the older wording as history.
- `sīla` now reads `habits` where it fits best, often `good habits` where the text praises it, with `conduct` kept where it reads better. How you conduct yourself is often your habit. `adhisīla` is `higher habits` and `adhicitta` is `higher heart`. Other words rendered `conduct` (`caraṇa`, `samācāra`, `duccarita`) are unchanged. Earlier notes above keep the older wording as history.
- `brahmacariya` now reads `holy life`, in place of `spiritual life`: what is more holy than to see dissatisfaction and bring it to an end? `Celibate life` stays where the Pali means abstaining from sex. Earlier notes above keep the older wording as history.
- `anukampā` now reads `care` / `caring`, in place of `compassion`, `compassionate`, and `sympathy`; `muditā` now reads `gladness for others`, so plain `gladness` stays for `pāmojja` and `somanassa`. Earlier notes above keep the older wording as history.
`saḷāyatana` now reads `six sense gates` in place of `six fields of experience` or `six sense fields`; the internal bases are the eye gate, ear gate, and so on. The outer side keeps `external sense fields`, and `sense doors` stays. This follows the December 2026 house term decisions (docs/house-term-decisions-2026-12.md) and replaces the earlier wording recorded above where they conflict.
Lower-case `dhamma` now reads `thing` and `dhammas` and `phenomena` read `things` ("All things are not-self", "observing things among things"); `Dhamma` with a capital (reality, the teaching, the Dhamma eye, a Dhamma exposition, the refuge) stays. This follows the December 2026 house term decisions (docs/house-term-decisions-2026-12.md) and replaces the earlier wording recorded above where they conflict.
Word slips fixed under the December 2026 house term decisions (docs/house-term-decisions-2026-12.md): `dukkha` reads `dissatisfaction` (adjective `dissatisfying`) where `suffering`, `unsatisfactory`, or `dissatisfactory` had slipped in; `anicca` reads `impermanent` in place of `inconstant`; `nirodha` reads `quenching` in place of `cessation`; and `parinibbāyī` reads `fully cooled` in place of `extinguished`.
Word slips fixed under the December 2026 house term decisions (docs/house-term-decisions-2026-12.md): `viññāṇa` reads `knowing` where `consciousness` had slipped in (`base of infinite knowing`); `saññā` reads `recognition` in place of `perceiving`, `awareness`, or `conscious`; `bhava` reads `becoming` in place of `existence`; and `taṇhā` reads `ignorant wanting` where bare `wanting` had slipped in.

## Source Check and Wording Revision: 2026-12-25

- Every sentence was compared with the Chaṭṭha Saṅgāyana text. Everything the
  Pali says is now said in full, also where the printed Pali has `…pe…`.
- The story of Sāti is told in full. The bhikkhus hear about the view, ask him,
  press him, and then tell the Buddha everything that was said. The earlier
  version shortened their report.
- The questions about what has come to be, about dependent arising, and about
  the past, the future, and the present are each asked in full.
- The gradual training is given in full, in the same words as MN 27 and MN 39.
  The passages on the six sense gates before and after it are given for all six.
- `Pāpaka diṭṭhigata` is `harmful view`. It had been `pernicious view`. `Apuñña`
  is `harm`. It had been `demerit`.
- `Mano` is `mind`, and `dhammā` in the sixth pair is `things`. They had been
  `thinking mind` and `ideas`.
- `Āvuso` is `friend`. It had been `reverend`.
- `Nirodha` is `quenching`, and the chain now has the shared wording `When birth
  quenches, aging and dying … quench`.
- `Kāmaguṇa` is `strand of sensuality`. `Taṇhāsaṅkhaya` is `the wearing away of
  ignorant wanting`. It had been `ending`.
- `Attānañca khaṇasi` is `dig yourself up`, which keeps the image in the Pali.
- The dated notes above give wordings from before this change, for example
  `release of mind`. The wordings here replace them.

## Stock Wording: 2026-12-25

- One wording was chosen for each stock phrase and used in every text. Where an
  earlier decision in this file quotes a wording that is listed here as changed,
  this section replaces it.
- `what is it produced from?` is now `what produces it?`.
- `what are they produced from?` is now `what produces them?`.
- Stock sentences that other texts share now have the same words here, such as
  the greeting, the leave-taking, and the sentences on realization.

## Readability Review

- Standard: `plain-english-v1`
- Status: `provisional`
- Review: clarified Sāti's repeated claim and the householder's going-forth
  sequence; preserved the conditioned-knowing and fire teaching, the nutriment
  dialogue, both full conditional chains, and the six-door parallel.
- Source check, 2026-12-25: complete; every sentence was compared with the VRI
  text, and the changes are listed in the section dated that day. This is not a
  source-fidelity sign-off, which is still pending.
- Automated governance review: complete; the full repository verification suite
  passed on 2026-12-25.
- Human read-aloud usability review: pending.
- Newcomer comprehension review: pending.
- Sāti's mistaken claim now names its referent directly: `this same
  consciousness speaks and knows`. `Cognizes an idea` remains unchanged because its stock-formula
  distinction requires source-level review. `Having been what, what did we
  become?` became `After being what, what did we become?` in the 2026-11-09
  sentence pass.
