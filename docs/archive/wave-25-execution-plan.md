# Wave 25 Execution Plan

This is the plan for the next translation wave. It follows the
[Wave 24 execution plan](wave-24-execution-plan.md), which is complete, and is
written from a fresh audit run on 2026-12-23.

Status: approved by the owner on 2026-12-23, with the `tadaṅga` change.
Complete on 2026-12-23: all eleven queue items are done.

## Baseline

- 167 governed translation surfaces, in five reading sets of 23, 47, 41, 29,
  and 27 texts
- 1,162 governed term records: 930 anchored by a translated surface, 22
  orphaned, and 210 that cite no sutta
- Of those 210, 83 have a later-literature note, so 127 need work
- Example sources: 1,149 checked, 0 failed, 74 unresolved

## What The Audit Found

- **Citation repair is nearly finished.** Few of the 127 records match a page
  as they stand.
- **Many headwords are not the form that the suttas use.** The record says
  `anusāsanā`, and the texts say `anusāsanī`. The record says
  `aṭṭhalokadhamma`, and AN 8.6 says `aṭṭha lokadhammā`. A search for the
  headword finds nothing, although a published page shows the word.
- **Some records are single words from the later analysis of conditions**, such
  as `vigata` and `samanantara`. Others are procedures from the Vinaya.
- **No short text shows many new records.** The best ones show one or two.
  Texts are now chosen first for readers, and then for the records.

## The Queue

1. **Headword and wording repair.** About 25 records that a published page can
   show once the headword or the English is right. Each one is checked against
   the Pali before it changes. Examples: `anusāsanī`, `aṭṭha lokadhammā`,
   `santuṭṭhi`, `anottappa` (MN 8), `kammanta` as work (MN 39), and
   `antevāsin` as apprentice (SN 47.19).
   **Done 2026-12-23.** 26 records are cited, and four headwords follow
   the texts. The uncited count is 184. `Antevāsin` is `student`, from MN 36,
   and `santuṭṭhi` already had its own record, so `santosa` stays as it is.
2. **SN 3.22, Ayyikā Sutta.** 175 Pali words. King Pasenadi's grandmother has
   died. The Buddha says that all beings die, and that their actions go with
   them. Shows `puñña-kamma`. Set 1.
   **Published 2026-12-23** as "The King Loses His Grandmother".
3. **SN 5.2, Somā Sutta.** 143 Pali words. Māra says that a woman cannot reach
   this goal. Somā asks what being a woman has to do with it. Shows
   `itthibhāva`. Set 2.
   **Published 2026-12-23** as "Somā Answers Māra".
4. **Ud 8.8, Visākhā Sutta.** 339 Pali words. Visākhā comes with wet hair and
   wet clothes, because her grandchild has died. Shows Visākhā. Set 2.
   **Published 2026-12-23** as "Visākhā and the Hundred Dear Ones".
5. **AN 5.73, Paṭhamadhammavihārī Sutta.** 229 Pali words. Learning, teaching,
   reciting, and thinking are not yet living by the Dhamma. Shows `pariyatti`
   and `cetosamatha`. Set 3.
   **Published 2026-12-23** as "More Than Learning the Dhamma".
6. **SN 54.11, Icchānaṅgala Sutta.** 204 Pali words. The Buddha spends a
   three-month retreat with remembering of breathing. Shows `brahmavihāra`.
   Set 3.
   **Published 2026-12-23** as "The Buddha's Three-Month Retreat".
7. **Snp 1.11, Vijaya Sutta.** 159 Pali words. Verses that look at the body
   without its decoration. Shows `matthaluṅga`. Set 3.
   **Published 2026-12-23** as "Looking at the Body as It Is".
8. **SN 22.43, Attadīpa Sutta.** 269 Pali words. Be your own island. Shows
   `tadaṅga`. Set 4.
   **Published 2026-12-23** as "Be Your Own Island".
9. **SN 44.1, Khemā Sutta.** 1,171 Pali words, the one long text. The bhikkhuni
   Khemā answers King Pasenadi about a Tathāgata after death. Shows Khemā.
   Set 5.
   **Published 2026-12-23** as "Khemā Teaches the King".
10. **MN 123, Acchariyaabbhuta Sutta.** 1,203 Pali words, a second long text.
    Ānanda tells the wonders around the birth of the one intent on awakening.
    The Buddha adds one more: he knows feelings, recognitions, and thoughts as
    they arise, stay, and end. Shows `bodhisatta`. Set 5.
    **Published 2026-12-23** as "The Wonders of the Buddha's Birth".
11. **Source notes for the Vinaya and Abhidhamma records.** About 25 records
    get the same kind of note as in Wave 24.
    **Done 2026-12-23.** 25 records have the note, in `authority_basis`.

Expected result: 176 texts. The uncited count falls from 210 to about 176, and
about 108 of those carry a source note. The orphan count falls from 22 to 21.
The exact numbers come from the quote checks in items 1 and 11.

Result: 176 texts. The uncited count fell from 210 to 175, and 108 of those carry
a source note. The orphan count fell from 22 to 21.

## Decision From The Owner

**`bodhisatta` is "the one intent on awakening".** The Pali word goes in the
notes. The owner decided this on 2026-12-23. It agrees with SN 12.65, which
says "still unawakened but intent on awakening". Item 10 changes the record
`bodhisattva` to match, and MN 123 is no longer on hold.

## Second Decision From The Owner

- **`tadaṅga`.** Approved with the plan on 2026-12-23. The record says "cutting off by replacement", which is the
  sense in the later manuals. In SN 22.43 it describes someone who is quenched
  in that one respect. The proposal is to put the sutta sense first and keep
  the later sense as an alternative.

## Off The Queue, And Why

- SN 5.5, AN 5.34, Ud 5.3, SN 22.87: good texts for the next wave. Each shows
  one new record.
- MN 152, MN 29, MN 142: one new record each, and all are long.
- AN 9.10, AN 2.80, AN 4.133: bare lists.
- DN 1, DN 33: deferred on length.

## Packet Required for Every Sutta

As in Wave 24: the translation, its notes, a reader introduction, a registry
entry, the term records it shows, the status lines, and a changelog entry.

## Validation Gates

As in Wave 24: the strict source verifier reports 0 failed, the strict site
build passes, and `scripts/run_checks.py` passes.
