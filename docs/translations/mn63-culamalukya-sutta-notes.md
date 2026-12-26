# MN 63 Translation Notes

This document is the companion rationale for
[MN 63: Cūḷamālukya Sutta](mn63-culamalukya-sutta.md). The main translation is
the primary study surface; this file records debated translation choices,
source-audit calls, and edition notes that govern it.

## Source Base

- First draft made from: the Pali text of MN 63 as segmented in SuttaCentral's
  Bilara data.
- Source check, 2026-12-24: the Pali text of MN 63 in the Chaṭṭha Saṅgāyana
  edition (VRI, Majjhimanikāya, Majjhimapaṇṇāsapāḷi), read through
  `scripts/vri_source.py`. 1,583 Pali words.
- Control surface: the repository's current term policy, especially
  `brahmacariya`, `loka`, `tathāgata`, `dukkha`, `jāti`, `jarāmaraṇa`, `soka`,
  `parideva`, `domanassa`, `upāyāsa`, `nibbidā`, `virāga`, `nirodha`,
  `upasama`, `abhiññā`, `sambodha`, and `nibbāna`.
- Working method: the discourse was governed as the repository's control
  surface for the ten undeclared points (`avyākata`), the poisoned-arrow
  simile against demanding metaphysical answers before practicing, and the
  "remember as declared what I have declared" formula that closes the
  discourse.
- Companion surface: MN 64 (Mahāmālukya Sutta) already governs the same
  disciple, Mālukyaputta, in a later-life episode about the five lower
  fetters. This edition reuses MN 64's established spelling `Mālukyaputta`
  (without the anusvāra on the second syllable) and its title convention
  (`Cūḷamālukya` / `Mahāmālukya`) for cross-surface consistency between the
  two discourses addressed to the same person.

## Governing Decisions

- `brahmacariya` is rendered `holy life`. Mālukyaputta's two choices,
  `evāhaṃ bhagavati brahmacariyaṃ carissāmi` and
  `evāhaṃ sikkhaṃ paccakkhāya hīnāyāvattissāmi`, are "then I will live the holy
  life under the Buddha" and "then I will give up the training and return to
  the lower life."
- `loka` is rendered `world` (major lexicon entry). `Sassato loko` / `asassato
  loko` = "the world is eternal" / "the world is not eternal." `Antavā loko` /
  `anantavā loko` = "the world is finite" / "the world is infinite."
- `tathāgata` remains untranslated as `Tathāgata` (major lexicon entry,
  `untranslated_preferred: true`). The four Tathāgata-after-death
  propositions keep the title in place rather than substituting "the Buddha"
  or "the enlightened one," consistent with the entry's doctrinal-weight
  rationale.
- `dukkha` is rendered `dissatisfaction` in the closing four-fold declared
  formula (`idaṁ dukkhan`ti... ), matching the house default for four-truths
  context established in SN 56.11 and reused in MN 141, MN 9, MN 2, MN 39, and
  SN 12.15. This sutta's version of the formula does not use the compound
  `ariyasacca` explicitly, so the translation follows the source and does not
  insert "noble truth" where the Pali does not have it.
- The recurring consequence clause `attheva jāti, atthi jarā, atthi maraṇaṃ,
  santi sokaparidevadukkhadomanassupāyāsā; yesāhaṃ diṭṭheva dhamme nighātaṃ
  paññapemi` is rendered "there is still birth, there is aging, there is death,
  there are sorrow, lamentation, pain, distress, and despair, and it is the
  destruction of these, in this very life, that I describe." The VRI text reads
  `nighāta`, destruction, where the edition first used here read `nirodha`. The
  list `sorrow, lamentation, pain, distress, and despair` is the one governed
  in MN 141, MN 9, MN 38, and SN 12.15.
- The seven-term formula `na etaṁ atthasaṁhitaṁ, na etaṁ ādibrahmacariyakaṁ,
  na nibbidāya na virāgāya na nirodhāya na upasamāya na abhiññāya na
  sambodhāya na nibbānāya saṁvattati` is rendered "it is not beneficial, it is
  not relevant to the fundamentals of the spiritual life, and it does not
  lead to disenchantment, fading, cessation, calming, higher knowing,
  awakening, or nibbāna." The six-term tail (`nibbidā, virāga, nirodha,
  upasama, abhiññā, sambodha, nibbāna` — the same seven-item chain, counting
  `nibbāna` as the seventh) reuses the exact rendering already governed in
  MN 26 ("disenchantment, fading, cessation, calming, higher knowing,
  awakening, or nibbāna"), so this discourse inherits that chain rather than
  re-solving it locally. The positive mirror in the declared-truths section
  swaps only the final connective ("and" for "or") to match the source's
  affirmative framing.
- `Bhagavā` is rendered `the Buddha`, as governed by
  [`terms/major/bhagava.json`](../../terms/major/bhagava.json). This reverses
  an earlier decision recorded here, which set `Blessed One` on the grounds
  that it matched the most recently governed surfaces (MN 22, SN 12.15,
  AN 3.65). That reasoning was about recency rather than register, and it was
  filed under Re-audit Calls at the time. The re-audit has now happened: the
  earlier default was never the corpus majority (sixteen surfaces used
  `Blessed One`, twenty-one used `the Buddha`, and DN 2 used both), and
  `docs/PLAIN_ENGLISH_STANDARD.md` rules out the devotional register. The
  decision now lives in the lexicon rather than in this notes file, which is
  what allowed it to drift in the first place.
- `moghapurisa` is rendered `stupid man` in the Buddha's direct address to
  Mālukyaputta ("That being so, stupid man, who are you..."), as governed by
  [`terms/minor/moghapurisa.json`](../../terms/minor/moghapurisa.json). The
  Pali literally means "empty/hollow man," and the line is a pointed rebuke
  rather than a technical term, so the rendering carries the force of the
  reproach in plain contemporary English. This surface previously read
  `foolish man`. The single occurrence here (mn63:4.17) is the vocative
  singular, which takes `stupid man`; the record's plural rendering, `stupid
  persons`, does not arise in this discourse.

## Re-audit Calls

- Resolved: `avyākata` (undeclared / unrecorded) now has a minor entry,
  `terms/minor/avyakata.json`.
- Resolved: the ten undeclared points themselves (`dasa avyākatavatthūni`)
  now have a formula record, `terms/minor/dasa-avyakatavatthuni.json`.
  Note for the roadmap: the source text of MN 63 lists ten propositions (two
  each on the eternity and finitude of the world, two on the identity of soul
  and body, and four on the Tathāgata's status after death), not fourteen.
  [the roadmap history](../archive/translation-roadmap-history.md) has already been
  corrected to say "ten"; [translation-roadmap.md](../translation-roadmap.md)
  never contained the erroneous count.
- Resolved: `jīva` (soul) and `sarīra` (body, in the specific sense of the
  physical frame paired with `jīva` in this question) now have cross-linked
  minor entries, `terms/minor/jiva.json` and `terms/minor/sarira.json`.
  `Sarīra` is kept distinct from the repository's existing body-language
  around `kāya`.
- Resolved: `salla` (arrow, dart) now has a minor entry,
  `terms/minor/salla.json`, which explicitly keeps this sutta's poisoned-arrow
  image distinct from SN 36.6's two-arrows contrast rather than collapsing
  them into one cross-reference.
- The poisoned-arrow simile names everything the Pali names, in plain English.
  Where a word is rare, the commentary decides it: `saṇhassa` is split bamboo
  (`veṇuvilīvassa`), `bheravassa` is a lion's (`kāḷasīhassa`), and `semhārassa`
  is a monkey's (`makkaṭassa`). The commentary says only that `sithilahanu`,
  literally `loose-jawed`, is the name of a bird; `a stork's` is this edition's
  choice.
- Resolved, then reopened and resolved again: `Bhagavā` in MN 64 was first
  harmonized to `Blessed One` to match this surface. Both surfaces now use
  `the Buddha` under the governed `bhagava` record. See MN 64's notes, Edition
  Status, for the revision log.

## Editorial Presentation

- The main translation is divided into seven sections: `The Setting`,
  `Mālukyaputta's Reflection`, `Mālukyaputta's Challenge`, `Not Promised, Not
  Agreed`, `The Poisoned Arrow`, `Not Dependent On These Views`, and
  `Undeclared And Declared`.
- The ten-point list appears in full every time the discourse gives it,
  including where the Pali abbreviates it with `…pe…`. The bracketed summary
  that used to stand in `Mālukyaputta's Challenge` is gone.
- The `Not Dependent On These Views` section keeps the source's five pairs of
  views, and gives the consequence clause in full after each pair.

## Edition Status

- This companion supports the first stable study edition of the repository's
  MN 63 translation surface.
- All items flagged in the original Re-audit Calls above were resolved in a
  later lexicon-backlog pass: the `avyākata`, `jīva`, `sarīra`, and `salla`
  minor entries; the ten-undeclared-points formula record; the roadmap
  wording correction; and the `Bhagavā` harmonization against MN 64.

## Wording Revision: 2026-12-20

- These changes apply the [December 2026 house term decisions](../house-term-decisions-2026-12.md).
- `brahmacariya` now reads `holy life`, in place of `spiritual life`: what is more holy than to see dissatisfaction and bring it to an end? `Celibate life` stays where the Pali means abstaining from sex. Earlier notes above keep the older wording as history.
- `paṭipadā` now reads `method of practice` everywhere, in place of `path of practice`, `way of practice`, `way leading to`, and `practice leading to`. It is what you do again and again, as often as you remember, once you see the first three noble truths. Where `nirodha` read `cessation` in the four-truths lines, it now reads `quenching`. Earlier notes above keep the older wording as history.

## Source Check and Wording Revision: 2026-12-24

- Every sentence was compared with the Chaṭṭha Saṅgāyana text. The earlier
  version had left out one question, shortened many passages, and changed some
  details. It now says everything the Pali says.
- `Mālukyaputta's Challenge` had ended with a bracketed summary in place of
  four of the five rounds. All five rounds are now given in full, and so are
  his decision to stay or leave, and the exchange about what was and was not
  promised.
- The simile opens again with the question about whether the man who shot the
  arrow is `a ruling noble, a brahmin, a merchant, or a worker`, which had been
  left out.
- The simile's details follow the Pali. The feathers are named as five birds',
  not `some other bird`; the sinew is an ox's, a buffalo's, a lion's, or a
  monkey's, not a deer's; and the arrows include `a razor-tipped one` and
  `an iron one`.
- `He would say:` introduces each of the eleven questions, as `so evaṃ vadeyya`
  does in the Pali.
- `ko santo kaṃ paccācikkhasi` is `who are you, and whom are you giving up?` It
  had been `what promise are you accusing of being broken?` The verb is the one
  in `sikkhaṃ paccakkhāya`, giving up the training. The commentary explains
  that people can only turn away someone they asked, or someone who asked them,
  and neither of the two had asked anything of the other.
- `hīnāyāvattissāmi` is `return to the lower life`. The words `of a layperson`
  were not in the Pali.
- `dhāretha` in the closing instruction is `remember`. It had been
  `understand`.
- `nighātaṃ paññapemi` is `the destruction of these … that I describe`; see
  Governing Decisions. It had been `the ending of these`.
- In the round about whether the world is finite, the VRI text has Mālukyaputta
  ask to be told that it is infinite if the Buddha knows it is finite. Every
  other round repeats the same view, so this is a slip in the printing, and the
  English says `finite` both times.
- `Anāthapiṇḍika's monastery` is lower-case, as in the other texts.

## Readability Review

- Standard: `plain-english-v1`
- Status: `provisional`
- Review: tightened Mālukyaputta's private and spoken challenge; preserved all
  ten undeclared points, the poisoned-arrow inventory, the declared/undeclared
  contrast, the seven-term formula, and intentional repetition.
- Source check, 2026-12-24: complete; every sentence was compared with the VRI
  text, and the changes are listed in the section dated that day. This is not a
  source-fidelity sign-off, which is still pending.
- Automated governance review: complete; the full repository verification
  suite passed on 2026-12-24.
- Human read-aloud usability review: pending. The 2026-11-11 read was for an
  earlier body; the December 2026 `holy life` decision reopened it. The
  2026-12-24 repair changed the text again, so it needs a fresh full read. See
  `reviews/newcomer-review-ledger.json`.
- Newcomer comprehension review: pending.
