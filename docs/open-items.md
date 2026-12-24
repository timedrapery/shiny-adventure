# Open Items

The standing editorial rulings, the decisions still waiting, and the next
pieces of work, in one place. Remove an item when it is done and record the
change in `CHANGELOG.md`.

## Standing editorial rulings

- **House terms stay.** Plain-English work changes the sentences around the
  OSF glossary terms, not the terms. `ignorant wanting`, `grasping`,
  `quenching`, `feeling`, `unification of mind`, `putting things
  together`, `heap`, `bhikkhu`, `Bhante`, and `Tathāgata` remain in the
  translations.
- **`mixed feeling` stays** for `adukkhamasukhā vedanā`. `neutral feeling` is
  inaccurate: the third register is still something felt, not an absence of
  feeling. Do not propose `neutral` again.
- **Taṇhā for newcomers** is explained as "wanting something you can't have
  right now". That phrase opens the `ignorant wanting` definition in
  [`includes/glossary.md`](../includes/glossary.md) and is a context rule on
  [`terms/major/tanha.json`](../terms/major/tanha.json). It is not used inside
  a translated sutta, because it cannot carry the compounds or the
  dependent-arising chain.
- **`force of vitality` and `force of life`** (2026-12-16) render
  `āyusaṅkhāra` and `jīvitasaṅkhāra` as a matched pair, in DN 16 and MN 43.
- **`coveting and distress`** (2026-12-16) renders `abhijjhādomanassa`
  everywhere. MN 39 now matches MN 10.
- **`renunciant`** (2026-12-16) renders `samaṇa` on every surface, replacing
  `recluse` and `ascetic`. `ascetic practices` (dhutaṅga) and `wandering
  ascetics` are other words and stay.
- **The friendliness formula has one wording** (2026-12-16): "pervades one
  direction with a heart filled with [X] ... vast, expansive, measureless,
  without enmity and without ill will", from AN 3.65, in AN 3.65, MN 7, MN 43,
  and MN 99. `appamāṇa` is `measureless`; `boundless` stays with `ananta`.
  Record: `terms/minor/mettasahagatena-cetasa-pharitva-viharati.json`.
- **The dependent-arising chain is full sentences** (2026-12-16). Forward
  links read `X is the condition for Y.`; reverse links read `When X
  quenches, Y quenches.` The term records for each link carry the same
  wording.
- **`feeling`** (2026-12-16) renders `vedanā`, replacing `felt experience`.
  The three kinds are `pleasant feeling`, `unpleasant feeling` (replacing
  `painful feeling`), and `mixed feeling`: "I like it", "I don't like it",
  and "I don't know if I like it or not". `asāta` stays `unpleasant`;
  `painful` is kept for bodily pain.
- **Plain English in the translations** (2026-12-16). The support-text rules
  apply to the translations with care: never shorten repetition, never change
  verse, never change house terms, and split or reorder a sentence only when
  the meaning stays the same. A 2026-12-16 audit found 1,384 sentences over
  25 words; almost all are stock formulas, lists, or the repeated units of a
  sutta, and stay whole. The one-off prose sentences that split cleanly were
  split.
- **The four mental themes have one house wording** (2026-12-16), used the
  same way in every text:
  1. `quite secluded from sensuality, secluded from unwholesome dhammas, ...
     the first mental theme, with thinking and pondering, and with rejoicing
     and satisfaction born of seclusion.`
  2. `With the subsiding of thinking and pondering, with inner clarity and
     singleness of mind, ... the second mental theme, without thinking and
     pondering, with rejoicing and satisfaction born of unification.`
  3. `With the fading of rejoicing, ... remain in dynamic balance, remembering
     and clearly knowing, and experience satisfaction in the body. ... the
     third mental theme, of which the noble ones say: 'Someone with dynamic
     balance and remembering lives in satisfaction.'`
  4. `With the abandoning of satisfaction and dissatisfaction, and with the
     earlier ending of gladness and distress, ... the fourth mental theme,
     neither unpleasant nor pleasant, purified by dynamic balance and
     remembering.`
  `check_translation_formula_consistency.py` flags the old variants.
  Updated 2026-12-20: the December 2026 house term decisions change
  `rejoicing` to `joy`, `unification` to `collectedness`, and `singleness of
  mind` to `singleness of heart` inside these formulas.
- **Old GitHub records stay** (2026-12-16). Pull requests #1 to #46 and the
  early workflow runs keep their pre-rewrite details. Recreating the
  repository to clear them is not worth losing Pages, stars, and issues.

## Decisions needed

None open.

## Human review

All 176 surfaces are `provisional`. Against the published bodies the ledger
(`reviews/newcomer-review-ledger.json`) shows 0 of 60 newcomer sessions, 2 of 12
read-aloud reviews (AN 2.9 and SN 56.17; the other ten reopened in December 2026
when their wording or spelling changed), and 0 of 12 source-fidelity sign-offs (SN 36.6 and SN
22.59 reopened 2026-12-16 for a recheck of the changed lines). The automated
checks establish structure and consistency, not accuracy or comprehension.

- Run the three-text newcomer pilot in [`reviews/README.md`](../reviews/README.md).

## Next work

### Translations and reader

1. Wave 21 is complete: the owner approved the
   [Wave 21 execution plan](archive/wave-21-execution-plan.md) on 2026-12-20.
   Its citation repair is done, and all eight of its texts are published. The
   orphan count fell from 33 to 22.
2. Wave 22 is complete: the owner approved the
   [Wave 22 execution plan](archive/wave-22-execution-plan.md) on 2026-12-21.
   Both its citation batches are done, and all eight of its texts are
   published. The uncited count fell from 477 to 415, and reading set 1 grew
   from 12 texts to 20.
3. Wave 23 is complete: the owner approved the
   [Wave 23 execution plan](archive/wave-23-execution-plan.md) on 2026-12-22,
   and ruled that `jarāmaraṇa` is `aging and dying` on every page. All nine
   items are done, and six new texts are published. The uncited count fell
   from 415 to 308.
4. Wave 24 is complete: the owner approved the
   [Wave 24 execution plan](archive/wave-24-execution-plan.md) on 2026-12-23.
   All ten items are done, and seven new texts are published. The uncited
   count fell from 308 to 210, and 83 of those come from later literature.
5. Wave 25 is complete: the owner approved the
   [Wave 25 execution plan](archive/wave-25-execution-plan.md) on 2026-12-23.
   All eleven items are done, and nine new texts are published. The uncited
   count fell from 210 to 175, and 108 of those carry a source note.
   The next step is a Wave 26 audit.

### Tooling

1. `scripts/text_utils.safe_text` escapes every Pali diacritic in reports
   (`abhijjhā`) even on a UTF-8 terminal. Escape only what the output
   stream cannot encode.
