# Newcomer Review Workboard

These reviews are optional. Nothing here blocks drafting or publishing, and the
reader no longer shows a `provisional` label. The records stay so that real
review evidence can be kept whenever it exists.

This workboard turns the
[newcomer comprehension protocol](../docs/newcomer-review-protocol.md) into a
handoff-ready queue. The JSON ledger remains authoritative; this page is the
human-readable operating view.

Current state: **0 of 60 newcomer sessions recorded** and **2 of 12 read-aloud
reviews complete**. The read-aloud gates for AN 3.65, SN 12.44, SN 36.6,
SN 22.59, SN 56.11, and MN 19 reopened when the 2026-12-16 rulings changed their wording.
The gates for SN 45.2, AN 11.12, and MN 63 reopened when the December 2026 house
term decisions changed their wording. The gate for AN 8.6 reopened on 2026-12-22, when
`ageing` became `aging`. Each needs a fresh full read. Source-fidelity review is signed off for none of the
twelve cohort texts. SN 36.6 and SN 22.59 were signed off, but the 2026-12-16
`feeling` ruling changed their wording; only the changed lines need
rechecking. The other ten gates are open again: most were edited on the same day they were
signed off, so that sign-off could not be tied to the text now published, and
SN 56.11 and AN 3.65 changed under the 2026-11-08 term rulings. Those two need
only a few lines rechecked; see the
[recheck packet](source-fidelity-recheck-2026-11-08.md) and
[source fidelity](../docs/newcomer-review-protocol.md#source-fidelity).

Reproduce the tally with `python scripts/check_newcomer_reviews.py`; the table
below is written by hand and the ledger is what counts.

## What this queue does and does not block

This queue does not block translation work, and no contributor should stop
drafting while it is empty. A translation is publishable once its automated and
editorial gates pass — source fidelity against the Pali (the VRI Chaṭṭha Saṅgāyana edition; see `docs/source-text-policy.md`), the full
repository suite, the strict example verifier, the rendered accessibility
suite, and the plain-English standard. It is recorded as `provisional` here;
the reader page does not show that status.

What this queue adds is confidence, not permission. Recorded reader evidence is
the only thing that moves a surface from `provisional` to `validated`, and
there is no substitute for it: no inference from page views, no editorial
judgement standing in for a reader, no backfilling from memory. Sessions
accumulate whenever real readers are available, and an empty tally means
exactly what it says — nobody has read these texts under the protocol yet.

## Three-text pilot — do these first

| Text | Public reader page | Read aloud | Newcomers | Passing threshold |
| --- | --- | --- | ---: | ---: |
| AN 2.9 | [What Keeps the World Human](https://timedrapery.github.io/shiny-adventure/suttas/an2-9-cariya-sutta/) | complete | 0/5 | 0/4 |
| SN 36.6 | [One Arrow, Not Two](https://timedrapery.github.io/shiny-adventure/suttas/sn36-6-salla-sutta/) | pending | 0/5 | 0/4 |
| AN 3.65 | [How to Test a Teaching](https://timedrapery.github.io/shiny-adventure/suttas/an3-65-kesamutta-sutta/) | pending | 0/5 | 0/4 |

Use the [printable pilot session sheet](pilot-session-sheet.md) and the
[facilitator guide](facilitator-guide.md), which explains how to run a session
through the reader feedback system and stage its export into this ledger.

The read-aloud column is a separate gate and does not wait on recruitment. It
needs one reviewer and a voice, and all three pilot texts together are about
twenty minutes of reading. Generate a kit with
`python scripts/read_aloud_kit.py --surface sn36_6` and follow
[Read-aloud review](../docs/newcomer-review-protocol.md#read-aloud-review).
Two of the twelve read-aloud reviews are complete. If a text's wording changes,
its read-aloud gate reopens and needs a fresh full read.
Evaluate this pilot before recruiting for the remaining nine texts; all three
pilot texts already carry the reader feedback controls on the public site.

## Remaining First 12

| Text | Public reader page | Read aloud | Newcomers | Passing threshold |
| --- | --- | --- | ---: | ---: |
| SN 45.2 | [Good Friendship Is the Whole Path](https://timedrapery.github.io/shiny-adventure/suttas/sn45-2-upaddha-sutta/) | pending | 0/5 | 0/4 |
| SN 56.17 | [What Ignorance Means](https://timedrapery.github.io/shiny-adventure/suttas/sn56-17-avijja-sutta/) | complete | 0/5 | 0/4 |
| AN 8.6 | [When Life Goes Up and Down](https://timedrapery.github.io/shiny-adventure/suttas/an8-6-dutiyalokadhamma-sutta/) | pending | 0/5 | 0/4 |
| AN 11.12 | [Six Things to Remember Anywhere](https://timedrapery.github.io/shiny-adventure/suttas/an11-12-dutiyamahanama-sutta/) | pending | 0/5 | 0/4 |
| MN 63 | [The Man Struck by a Poisoned Arrow](https://timedrapery.github.io/shiny-adventure/suttas/mn63-culamalukya-sutta/) | pending | 0/5 | 0/4 |
| SN 56.11 | [The First Teaching](https://timedrapery.github.io/shiny-adventure/suttas/sn56-11-dhammacakkappavattana-sutta/) | pending | 0/5 | 0/4 |
| SN 22.59 | [What Is Fit to Call Self?](https://timedrapery.github.io/shiny-adventure/suttas/sn22-59-anattalakkhana-sutta/) | pending | 0/5 | 0/4 |
| MN 19 | [Two Kinds of Thinking](https://timedrapery.github.io/shiny-adventure/suttas/mn19-dvedhavitakka-sutta/) | pending | 0/5 | 0/4 |
| SN 12.44 | [How the World Arises—and Ends](https://timedrapery.github.io/shiny-adventure/suttas/sn12-44-loka-sutta/) | pending | 0/5 | 0/4 |

## Recording a completed session

For each text:

1. Give the participant the public page without translation notes or coaching.
2. Ask the questions in the protocol and record the answers on the session
   sheet.
3. Enter only the anonymous evidence fields in
   `newcomer-review-ledger.json`, including the `body_sha256` of the body the
   participant read.
4. Complete one independent, full read-aloud pass and record hard-to-say or
   hard-to-hear sentences, with the `body_sha256` that was read aloud.
5. Run `python scripts/check_newcomer_reviews.py`.
6. Revise only when evidence shows a recurring problem, update the body hash
   when translation wording changes, and repeat affected reviews. Earlier
   records stay in the ledger as history and stop counting toward the
   threshold; never edit an old record's hash to make it current.

Do not invent, summarize from memory, or backfill participant evidence. Do not
put names, contact details, demographic data, or private recruiting notes in
this repository. Change a surface to `validated` only when the machine check
confirms every required gate.
