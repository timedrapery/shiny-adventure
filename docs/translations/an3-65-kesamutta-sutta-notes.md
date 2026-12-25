# AN 3.65 Translation Notes

This document is the companion rationale for
[AN 3.65: Kesamutta Sutta](an3-65-kesamutta-sutta.md). The main translation
is the primary study surface; this file records debated translation choices,
source-audit calls, and edition notes that govern it.

## Source Base

- First draft made from: the Pali text of AN 3.65 as segmented in
  SuttaCentral's Bilara data.
- Source check, 2026-12-24: the Pali text of AN 3.65 in the Chaṭṭha Saṅgāyana
  edition (VRI, Aṅguttaranikāya, Tikanipātapāḷi), read through
  `scripts/vri_source.py`. 1,043 Pali words.
- Control surface: the repository's current term policy, especially `lobha`,
  `dosa`, `moha`, `kusala`, `akusala`, `mettā`, `karuṇā`, `muditā`,
  `upekkhā`, `citta`, `sampajañña`, `sati`, `abhijjhā`, and `byāpāda`.
- Working method: the discourse was governed as the repository's control
  surface for the ten-criterion epistemological instruction and the four
  consolations that arise for a practitioner whose heart is free of
  greed, aversion, and delusion.

## Governing Decisions

- The ten-criterion list (`mā anussavena...`) is rendered with the following
  ten terms: oral transmission (`anussava`), lineage (`paramparā`), hearsay
  (`itikirā`), scriptural authority (`piṭakasampadāna`), logical
  argumentation (`takka`), inference (`naya`), thinking through the apparent
  reasons (`ākāraparivitakka`), agreeing with a view after reflecting on it
  (`diṭṭhinijjhānakkhanti`), the apparent competence of a speaker
  (`bhabbarūpatā`), and 'this renunciant is our teacher' (`samaṇo no garū`).
  The instruction does not say these are wrong in themselves — it says they
  are each insufficient alone as grounds for accepting or rejecting a
  teaching. The criterion that does count: knowing for oneself whether these
  things are wholesome or unwholesome, blameworthy or blameless, criticized
  or praised by those with discernment, and whether when undertaken they lead
  to harm or to welfare.
- `lobha` is rendered `greed` (major lexicon entry). `Lobha` and `rāga` are
  related but distinct: `rāga` (passion) names the affective pull toward
  pleasure; `lobha` (greed) names the acquisitive grasping that results.
  In AN 3.65 the three roots `lobha / dosa / moha` are used in their active,
  behavioral sense — they are what overwhelms (`abhibhūto`) the person and
  takes over the heart, leading to misconduct.
- `dosa` is rendered `aversion` (house default). In the brahmavihāra
  description that follows the three-roots analysis, `byāpāda` (ill
  will) is used in the phrase `vigatabyāpādo` (free of ill
  will) — the compound form with the same root. Both `dosa` and
  `byāpāda` are rendered consistently using the established house term family.
- `kusala` / `akusala` are rendered `wholesome` / `unwholesome` (major
  lexicon entries). The four-fold test in each triad — unwholesome, blameworthy,
  criticized by those with discernment, leads to harm — uses these as its
  first criterion. The rendering preserves the technical precision of the
  Pali pair without importing the "skillful/unskillful" register (which
  belongs to a different translation tradition).
- `viññū` is rendered `those with discernment`. `Viññū` = the wise, those
  who understand, the discerning. Since the house renders `paññā` as
  `discernment`, the adjectival noun `viññū` is rendered "those with
  discernment" — maintaining family coherence.
- `mettā` is rendered `friendliness` (major lexicon entry). `Karuṇā` is
  rendered `kindness toward others` (major). `Muditā` is rendered `gladness`
  (major). `Upekkhā` is rendered `dynamic balance` (major). These four
  brahmavihāra terms use their established house renderings.
- The brahmavihāra formula — `ekaṁ disaṁ pharitvā viharati, tathā dutiyaṁ,
  tathā tatiyaṁ, tathā catutthaṁ, iti uddhamadho tiriyaṁ sabbadhi sabbattatāya
  sabbāvantaṁ lokaṁ ... cetasā vipulena mahaggatena appamāṇena averena
  abyāpajjhena pharitvā viharati` — is rendered: "pervades one direction with
  a heart filled with [X], then the second, then the third, then the fourth.
  In the same way above, below, across, everywhere, for all as for themselves,
  they keep pervading the entire world with a heart filled with [X]: vast,
  expansive, measureless, without enmity and without ill will." The phrase
  `sabbattatāya` (for all as for themselves) is translated literally rather
  than collapsed into "everywhere." This is the house wording; MN 7, MN 43,
  and MN 99 use it too, and the formula check guards it.
- `appamāṇa` is `measureless` here (changed from `boundless` on 2026-12-16).
  `boundless` stays reserved for `ananta` in the formless spheres
  (`sphere of boundless space`, `sphere of boundless knowing`), and
  `measureless` keeps the link to `appamāṇā cetovimutti`, the measureless
  release of mind, in MN 43.
- `assāsa` is rendered `consolation` (no standalone lexicon entry). `Assāsa`
  literally = in-breath, and metaphorically = relief, reassurance, consolation.
  `Cattāro assāsā` = four consolations. The four consolations are explicitly
  not arguments for or against the afterlife — they function as practical
  reassurances that are won regardless of which metaphysical view turns out to
  be correct. This is the sutta's key contribution to the epistemological
  theme: even without resolving the afterlife question, the practitioner is
  not at risk. The consolations are won in this very life (`diṭṭheva dhamme`).
- `sace... sace... sace... sace...` (if... if... if... if...) — the
  four consolations each begin with `sace` (if). This is not hedging; it is
  the explicit structure of the argument: the consolations hold under all four
  logical possibilities regarding karma and the afterlife. No single position
  needs to be established for the practice to be worthwhile.
- `averacitto abyāpajjhacitto asaṅkiliṭṭhacitto visuddhacitto` = "with a
  heart free of enmity, free of ill will, uncorrupted and pure." These
  four qualities describe the noble disciple after having cultivated the four
  brahmavihāras. They repeat the same four-quality description twice in the
  discourse — once in the Buddha's statement (an3.65:43, an3.65:47)
  and once in the Kālāmas' confirmation (an3.65:48, an3.65:52). The
  repetition is preserved.
- The sutta title in the Bilara is `Kesamuttisutta` (named for Kesamutta, the
  Kālāma town). The popular name "Kālāma Sutta" is noted in the Editorial
  Note.

## Existing Control Records Reused

- `lobha` → `greed` (major)
- `dosa` → `aversion` (major)
- `moha` → `delusion` (major)
- `kusala` → `wholesome` (major)
- `akusala` → `unwholesome` (major)
- `mettā` → `friendliness` (major)
- `karuṇā` → `kindness toward others` (major)
- `muditā` → `gladness` (major)
- `upekkhā` → `dynamic balance` (major)
- `citta` → `heart` (major)
- `sampajañña` → `clear knowing` (major)
- `sati` → `remembering` (major)
- `abhijjhā` → `coveting` (minor)
- `byāpāda` → `ill will` (major)

## Re-audit Calls

- Resolved: the ten-criterion list now has a formula record,
  `terms/minor/an3-65-ten-criteria.json`.
- Resolved: `assāsa` (consolation) now has a minor entry,
  `terms/minor/assasa.json`.
- Resolved: `viññū` (those with discernment) now has a minor entry,
  `terms/minor/vinnu.json`.
- The Pali abbreviates the non-aversion and non-delusion rounds in the positive
  triad. These are expanded in full in the translation, following the policy of
  preserving repetition. Until 2026-12-24 this note said so, but the published
  text had run the two rounds together with ellipses.
- The Kālāmas' confirmation of the four consolations (an3.65:48-52) is
  abbreviated in the Bilara — the middle two consolations are collapsed to
  empty strings. These are expanded in full in the translation.

## Editorial Presentation

- The main translation is divided into eight sections: `The Setting`,
  `The Kālāmas' Uncertainty`, `The Ten Criteria`, `The Three Roots of Harm`,
  `The Three Roots of Welfare`, `Friendliness, Kindness, Gladness for Others,
  and Dynamic Balance`, `The Four Consolations`, and `Going for Refuge`.
- The ten-criterion list appears four times in the sutta: in the instruction
  about unwholesome things, in its recap, in the instruction about wholesome
  things, and in its recap. All four are given in full, consistent with the
  policy of preserving repetition.
- The four consolations are given twice — once by the Buddha and once
  in confirmation by the Kālāmas. Both statements are preserved in full.

## Wording Revision: 2026-11-08

- By explicit editorial decision, this translation follows Dhammarato's
  teaching usage, recorded in the
  [talk transcripts profile](../dhammarato-talk-transcripts-profile.md).
- The five named members now use Dhammarato's names: `sensual desire`,
  `ill will`, `sloth and torpor`, `restlessness and worry`, and `doubt`, in
  place of the earlier distraction-family names.

## Edition Status

- This companion supports the first stable study edition of the repo's
  AN 3.65 translation surface.
- The ten-criterion formula record, and the `assāsa` and `viññū` minor
  entries, were added in a later lexicon-backlog pass; see Re-audit Calls
  above.
- Future revisions should focus on confirming whether the brahmavihāra
  formula in this sutta should be cross-linked to any future brahmavihāra
  cluster report.

## Wording Revision: 2026-12-20

- These changes apply the [December 2026 house term decisions](../house-term-decisions-2026-12.md).
- `anukampā` now reads `care` / `caring`, in place of `compassion`, `compassionate`, and `sympathy`; `muditā` now reads `gladness for others`, so plain `gladness` stays for `pāmojja` and `somanassa`. Earlier notes above keep the older wording as history.
- Word slips fixed under the December 2026 house term decisions
  (docs/house-term-decisions-2026-12.md): `dukkha` reads `dissatisfaction`
  (adjective `dissatisfying`) where `suffering`, `unsatisfactory`, or
  `dissatisfactory` had slipped in; `anicca` reads `impermanent` in place of
  `inconstant`; `nirodha` reads `quenching` in place of `cessation`; and
  `parinibbāyī` reads `fully cooled` in place of `extinguished`.

## Source Check and Wording Revision: 2026-12-24

- Every sentence was compared with the Chaṭṭha Saṅgāyana text. The earlier
  version had used ellipses in five places and shortened others. It now says
  everything the Pali says.
- What the Kālāmas had heard about the Buddha is given in full. It had stopped
  at `the arahant, perfectly and fully awakened...`
- The four tests are stated one by one, as in the Pali: `these things are
  blameworthy, these things are criticized by those with discernment`, and so
  on.
- The rounds on non-aversion and non-delusion, and the second recap of the ten
  criteria, are given in full.
- `hitāya sukhāya` is `welfare and satisfaction`. It had been
  `welfare and happiness`.
- The Buddha's question `kathaṃ vā ettha hoti` is back: `How do you see this?`
- The Kālāmas' praise and refuge at the end are given in full, with the four
  images of something set upright, revealed, pointed out, and lit up.
- `Sugata` stays untranslated, as its record says. It had been
  `Well-Departed One`.
- `upāsake no, bhante, bhagavā dhāretu` is
  `May the Buddha remember us as lay followers`, the wording the other texts
  use. It had been `receive us`.

## Stock Wording: 2026-12-25

- One wording was chosen for each stock phrase and used in every text. Where an
  earlier decision in this file quotes a wording that is listed here as changed,
  this section replaces it.
- `untroubled and happy` is now `untroubled, and satisfied`.
- Stock sentences that other texts share now have the same words here, such as
  the greeting, the leave-taking, and the sentences on realization.

## Readability Review

- Standard: `plain-english-v1`
- Status: `provisional`
- Review result: the Kālāmas' uncertainty, the Buddha's validating answer,
  and the welfare / harm questions already form a natural conversation; the
  ten criteria and four consolations retain their intentional repetition.
- Source check, 2026-12-24: complete; every sentence was compared with the VRI
  text, and the changes are listed in the section dated that day. This is not a
  source-fidelity sign-off, which is still pending.
- Automated governance review: complete; the full repository verification
  suite passed on 2026-12-24.
- Human read-aloud usability review: pending. The 2026-11-11 read was for an
  earlier body; the 2026-12-16 `renunciant` ruling reopened it. The 2026-12-24
  repair changed the text again, so it needs a fresh full read. See
  `reviews/newcomer-review-ledger.json`.
- Newcomer comprehension review: pending.

This surface remains provisional until the human reviews are recorded.
