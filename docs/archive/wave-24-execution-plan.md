# Wave 24 Execution Plan

This is the working plan for the next translation wave. It follows the
[Wave 23 execution plan](wave-23-execution-plan.md), which is complete, and is
written from a fresh audit run on 2026-12-23.

Status: approved by the owner on 2026-12-23. Complete on 2026-12-23: all ten
queue items are done.

## Baseline

- 160 governed translation surfaces
- 1,162 governed term records: 832 anchored by a translated surface, 22
  orphaned, and 308 that cite no sutta
- Example sources: 1,051 checked, 0 failed, 72 inconclusive

## What This Audit Found

This audit compared the 308 uncited records with the Pali of every published
page, and with 4,107 discourses in the VRI text of DN, MN, SN, AN, Ud, Iti,
and Snp. The Dhammapada was searched separately. A match needs the Pali word
in the source and, for a published page, the record's English on the page.

- **54 records are already shown, with the same wording.** They are people
  (Ānanda, Sāriputta, Rāhula, Pasenadi, and 15 others), family and society
  (mother, father, son, friend, messenger), and plain nouns (door, town,
  meal, assembly). Other matches were false: `okāsa` in DN 2 means permission, and
  `gāmakathā` is not `gāmaka`. The first count was 56. Checking each quote
  moved three records to the next group and brought `asurakāya` in.
- **About 27 records are shown, but the page says something else.** `sudda` is
  "laborer" in the record and "workers" in SN 3.25. `dhammaniyāma` is "lawful
  patterning" in the record and "the regularity of the pattern" in SN 12.20
  and AN 3.136.
- **Two records disagree with the house word for `pīti`.** The house word is
  "joy", and MN 118 says "unworldly joy". `āmisa-pīti` and `nirāmisa-pīti`
  still say "delight".
- **About 75 records name ideas from later literature:** the conditional
  relations, the insight knowledges, the mind-door set, the paired qualities
  of mind and body, and the Mahāyāna terms. Most of these words are not in
  the discourses at all, so no translation can show them.

## Queue

1. **Citation repair: the 54 records that agree.** No page changes.
   **Done 2026-12-23.** The uncited count is 254.
2. **AN 4.99, Sikkhāpada Sutta.** 241 Pali words. Four people: one keeps the five precepts but
   does not encourage others, one encourages others but does not keep them,
   one does neither, one does both. Shows the precept on intoxicants. Set 1,
   the smallest set.
   **Published 2026-12-23** as "Keeping the Precepts and Encouraging Others".
3. **Dhp 146-156, Jarāvagga.** 125 Pali words. "House-builder, you
   have been seen." Shows `gahakāraka`. Set 2.
   **Published 2026-12-23** as "House-Builder, You Have Been Seen".
4. **Drift repair: the records that disagree, and the two `pīti` records.** The record changes to match the page.
   **Done 2026-12-23.** 28 records are cited, 25 of them with new wording. The
   uncited count is 224. `jhaya` is now `jhāyī`. The word `amacca` was not
   changed, because no page settles it.
5. **SN 5.3, Kisāgotamī Sutta.** 140 Pali words. Māra tries to frighten Kisāgotamī as she sits
   alone in the forest. The first text here from the nuns' collection. Set 2.
   **Published 2026-12-23** as "Kisāgotamī and Māra in the Woods".
6. **AN 5.121, Gilāna Sutta.** 102 Pali words. The Buddha visits the sick room and names
   five things that a sick bhikkhu should not lose. Shows recognition of
   death, recognition of the repulsiveness of food, and contemplation of the
   unattractive. Set 3.
   **Published 2026-12-23** as "Five Things to Keep When You Are Sick".
7. **SN 22.54, Bīja Sutta.** 213 Pali words. Five kinds of seed need earth and water, and
   knowing needs a place to stand. Shows the form, feeling, recognition, and
   knowing elements. Set 4.
   **Published 2026-12-23** as "Five Kinds of Seed".
8. **SN 36.31, Nirāmisa Sutta.** 463 Pali words. Worldly, unworldly, and more unworldly joy,
   satisfaction, balance, and release. Shows `āmisa-pīti`, `āmisa-sukha`, and
   `nirāmisa-pīti`. Set 5.
   **Published 2026-12-23** as "Worldly and Unworldly Joy".
9. **SN 12.51, Parivīmaṃsana Sutta.** 688 Pali words. A full inquiry back through dependent
   arising, with the three kinds of constructing: beneficial, harmful, and
   imperturbable. Set 5. Corrects the headword `aneñjābhisaṅkhāra` to
   `āneñjābhisaṅkhāra`.
   **Published 2026-12-23** as "A Full Inquiry into Dissatisfaction".
10. **Source notes for the later-literature records.** Each of about 75 gets
    one line that says where the term comes from. They stay uncited, but the
    audit counts them apart, so they no longer look like missing work.
    **Done 2026-12-23.** 83 records have the note, in `authority_basis`.

Expected result: 167 texts. The uncited count falls from 308 to about 210, and
about 75 of those carry a source note. The 22 orphans stay.

Result: 167 texts. The uncited count fell from 308 to 210. Of those, 83 come
from later literature and have no sutta to cite.

## Decision From The Owner

**`visaya`: change the record from "domain" to "territory".** SN 47.6 uses
`gocara` and `visaya` side by side and already says "range" and "territory".
The owner approved this on 2026-12-23.

## Off The Queue, And Why

- AN 5.56, AN 4.93, SN 22.3, SN 22.87, AN 7.49: good texts for a later wave,
  but each shows few new terms for its length or repeats an item above.
- AN 4.133: the only home of three records, but it is a bare list.
- DN 1, DN 14, DN 33: deferred on length.
- MN 123: waiting for a decision on `bodhisattva`.
- `jhaya`: the headword is not a form found in the text. `jhāyī` is the
  likely word. Correct it in item 4 after checking its related records.

## Packet Required for Every Sutta

As in Wave 23: the translation, its notes, a reader introduction, a registry
entry, the term records it shows, the status lines, and a changelog entry.

## Validation Gates

As in Wave 23: the strict source verifier reports 0 failed, the strict site
build passes, and `scripts/run_checks.py` passes.
