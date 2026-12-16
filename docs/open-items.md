# Open Items

The standing editorial rulings, the decisions still waiting, and the next
pieces of work, in one place. Remove an item when it is done and record the
change in `CHANGELOG.md`.

## Standing editorial rulings

- **House terms stay.** Plain-English work changes the sentences around the
  OSF glossary terms, not the terms. `ignorant wanting`, `taking personally`,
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
- **The dependent-arising chain is full sentences** (2026-12-16). Forward
  links read `X is the condition for Y.`; reverse links read `When X
  quenches, Y quenches.` The term records for each link carry the same
  wording.
- **`feeling`** (2026-12-16) renders `vedanā`, replacing `felt experience`.
  The three kinds are `pleasant feeling`, `unpleasant feeling` (replacing
  `painful feeling`), and `mixed feeling`: "I like it", "I don't like it",
  and "I don't know if I like it or not". `asāta` stays `unpleasant`;
  `painful` is kept for bodily pain.

## Decisions needed

1. **Old GitHub records.** Pull requests #1 to #46 and the workflow runs
   before 2026-11-10 still show commit details from before that day's history
   rewrite. GitHub does not let them be edited. Recreating the repository
   under the same name and pushing the current history is the only way to
   clear them; GitHub Pages then has to be switched back on, and stars,
   watchers, and issues are lost.
2. **The support-text standard and the translations.** The standard in
   [`support-text-standard.md`](support-text-standard.md) is being applied
   across the repository, but the translation bodies were left out for now
   (2026-11-12). Revisit whether any of its rules should apply to them, and
   how, without flattening repetition, verse, or the house terms.

## Human review

All 81 surfaces are `provisional`. Against the published bodies the ledger
(`reviews/newcomer-review-ledger.json`) shows 0 of 60 newcomer sessions, 8 of
12 read-aloud reviews (AN 3.65, SN 12.44, SN 36.6, and SN 22.59 reopened
2026-12-16), and 0 of 12 source-fidelity sign-offs (SN 36.6 and SN 22.59
reopened 2026-12-16 for a recheck of the changed lines). The automated checks establish structure and consistency, not accuracy
or comprehension.

- Run the three-text newcomer pilot in [`reviews/README.md`](../reviews/README.md).
- SN 22.59 and SN 36.6 still carry older sentence patterns
  (`Seeing this, bhikkhus, a learned noble disciple ...`,
  `Being disenchanted, they fade.`) because their bodies hold bound review
  evidence. Bring them into line when their sign-offs are redone, in the same
  sitting.

## Next work

### Translations and reader

1. Make the `Before you read` guides plainer, using the taṇhā definition as the
   model: the plain thing first, the house term second.
2. Write a phrase record for the four-directions friendliness formula and unify
   AN 3.65, MN 7, MN 43, and MN 99 on the AN 3.65 wording.
3. Choose the next translation queue; it needs a fresh audit before any sutta
   is given a position.

### Tooling

1. `scripts/text_utils.safe_text` escapes every Pali diacritic in reports
   (`abhijjhā`) even on a UTF-8 terminal. Escape only what the output
   stream cannot encode.
