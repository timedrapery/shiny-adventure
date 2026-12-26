# AN 10.60 Translation Notes

This document is the companion rationale for
[AN 10.60: Girimānanda Sutta](an10-60-giriminanda-sutta.md). The main
translation is the primary study surface; this file records debated
translation choices, source-audit calls, and edition notes that govern it.

## Source Base

- First draft made from: the Pali text of AN 10.60 as segmented in
  SuttaCentral's Bilara data.
- Source check, 2026-12-25: the Pali text of AN 10.60 in the Chaṭṭha Saṅgāyana
  edition (VRI, Aṅguttaranikāya, Dasakanipātapāḷi), read through
  `scripts/vri_source.py`. 651 Pali words.
- Control surface: the repository's current term policy, especially `sanna`,
  `anicca`, `viraga`, `nirodha`, `sankhara`, `tanha`, `sati`, `piti`,
  `citta`, `mano`, `panna`, and `vedana`.
- Working method: the discourse was governed as the third Aṅguttara Nikāya
  translation surface, following the roadmap's instruction to strengthen
  practice-perception and three-marks contemplative compounds, with
  ānāpānassati as the closing member tying the perception sequence back to
  the breath-based practice already established in MN 118 and MN 10.

## Governing Decisions

- `saññā` is rendered `recognition` throughout, following the house default
  (major). The ten perception names are rendered as `recognition of ...`
  compounds: `aniccasaññā` → `recognition of impermanence`, `virāgasaññā`
  → `recognition of fading`, and so on.
- `anicca` is rendered `impermanent` in the five-heaps reflection and
  `impermanence` in the perception name. The reflection `rūpaṁ aniccaṁ`
  is rendered `Form is impermanent` — the predicate adjective follows the
  house default for `anicca` (major).
- `virāga` is rendered `fading` (major, house default). The reflection
  formula `taṇhākkhayo virāgo nibbānan'ti` is rendered `the destruction of
  ignorant wanting, fading, nibbāna` — keeping `fading` as the final named
  quality before nibbāna.
- `nirodha` is rendered `quenching` (major, house default). Perceptions 6
  and 7 use identical reflection formulas differing only in the final term:
  `virāgo` in perception 6 and `nirodho` in perception 7. The distinction
  `fading` / `quenching` keeps both visible without collapsing them.
- `saṅkhāra` is rendered `what is put together` (major, house default) in
  the perception names (`sabbasaṅkhāresu anicchāsaññā` → `recognition of no
  desire for all that is put together`) and in the virāga/nirodha reflection
  formula (`sabbasaṅkhārasamatho` → `the stilling of all that is put
  together`). In the ānāpānassati steps, `kāyasaṅkhāra` and `cittasaṅkhāra`
  are rendered `bodily putting-together` and `mental putting-together`,
  keeping the saṅkhāra root audible in the breath-awareness context.
- `taṇhā` is rendered `ignorant wanting` (major, house default). The phrase
  `taṇhākkhayo` is rendered `the destruction of ignorant wanting`.
- `sati` is rendered `remembering` (major, house default). `Ānāpānassati`
  is rendered `the remembering of in-and-out breathing` in the perception
  list and section heading.
- `pīti` is rendered `rejoicing` (major, updated house default). In the
  ānāpānassati step `pītipaṭisaṁvedī`, the rendering is `experiencing
  rejoicing`.
- `citta` is rendered `heart` (major, house default) throughout the
  ānāpānassati steps: `cittapaṭisaṁvedī` → `experiencing the heart`,
  `abhippamodayaṁ cittaṁ` → `gladdening the heart`, `samādahaṁ
  cittaṁ` → `unifying the heart`, `vimocayaṁ cittaṁ` → `releasing
  the heart`.
- `mano` in `mano anattā` is rendered `thinking mind` (major, house default),
  keeping it distinct from `citta` within the same sutta.

## Existing Control Records Reused

AN 10.60 does not need new live phrase records. The governing terms already
have sufficient lexicon coverage:

- `saññā` → `recognition` (major)
- `anicca` → `impermanent` (major)
- `virāga` → `fading` (major)
- `nirodha` → `quenching` (major)
- `saṅkhāra` → `what is put together` (major)
- `taṇhā` → `ignorant wanting` (major)
- `sati` → `remembering` (major)
- `pīti` → `rejoicing` (major)
- `citta` → `heart` (major)
- `mano` → `thinking mind` (major)
- `vedanā` → `feeling` (major) — in the five-heaps reflection

## Re-audit Calls

- `asubhasaññā` is rendered in running English as `recognizing what is
  unattractive`. This is the verbal form of the governed `saññā` →
  `recognition` and `asubha` → `unattractive` pair. `Asubha`
  (not-beautiful, unattractive) names the body-review contemplation that
  works against sensual idealization. `Unattractiveness` is plain and
  functional without importing disgust-language or ascetic severity.
- `ādīnavasaññā` is rendered `recognition of drawbacks`. `Ādīnava`
  (danger, drawback, liability) is rendered `drawbacks` — consistent with
  the house family for this term across doctrinal prose.
- `bahudukkho kho ayaṁ kāyo` is rendered `This body has much hardship`.
  `Dukkha` in this physical context is rendered `hardship` rather than
  `dissatisfaction`, because the passage is specifically enumerating bodily
  illness and physical difficulty, not the broader doctrinal scope of
  dissatisfaction.
- The body-parts list in perception 3 is translated anatomically in plain
  contemporary English. Medical terms are avoided where common vocabulary
  is available.
- The disease list in perception 4 is translated fully rather than
  abbreviated. The Pali provides a comprehensive catalog of bodily
  afflictions; the translation preserves this comprehensiveness as part of
  the teaching's force.
- `pahānasaññā` is rendered `recognition through abandoning`. The genitive
  construction could be rendered `recognition of abandoning` or `recognition
  through abandoning`. The second reading better captures the active practice
  described: not tolerating arisen unwholesome thoughts and bringing them to
  an end.
- `sabbaloke anabhiratasaññā` is rendered `recognition of no delight in the
  whole world`. `Anabhirata` = not delighting in, not finding pleasure in.
- `sabbasaṅkhāresu anicchāsaññā` is rendered `recognition of no desire for
  all that is put together`. `Anicchā` (without wish/desire) is distinct from
  `anicca` (impermanent); the two differ in their final syllable and in
  meaning. Sujato's rendering "perception of the impermanence of all
  conditions" conflates them. The house rendering preserves the distinction:
  `anicca` → `impermanent`; `anicchā` → `no desire`.
- `sabbūpadhippaṭinissaggo` in the virāga/nirodha reflection formula is
  rendered `the relinquishing of all acquisitions`. `Upadhi` (what is
  acquired, the substrate of existence) + `paṭinissagga` (letting go) =
  relinquishing all that is acquired.
- The `…pe…` abbreviation marks in the Bilara (ānāpānassati segments
  13.13–13.18) are expanded in full, consistent with the repository's policy
  of preserving repetition for study readability.
- `Dasamaṁ.` (the chapter-internal sutta counter) is rendered `The tenth
  discourse is finished.`

## Editorial Presentation

- The main translation is divided into three sections: `The Setting`,
  `The Ten Recognitions`, and `The Outcome`. Within `The Ten Recognitions`,
  each perception is introduced with a bold numbered heading (e.g.,
  **1. Recognition of Impermanence**). The third uses the more speakable
  **Recognizing What Is Unattractive** rather than stacking two abstract
  nouns. This keeps the parallel structure of
  the ten definitions scannable without multiplying heading levels.
- The ten perception names appear as a single list at the opening of the
  section, mirroring the Pali's enumeration before the individual definitions.
- The Buddha's framing statement (`if you recite these ten, his illness may
  subside`) opens the teaching and is repeated verbatim at the close of the
  ten definitions before the narrative conclusion — following the Pali
  structure exactly.

## Wording Revision: 2026-11-08

- By explicit editorial decision, this translation follows Dhammarato's
  teaching usage, recorded in the
  [talk transcripts profile](../dhammarato-talk-transcripts-profile.md).
- The participle `samāhita` and the verb `samādahati` follow it: `unified`
  and `unifying` in place of `composed` and `composing`.

## Edition Status

- This companion supports the first stable study edition of the repo's
  AN 10.60 translation surface.
- Future revisions should focus on the `asubha` rendering if the house
  develops a narrower policy for the body-review family, the `kāyasaṅkhāra`
  / `cittasaṅkhāra` compound rendering if the saṅkhāra cluster develops
  explicit guidance for the breath-context compounds, or the `upadhi`
  rendering if that term gains a lexicon entry of its own.

## Wording Revision: 2026-12-20

- These changes apply the [December 2026 house term decisions](../house-term-decisions-2026-12.md).
- `samādhi` is `collectedness` (`right collectedness`, `born of collectedness`, `the collectedness awakening factor`), and `samāhita` is `collected`, in place of `unification of mind` and `unified`. The earlier wording notes above record the previous choice.
- `pīti` as a noun is `joy` (`joy and satisfaction born of seclusion`, `the joy awakening factor`, `the fading of joy`) in place of `rejoicing`; the verb stays `rejoice`. `sukha` in practice passages is `satisfaction`, replacing `ease` and `happiness` where they had crept in.
- `anukampā` now reads `care` / `caring`, in place of `compassion`, `compassionate`, and `sympathy`; `muditā` now reads `gladness for others`, so plain `gladness` stays for `pāmojja` and `somanassa`. Earlier notes above keep the older wording as history.
`saḷāyatana` now reads `six sense gates` in place of `six fields of experience` or `six sense fields`; the internal bases are the eye gate, ear gate, and so on. The outer side keeps `external sense fields`, and `sense doors` stays. This follows the December 2026 house term decisions (docs/house-term-decisions-2026-12.md) and replaces the earlier wording recorded above where they conflict.
Word slips fixed under the December 2026 house term decisions (docs/house-term-decisions-2026-12.md): `kusala` and `akusala` read `wholesome` and `unwholesome` in place of `skillful` and `unskillful`; `saddhā` reads `confidence` in place of `faith`; `moha` reads `delusion` in place of `confusion`; `ottappa` reads `moral caution` in place of `concern`; `kamma` reads `action` in place of `kamma` or `deed`; `appamāda` and `pamāda` read `heedful` and `heedless` in place of `diligent` and `negligent`; and `anariya` reads `not noble` in place of `ignoble`.

## Source Check and Wording Revision: 2026-12-25

- Every sentence was compared with the Chaṭṭha Saṅgāyana text. Everything the
  Pali says is now said in full, also where the printed Pali has `…pe…`.
- The VRI text does not open with `Evaṃ me sutaṃ`, so `So I have heard` is gone.
- The breathing steps use the wording of MN 118: `what puts the body together`,
  `what puts the heart together`, `relinquishment`. The parts of the body use
  the wording of MN 10.
- The list of illnesses follows the VRI list one by one, with `diseases of the`
  repeated and `burning` and `bile disease` restored.
- `Sabbūpadhi` is `all supports`, and `taṇhākkhaya` is `the wearing away of
  ignorant wanting`, the house terms.
- The ten recognitions have headings in place of bold numbers. `Ānanda` is back
  wherever the Buddha says it.
- The summary verse for the chapter is not translated.

## Readability Review

- Standard: `plain-english-v1`
- Status: `provisional`
- Review result: the numbered sequence gives each recognition one spoken move
  at a time; the body and illness lists, breath training, and controlled
  recognition labels remain complete rather than being summarized away.
- Source check, 2026-12-25: complete; every sentence was compared with the VRI
  text, and the changes are listed in the section dated that day. This is not a
  source-fidelity sign-off, which is still pending.
- Automated governance review: complete; the full repository verification suite
  passed on 2026-12-25.
- Human read-aloud usability review: pending.
- Newcomer comprehension review: pending.

This surface remains provisional until the human reviews are recorded.
