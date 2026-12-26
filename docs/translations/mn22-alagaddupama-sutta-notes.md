# MN 22 Translation Notes

This document is the companion rationale for
[MN 22: Alagaddūpama Sutta](mn22-alagaddupama-sutta.md). The main translation
is the primary study surface; this file records debated translation choices,
source-audit calls, and edition notes that govern it.

## Source Base

- First draft made from: the Pali text of MN 22 as segmented in SuttaCentral's
  Bilara data.
- Source check, 2026-12-25: the Pali text of MN 22 in the Chaṭṭha Saṅgāyana
  edition (VRI, Majjhimanikāya, Mūlapaṇṇāsapāḷi), read through
  `scripts/vri_source.py`. 3,142 Pali words.
- Control surface: the repository's current term policy, especially `viññāṇa`,
  `vedanā`, `saññā`, `saṅkhārā`, `nibbidā`, `virāga`, `vimutti`, `āsava`,
  `avijjā`, `taṇhā`, `saṁyojana`, `asmimāna`, `upadhi`, `paññā`.
- Working method: the discourse was governed as the repository's control
  surface for: (1) the wrong-grasp / right-grasp distinction via the cobra
  simile; (2) the raft simile — the teaching is for crossing, not for holding;
  (3) the `netaṁ mama, nesohamasmi, na meso attā` refrain across the five
  heaps; and (4) the five liberation epithets.

## Governing Decisions

- The `netaṁ mama, nesohamasmi, na meso attā` refrain is rendered "not mine,
  I am not this, this is not my self." The three-part formula:
  `netaṁ mama` = not mine; `nesohamasmi` = I am not this (literally "not-he-I-am");
  `na meso attā` = this is not my self (literally "not this my self"). The
  positive form: `etaṁ mama, esohamasmi, eso me attā` = "this is mine, I am
  this, this is my self." The triple is used throughout the six-grounds section
  and the full-sweep section. This is the central doctrinal formula of MN 22
  and should be treated as a governing rendering for all future surfaces where
  the formula appears.
- `alagadda` is rendered `cobra` (Sujato: "cobra"). The sutta title
  `Alagaddūpama` = "cobra simile." The Pali `alagadda` names a venomous snake
  — the rendering "cobra" is conventional and clear.
- `duggahita` / `suggahita` are rendered `wrongly grasped` / `correctly
  grasped`. These two terms are the axis of the sutta's central teaching: the
  same teaching can be grasped in a way that causes harm (wrongly) or in a way
  that produces welfare (correctly). The cobra simile makes the contrast
  concrete: grasping a cobra by the coil causes a fatal bite; pinning it and
  grasping it by the neck is safe.
- `kullūpama` is rendered "the Dhamma as like a raft." `Kulla` = raft;
  `upama` = simile. The full formula: `Kullūpamaṁ vo, bhikkhave, dhammaṁ
  desessāmi nittharaṇatthāya, no gahaṇatthāya` = "I will teach you the Dhamma as like a raft, for crossing over, not for holding on." This is
  the source sutta for the raft simile referenced in MN 38. The rendering
  "for crossing over, not for holding on" is used here and should be used
  consistently in any future surface referencing this simile.
  Determination: the raft simile does not get its own formula record. Unlike
  the ten undeclared points or the seven-term formula, it is a single
  narrative image rather than a recurring formulaic line restated across
  many surfaces, so it does not fit the formula-record pattern the way those
  do. This note, plus the fixed rendering above, is the intended cross-link
  for MN 22 and MN 38.
- `antarāyika dhamma` is rendered "obstructing quality." `Antarāyika` =
  making an obstruction, causing an obstacle. Ariṭṭha's wrong view is that the
  qualities the Buddha describes as obstructing do not actually obstruct
  when one engages in them. The rendering "obstructing quality" preserves the
  Pali's directness without importing "hindrance" (which is reserved for
  `nīvaraṇa`).
- `diṭṭhiṭṭhāna` is rendered "ground for views." The sutta names six grounds:
  the five heaps (individually) + whatever is seen, heard, sensed, known,
  reached, sought, and explored by the heart + the eternalist view. On
  each of these grounds, the untrained person makes the "mine / I am / my self"
  claim. Resolved: `diṭṭhiṭṭhāna` now has a minor entry,
  `terms/minor/ditthitthana.json`.
- `paritassati / paritassanā` are rendered "is anxious / anxiety." The
  dialogue in mn22:18-21 explores four combinations of presence / absence of
  this anxiety with respect to external things and internal self-view.
  Resolved: `paritassanā` now has a minor entry, `terms/minor/paritassana.json`.
- `svākkhāta` = "well explained." The closing formula `Evaṁ svākkhāto mayā
  dhammo uttāno vivaṭo pakāsito chinnapilotiko` is rendered "The teaching thus
  well explained by me is open, laid bare, illuminated, and without patchwork."
  `Uttāna` = open/on the surface; `vivaṭa` = laid bare/uncovered; `pakāsita` =
  illuminated/made clear; `chinnapilotika` = literally "cut-patch-cloth" — the
  teaching is not a patched garment full of hidden joins. "Without patchwork"
  captures this metaphor.
- The five liberation epithets (mn22:30-35) are rendered:
  1. `ukkhittapaligha` = "one who has lifted the crossbar" — `paligha`
     (crossbar/bolt) = ignorance; when ignorance is abandoned, the crossbar is
     lifted.
  2. `saṅkiṇṇaparikkha` = "one who has filled in the moat" — `parikkha`
     (moat/ditch) = transmigration through births in future becoming.
  3. `abbūḷhesika` = "one who has pulled up the stake" — `esika` (post/stake)
     = ignorant wanting; when ignorant wanting is abandoned, the stake that
     holds the being to existence is pulled up.
  4. `niraggaḷa` = "one who is unlatched" — `aggaḷa` (bolt/latch) = five
     lower fetters; when these are abandoned, the door can no longer be
     latched shut.
  5. `ariyo pannaddhaja pannabhāra visaṁyutta` = "a noble one with banner
     lowered, burden dropped, and fully detached" — `panndhaja` = banner
     lowered (no longer fighting); `pannabhāra` = burden dropped; `visaṁyutta`
     = fully detached. The root condition: the conceit 'I am' (`asmimāna`).
- The five levels of practitioners in the closing section (mn22:42-47) are
  rendered using established house terms:
  - `arahanto khīṇāsavā` = "arahants with outflows exhausted"
  - `pañcorambhāgiyāni saṁyojanāni pahīnāni` → five lower fetters abandoned;
    `opapātikā` = spontaneously reborn (non-returners in the pure abodes)
  - `tīṇi saṁyojanāni pahīnāni, rāgadosamohā tanubhūtā` → three fetters
    abandoned, passion/aversion/delusion weakened: once-returners
    (`sakadāgāmino`)
  - `tīṇi saṁyojanāni pahīnāni` → three fetters abandoned: stream-enterers
    (`sotāpannā`)
  - `dhammānusārino saddhānusārino` = "followers of the teaching and followers
    of confidence" → heading for awakening
  - `saddhāmattaṁ pemamattaṁ` = "a measure of confidence and affection" →
    heading for the higher realms
- `mn22:36.1-4`: "Even in this very life, bhikkhus, the Tathāgata is not to
  be traced" (`ananuvijja`). This is the key counter to the annihilationism
  charge that follows: the Tathāgata does not teach the destruction of an
  existing being, because even now the Tathāgata is not traceable as a fixed
  entity. This passage directly supports the not-self teaching that precedes
  it.
- `moghapurisa` is rendered `stupid man` in the singular and `stupid persons`
  in the plural, as governed by
  [`terms/minor/moghapurisa.json`](../../terms/minor/moghapurisa.json). This
  surface previously read `misguided man` and `misguided persons`. The number
  follows the Pali. The singular occurrences in the rebuke to Ariṭṭha are the
  vocative at mn22:6.1, 6.2, 6.14, 6.15, and 7.8 and the genitive `tassa
  moghapurisassa` at mn22:8.15; the four this translation carries into English
  read `stupid man`. The water-snake simile's nominative plural `moghapurisā`
  (mn22:10.1 and 10.17) reads `stupid persons`, since there the word describes
  a class rather than addressing one bhikkhu. Two singular occurrences are not
  carried: mn22:6.15 reads "That will be for your long-lasting harm and
  suffering" without the epithet, and at mn22:8.15 the translation names
  Ariṭṭha instead. Restoring those two would be a separate decision about how
  closely to track the Pali's repetition, not a question about the gloss.

## Existing Control Records Reused

- `viññāṇa` → `knowing` (major)
- `vedanā` → `feeling` (major)
- `saññā` → `recognition` (major, via heap and perception-family records)
- `saṅkhārā` → `what is put together` (major; note: in the heap context the
  standard rendering is "what is put together" not "putting things together")
- `nibbidā` → `disenchantment` (major)
- `virāga` → `fading` (major)
- `vimutti` → `release` (major)
- `āsava` → `outflow` (major)
- `avijjā` → `ignorance` (major)
- `taṇhā` → `ignorant wanting` (major)
- `saṁyojana` → `fetter` (major)
- `asmimāna` → `conceit 'I am'` (major)
- `upadhi` → `support` (major)
- `paññā` → `discernment` (major)
- `upasama` → `calming` (minor)
- Standard liberation formula: "Birth is worn away, the spiritual life has
  been lived, what had to be done has been done, there is no more of this
  state of being." This follows the governed formula record.

## Re-audit Calls

- Resolved: the `netaṁ mama, nesohamasmi, na meso attā` refrain now has a
  formula record, `terms/minor/netam-mama-nesohamasmi-na-me-so-atta.json`.
- Resolved: `diṭṭhiṭṭhāna` (ground for views) now has a minor entry,
  `terms/minor/ditthitthana.json`.
- Resolved: `opapātika` (spontaneously reborn) now has a minor entry,
  `terms/minor/opapatika.json`.
- `abbūḷhesika` (stake pulled up = craving abandoned) — the "stake" metaphor
  names the structural post that holds the person in place. In the Pali,
  `esika` can be a pillar or a stake. Rendering as "stake" rather than
  "pillar" better captures its function: it is the driven post that anchors
  the being to continued becoming. The root condition is ignorant wanting
  (`taṇhā`), not craving in a generic sense.
- The Bilara abbreviates the ten kāma similes with `…pe…` throughout the
  Ariṭṭha episode. The translation expands the list in full at the first
  occurrence (in the bhikkhus' argument with Ariṭṭha) and thereafter uses
  "a skeleton of bones; a scrap of meat; a grass torch; a pit of glowing
  coals; a dream; borrowed goods; fruit on a tree; a butcher's knife and
  chopping board; swords and spears; and a snake's head" in subsequent
  repetitions rather than spelling out each in full.
- The Bilara abbreviates the five-heap formula across the six-grounds section
  and the full-sweep section with `…pe…` for feeling, recognition,
  and what is put together. These are expanded in the translation consistent
  with the repository's policy of preserving repetition for study readability.

## Editorial Presentation

- The main translation is divided into eleven sections: `The Setting`,
  `Ariṭṭha's Wrong View`, `Wrong Grasp and Right Grasp`, `The Teaching as a
  Raft`, `Six Grounds for Views`, `Anxiety About What Doesn't Exist`, `No
  Permanent Possession, No Safe Self-View`, `Impermanent, Suffering, Not
  Self`, `The Full Sweep`, `The Five Epithets of Liberation`, `The Liberated
  One Is Not Found`, `What I Describe Is Suffering and Its Cessation`, `Give
  Up What Isn't Yours`, and `The Teaching Well Explained`.
- The Ariṭṭha episode (mn22:2-9) is parallel in structure to the Sāti episode
  in MN 38: a monk holds a wrong view, other monks cannot dissuade him, they
  report to the Buddha, the Buddha summons him, refutes him publicly,
  and then addresses the broader community. The shared formula — abashed,
  shoulders drooping, downcast, dejected, unable to respond — is used
  identically in both surfaces.

## Edition Status

- This companion supports the first stable study edition of the repo's
  MN 22 translation surface.
- The not-self refrain formula record and the `diṭṭhiṭṭhāna`, `opapātika`,
  and `paritassanā` minor entries were added in a later lexicon-backlog pass;
  see Re-audit Calls above. The raft simile was determined not to need its
  own formula record (see Governing Decisions).

## Wording Revision: 2026-12-20

- These changes apply the [December 2026 house term decisions](../house-term-decisions-2026-12.md).
- `cetovimutti` now reads `release of heart` everywhere, in place of `release of mind` and `liberation of mind`; `vimutta` / `vimuccati` read `released`, in place of `freed`, `freedom`, or `liberation`; `cetaso ekodibhāva` now reads `singleness of heart`; and `citta` leaks that read `mind` now read `heart`. Earlier notes above keep the older wording as history.
- `brahmacariya` now reads `holy life`, in place of `spiritual life`: what is more holy than to see dissatisfaction and bring it to an end? `Celibate life` stays where the Pali means abstaining from sex. Earlier notes above keep the older wording as history.
Word slips fixed under the December 2026 house term decisions (docs/house-term-decisions-2026-12.md): `dukkha` reads `dissatisfaction` (adjective `dissatisfying`) where `suffering`, `unsatisfactory`, or `dissatisfactory` had slipped in; `anicca` reads `impermanent` in place of `inconstant`; `nirodha` reads `quenching` in place of `cessation`; and `parinibbāyī` reads `fully cooled` in place of `extinguished`.

## Source Check and Wording Revision: 2026-12-25

- Every sentence was compared with the Chaṭṭha Saṅgāyana text. Everything the
  Pali says is now said in full, also where the printed Pali has `…pe…`.
- The first part was the most shortened: the bhikkhus question Ariṭṭha, and then
  they tell the Buddha everything they said and heard. All of it is now
  translated.
- The ten comparisons for sensual pleasures are given as separate sentences,
  five times, as in the Pali.
- The three questions about a possession, a self-doctrine, and a view are
  translated in full, and so are the five heaps.
- `Āvuso` is `friend`. It had been `reverend`. `Pāpaka` is `harmful`. It had been `pernicious`.
- `Attānañca khanasi` is `you dig yourself up`, as the Pali says. `Apuñña` is
  `harm for yourself`, from the house term `benefit` for `puñña`.
- `Venayika` is `someone who leads people to ruin`. The Pali word does not
  itself say `annihilationist`.
- The setting begins with `So I heard`, as in the VRI text.

## Readability Review

- Standard: `plain-english-v1`
- Status: `provisional`
- Review: simplified Ariṭṭha's repeated claim and the cobra-simile syntax;
  preserved the ten sensual-pleasure similes, the wrong/right grasp parallel,
  the raft teaching, the not-self refrain, and intentional repetition.
- Source check, 2026-12-25: complete; every sentence was compared with the VRI
  text, and the changes are listed in the section dated that day. This is not a
  source-fidelity sign-off, which is still pending.
- Automated governance review: complete; the full repository verification suite
  passed on 2026-12-25.
- Human read-aloud usability review: pending.
- Newcomer comprehension review: pending.
- Governed wording retained: `the Dhamma as like a raft, for crossing over,
  not for holding on` remains unchanged because this notes file fixes that
  rendering for MN 22 and its cross-surface use.
