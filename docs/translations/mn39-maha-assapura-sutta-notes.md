# MN 39 Translation Notes

This document is the companion rationale for
[MN 39: Mahā-Assapura Sutta](mn39-maha-assapura-sutta.md). The main
translation is the primary study surface; this file records debated
translation choices, source-audit calls, and edition notes that govern it.

## Source Base

- First draft made from: the Pali text of MN 39 as segmented in SuttaCentral's
  Bilara data.
- Source check, 2026-12-25: the Pali text of MN 39 in the Chaṭṭha Saṅgāyana
  edition (VRI, Majjhimanikāya, Mūlapaṇṇāsapāḷi), read through
  `scripts/vri_source.py`. 2,093 Pali words.
- Control surface: the repository's current term policy, especially
  `hiri-ottappa`, `indriya`, `nivarana`, `sati`, `sampajanna`, `jhana`, `jhayati`,
  `piti`, `upekkha`, `asava`, `citta`, `vedana`, `panna`, and `samadhi`.
- Working method: the discourse was governed as the next strategic surface
  per `docs/translation-roadmap.md`, extending the jhāna
  progression and hindrance-clearing surfaces from DN 2 and SN 46.51 into
  a full ascending-practice arc with the five similes and three higher
  knowledges.

## Governing Decisions

- `hirī-ottappa` is rendered `conscience and concern`. The house record for
  `hiri-ottappa` (minor, reviewed) gives this as the default pair.
- `sati` is rendered `remembering` and `sampajañña` is rendered `clear
  knowing` throughout. The formula `satisampajaññena samannāgatā` is rendered
  `have remembering and clear knowing` (`We will have ...`). In the wakefulness section,
  `sato sampajāno` is rendered `with remembering and clear knowing`.
- `indriya` is rendered `faculty`. The phrase `indriyesu guttadvārā` (guarded
  at the faculty doors) is rendered `guarded at the faculty doors`, with the
  individual faculty restraint instructions using `eye-faculty`, `ear-faculty`,
  and so on.
- The five `nīvaraṇa` members follow their governed
  renderings: `sensual desire`, `ill will`, `sloth and
  torpor`, `restlessness and worry`, and `doubt`. In the
  hindrance-clearing sequence (section 13), the abandonment formula names
  each individually rather than using collective `nīvaraṇa` language; this
  keeps the clearing action concrete.
- `jhāna` is rendered `mental theme` (major, reviewed). The four formulas are
  rendered `first mental theme` through `fourth mental theme`.
- `pīti` is rendered `rejoicing` (major, updated house default). In the jhāna
  formulas: `vivekajaṁ pītisukhena` is rendered `rejoicing and satisfaction
  born of seclusion`; `samādhijaṁ pītisukhena` is rendered `rejoicing and
  satisfaction born of unification`; `nippītikena sukhena` is rendered
  `satisfaction free of rejoicing`. `Sukha` is rendered `satisfaction`
  following the preferred house default; the earlier rendering `happiness` was
  the discouraged form and has been corrected throughout this surface.
- `upekkhā` in the third and fourth mental themes is rendered `dynamic
  balance` (major, house default). `Upekkhāsatipārisuddhiṁ` in the fourth
  mental theme is rendered `pure dynamic balance and remembering`.
- `citta` is rendered `heart` throughout. In the body-permeation
  formulas for the fourth mental theme, `parisuddhena cetasā pariyodātena`
  is rendered `pure, bright heart`.
- `āsava` is rendered `outflow` (major). The three outflows — `kāmāsava`,
  `bhavāsava`, `avijjāsava` — are rendered `outflow of sensual desire`,
  `outflow of becoming`, and `outflow of ignorance`.
- `dukkha` in the Four Truths passage is rendered `dissatisfaction`, following
  the house default.

## Existing Control Records Reused

MN 39 does not need new live phrase records. The governing terms already have
sufficient lexicon coverage:

- `hirī-ottappa` → `conscience and concern` (minor, reviewed)
- `indriya` → `faculty` (major)
- `nīvaraṇa` members → governed member renderings (major)
- `sati` → `remembering` (major)
- `sampajañña` → `clear knowing` (major)
- `jhāna` → `mental theme` (major, reviewed)
- `pīti` → `rejoicing` (major)
- `upekkhā` → `dynamic balance` (major)
- `āsava` → `outflow` (major)
- `citta` → `heart` (major)
- `paññā` → `discernment` (major)
- `samādhi` → `unification of mind` (major)
- `vedanā` → `feeling` (major) — in the eating section

## Re-audit Calls

- Resolved: `samaṇa` is a major lexicon entry, `terms/major/samana.json`. By
  editorial ruling (2026-12-16) it is `renunciant` on every surface; MN 39
  used `recluse` before. `Renunciant` names someone who has given up household
  life, without the harshness of `ascetic` or the isolation of `recluse`. MN
  39 makes it the central term of address, closing with its folk etymology
  (`samita` = calmed). It is used consistently across all seven-title
  instances.
- `brāhmaṇo` is rendered `brahmin` as a title alongside `renunciant` throughout,
  with `brahmin` as the established English form.
- The seven closing epithets (`samaṇa`, `brāhmaṇa`, `nhātaka`, `vedagū`,
  `sottiyo`, `ariya`, `arahaṁ`) are rendered `renunciant`, `brahmin`, `bathed
  one`, `knowledge-master`, `one cleansed`, `noble one`, and `perfected one`.
  The folk etymologies in sections 23–29 are translated to show the wordplay:
  `samita` (calmed) for `samaṇa`; `bāhita` (expelled) for `brāhmaṇa`;
  `nhāta` (bathed away) for `nhātaka`; `vidita` (fully known) for `vedagū`;
  `nissuta` (scoured off) for `sottiyo`; `ārakā` (far away) for `ariya`;
  and `ārakā` again (impeccably far away) for `arahaṁ`.
- `kāyasamācāra / vacīsamācāra / manosamācāra` are rendered `bodily conduct`,
  `verbal conduct`, and `mental conduct`. `Ācāra` (conduct, behavior) is
  straightforward; `samā` prefix is absorbed into the simplicity of `pure
  conduct`.
- `nimittaggāhī nānubyañjanaggāhī` is rendered `will not grasp at the overall
  sign or at its details`. `Nimitta` (the overall feature or sign of the
  object) and `anuvyañjana` (secondary details) are kept visible as two
  distinct grasping tendencies.
- `bhojane mattaññū` is rendered `knowing measure in eating`. `Mattaññū`
  (one who knows the measure/amount) is rendered as `knowing measure`, a
  plain functional description.
- `abhijjhādomanassa` is rendered `coveting and distress`, matching MN 10 and
  the `abhijjhā` and `domanassa` records (editorial ruling, 2026-12-16; it was
  `covetousness and displeasure`). `Abhijjhā` (coveting, wanting what belongs
  to the world) and `domanassa` (distress) name the two bad qualities that
  flood in through unguarded faculties. The first hindrance follows DN 2:
  `Giving up coveting for the world`.
- Resolved: `abhisandeti parisandeti paripūreti parippharati` now has a
  formula record,
  `terms/minor/abhisandeti-parisandeti-paripureti-parippharati.json`. It is
  rendered `drenches, saturates, fills, and spreads`, describing the
  permeation of the body by the quality generated in each mental theme. The
  progression from drench to saturate to fill to spread shows thorough
  permeation without overflow.
- `āneñjappatta` in the three-higher-knowledge opener is rendered
  `imperturbable`. The compound means "having reached non-movement" —
  `imperturbable` keeps this literal without importing later doctrinal
  language.
- `brahmacariya` in the liberation formula is rendered `spiritual life`.
  `Brahmacariya` (the holy life, the practice of the path) is rendered as
  `spiritual life` in the familiar liberation formula: `khīṇā jāti, vusitaṁ
  brahmacariyaṁ, kataṁ karaṇīyaṁ, nāparaṁ itthattāyā`ti`.
- The `…pe…` abbreviation marks in the Bilara for sense-faculty members
  2–5 and the middle three Truths passages are expanded in full throughout
  the translation, consistent with the repository's policy of preserving
  repetition for study readability.
- The five similes (debt, illness, prison, slavery, desert) are written out
  fully for each case. The Pali gives each simile in full before drawing the
  comparison; the translation preserves this structure rather than summarizing.

## Editorial Presentation

- The main translation is divided into seven sections: `The Setting`, `What
  Makes a True Renunciant`, `Settling Into Seclusion`, `Abandoning the Five
  Hindrances`, `Five Similes for the Hindrances`, `The Four Mental
  Themes`, `Three Higher Knowledges`, and `Seven Titles Explained`.
- The "still more to do" refrain (`'mā vo sāmaññatthikānaṁ sataṁ sāmaññattho
  parihāyi, sati uttariṁ karaṇīye'`) is rendered consistently as: `I declare
  to you, bhikkhus, I announce to you: 'You who seek the renunciant's goal —
  do not let the renunciant's goal decline while there is still more to do.'` In
  the middle steps, this is abbreviated to `I declare to you: do not let the
  renunciant's goal decline while there is still more to do.` — following the
  pattern set in the Pali's own abbreviation of the middle iterations.
- Repetition is preserved throughout: body-permeation formulas, simile
  structure, three-higher-knowledge opener, and seven-title closing are all
  written out in full.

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

- This companion supports the first stable study edition of the repo's MN 39
  translation surface.
- The `samaṇa` major-entry promotion and the body-permeation verb cluster
  formula record were added in a later lexicon-backlog pass; see Re-audit
  Calls above. Future revisions should focus on the `brahmacariya` rendering
  if the house develops a narrower policy for the liberation formula.

## Wording Revision: 2026-12-20

- These changes apply the [December 2026 house term decisions](../house-term-decisions-2026-12.md).
- `samādhi` is `collectedness` (`right collectedness`, `born of collectedness`, `the collectedness awakening factor`), and `samāhita` is `collected`, in place of `unification of mind` and `unified`. The earlier wording notes above record the previous choice.
- `pīti` as a noun is `joy` (`joy and satisfaction born of seclusion`, `the joy awakening factor`, `the fading of joy`) in place of `rejoicing`; the verb stays `rejoice`. `sukha` in practice passages is `satisfaction`, replacing `ease` and `happiness` where they had crept in.
- `cetovimutti` now reads `release of heart` everywhere, in place of `release of mind` and `liberation of mind`; `vimutta` / `vimuccati` read `released`, in place of `freed`, `freedom`, or `liberation`; `cetaso ekodibhāva` now reads `singleness of heart`; and `citta` leaks that read `mind` now read `heart`. Earlier notes above keep the older wording as history.
- The five hindrances are now named as five kinds of thinking inside the hindrance lists: `kāmacchanda` is `wishful thinking` (the first list in a text gives the full phrase, `thinking about how you want things to be different from how they are right now`), `byāpāda` is `angry thinking`, `thīna-middha` is `depressive thinking`, `uddhacca-kukkucca` is `anxious thinking`, and `vicikicchā` is `doubtful thinking`. Stand-alone `ill will` and `doubt` outside the lists stay. Earlier notes above keep the older wording as history.
- `brahmacariya` now reads `holy life`, in place of `spiritual life`: what is more holy than to see dissatisfaction and bring it to an end? `Celibate life` stays where the Pali means abstaining from sex. Earlier notes above keep the older wording as history.
- `paṭipadā` now reads `method of practice` everywhere, in place of `path of practice`, `way of practice`, `way leading to`, and `practice leading to`. It is what you do again and again, as often as you remember, once you see the first three noble truths. Where `nirodha` read `cessation` in the four-truths lines, it now reads `quenching`. Earlier notes above keep the older wording as history.
- `anukampā` now reads `care` / `caring`, in place of `compassion`, `compassionate`, and `sympathy`; `muditā` now reads `gladness for others`, so plain `gladness` stays for `pāmojja` and `somanassa`. Earlier notes above keep the older wording as history.
Lower-case `dhamma` now reads `thing` and `dhammas` and `phenomena` read `things` ("All things are not-self", "observing things among things"); `Dhamma` with a capital (reality, the teaching, the Dhamma eye, a Dhamma exposition, the refuge) stays. This follows the December 2026 house term decisions (docs/house-term-decisions-2026-12.md) and replaces the earlier wording recorded above where they conflict.
Word slips fixed under the December 2026 house term decisions (docs/house-term-decisions-2026-12.md): `viññāṇa` reads `knowing` where `consciousness` had slipped in (`base of infinite knowing`); `saññā` reads `recognition` in place of `perceiving`, `awareness`, or `conscious`; `bhava` reads `becoming` in place of `existence`; and `taṇhā` reads `ignorant wanting` where bare `wanting` had slipped in.
Word slips fixed under the December 2026 house term decisions (docs/house-term-decisions-2026-12.md): `kusala` and `akusala` read `wholesome` and `unwholesome` in place of `skillful` and `unskillful`; `saddhā` reads `confidence` in place of `faith`; `moha` reads `delusion` in place of `confusion`; `ottappa` reads `moral caution` in place of `concern`; `kamma` reads `action` in place of `kamma` or `deed`; `appamāda` and `pamāda` read `heedful` and `heedless` in place of `diligent` and `negligent`; and `anariya` reads `not noble` in place of `ignoble`.

## Source Check and Wording Revision: 2026-12-25

- Every sentence was compared with the Chaṭṭha Saṅgāyana text. Everything the
  Pali says is now said in full, also where the printed Pali has `…pe…`.
- At every stage the bhikkhus' thought is given in full, with everything done so
  far, and so are the Buddha's words `I declare to you, bhikkhus, I announce to
  you`. The earlier version cut them short with dots.
- Restraint is given for all six sense gates.
- The passages on past lives and the divine eye are given in full before and
  after their similes, and the passage on the four truths and the outflows is
  repeated in full after the simile of the lake.
- The seven names at the end each have the whole description of the harmful,
  unwholesome qualities.
- `Pāpaka` is `harmful`. `Yathābhūtaṃ pajānāti` is `discerns it as it has come
  to be`. `Āsavānaṃ khaya` is `the wearing away of the outflows`. It had been
  `destruction`.
- `Arahaṃ` is `an arahant`. It had been `a perfected one`. `Bāhita`, `nissuta`,
  and `ārakā` are given plainly. The wordplay on the names cannot be kept in
  English.
- `Dārabharaṇa` is `to support a wife`. It had been `a partner`.
- `Pāmojja` is `an actively happy state`, and `somanassa` is `gladness`.
- The setting, the similes, the closing, and the closing line have the shared
  wording. The closing line gives the number and not the title.

## Stock Wording: 2026-12-25

- One wording was chosen for each stock phrase and used in every text. Where an
  earlier decision in this file quotes a wording that is listed here as changed,
  this section replaces it.
- `the outflow of sensuality` is now `the sensual outflow`.

## Readability Review

- Standard: `plain-english-v1`
- Status: `provisional`
- Review: made the opening definition and uncertainty passage easier to hear;
  preserved the ascending `still more to do` refrain, five similes,
  body-permeation formulas, higher knowledges, and seven-title wordplay.
- Source check, 2026-12-25: complete; every sentence was compared with the VRI
  text, and the changes are listed in the section dated that day. This is not a
  source-fidelity sign-off, which is still pending.
- Automated governance review: complete; the full repository verification suite
  passed on 2026-12-25.
- Human read-aloud usability review: pending.
- Newcomer comprehension review: pending.
- Governed wording retained: `knowing measure in eating` and the seven title
  epithets remain unchanged because the notes govern their functional and
  wordplay renderings.
