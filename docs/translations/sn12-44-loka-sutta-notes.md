# SN 12.44 Translation Notes

This document records the source and editorial decisions for
[SN 12.44: Loka Sutta](sn12-44-loka-sutta.md).

## Source Base

- Primary source: SuttaCentral Bilara Mahāsaṅgīti root text, segment IDs
  `sn12.44:1.1`–`sn12.44:5.12`.
- Canonical reader source: <https://suttacentral.net/sn12.44/pli/ms>.
- Cross-check: SuttaCentral's published Bhikkhu Sujato segmentation was used
  to confirm the source boundary and the scope of each peyyāla. Its wording
  was not used as the governing English surface.
- Source check, 2026-12-24: the Pali text of SN 12.44 in the Chaṭṭha Saṅgāyana
  edition (VRI, Saṃyuttanikāya, Nidānavaggapāḷi), read through
  `scripts/vri_source.py`. 172 Pali words.
- Control surfaces: the six-door contact formulas in MN 148, the governed
  dependent-arising sequence in SN 12.2, and the experiential use of `loka`
  recorded in SN 12.15.
- The discourse has about 182 Pali words after front matter is excluded. Much
  of its repeated structure is represented by peyyāla abbreviations.

## Governing Decisions

- **`loka` is `world`.** The term keeps its stable headword rendering rather
  than `universe`. In this discourse the world arises through a sense organ,
  its object, the corresponding knowing, contact, feeling, and the
  dependent-arising sequence. The translation therefore treats it as the
  lived field of conditioned experience, not as a cosmological creation or
  the physical destruction of a planet.
- **`samudaya` is `arises` here.** Its governed alternate `arising` fits a
  passage about dynamic emergence better than the four-truth label `origin`.
  The question `lokassa samudayo` becomes the direct, ordinary-English `how
  does the world arise?`
- **`atthaṅgama` is `ends`.** The Pali word can describe disappearance or a
  setting like the sun. `Ends` is the clearest contemporary verb here and
  remains distinct from the linked `nirodha` terms, which keep `quenching`.
- **The six sense doors follow the established sense-field controls.** `rūpa`
  is `visible forms`; sounds, smells, and tastes remain ordinary English;
  `phoṭṭhabba` takes its plainer governed alternate `touchable` in `touchable
  things`; and `dhamma` takes its reader-facing sense-object rendering
  `ideas`. The six corresponding `viññāṇa` compounds are `eye-knowing`
  through `mind-knowing`.
- **`tiṇṇaṁ saṅgati phasso` remains `the meeting of the three is contact`.**
  The three are the sense organ, its object, and the corresponding knowing.
  The wording stays concrete and reuses the existing sense-contact control
  passage rather than replacing contact with a vague mental event.
- **The causal tail keeps the governed dependent-arising vocabulary.**
  `vedanā` is `feeling`, `taṇhā` is `ignorant wanting`, `upādāna` is
  `grasping`, `bhava` is `becoming`, and `jāti` is `birth`.
- **Fading and quenching remain separate.** `tassāyeva taṇhāya
  asesavirāganirodhā` is `When that very ignorant wanting completely fades and
  quenches`. This keeps `virāga` and `nirodha` audible as two linked
  movements rather than flattening both into generic cessation language.
- **The final chain uses `quenches` consistently.** Each link is a full
  sentence, `When X quenches, Y quenches.` (ruling of 2026-12-16). This makes
  the relation between ignorant wanting, the downstream links, and the
  whole heap of dissatisfaction visible without rotating between `ending`,
  `cessation`, and `quenching` inside one formula. `Ends` is reserved for the
  discourse's framing word `atthaṅgama`.

## Peyyāla Handling

The source prints the eye sequence in full, abbreviates the ear, nose, tongue,
and body sequences, then prints the mind sequence in full. It uses the same
structure on the ending side.

This edition gives all six sequences in full in both halves, from the meeting
of the three to `sorrow, lamentation, dissatisfaction, distress, and despair`.
No causal link is added or removed.

Until 2026-12-24 this edition named the six sense doors and then printed their
shared sequence once in each half. The standing rule is never to shorten
repetition, so the sequence now follows from each door.

## Practice Clarifications

- The discourse begins at live sensory contact. It does not claim that a
  single sensory event mechanically produces a universe. It shows how a world
  of involvement and dissatisfaction develops when contact conditions feeling,
  wanting, grasping, and the rest of the chain.
- The ending side does not require the senses or their objects to disappear.
  The same eye, visible forms, and eye-knowing are stated again. The change
  occurs when ignorant wanting completely fades and quenches, so the links
  built from grasping at experience no longer continue.
- The repetition across all six doors prevents a narrowly visual reading.
  Thoughts and ideas enter through the mind-and-dhammas case just as sights,
  sounds, smells, tastes, and touches enter through the bodily senses.

## Source Check and Wording Revision: 2026-12-24

- Every sentence was compared with the Chaṭṭha Saṅgāyana text. The wording of
  the links did not change.
- The whole sequence now follows from each of the six sense doors, in both
  halves. See Peyyāla Handling above.
- The questions and answers are full sentences, with the Buddha's form of
  address: `And how, bhikkhus, does the world arise?` and
  `This, bhikkhus, is how the world arises.`, and the same for `end`.

## Readability Review

- Standard: `plain-english-v1`
- Status: `provisional`
- Source-fidelity review: pending. A sign-off dated 2026-08-25 could not be tied
  to the published body and no longer counts; see
  `reviews/newcomer-review-ledger.json`.
- Source check, 2026-12-24: complete; every sentence was compared with the VRI
  text, and the changes are listed in the section dated that day. This is not a
  source-fidelity sign-off, which is still pending.
- Automated governance review: complete; the full repository suite passed on
  2026-12-24.
- Human read-aloud usability review: pending. The earlier read was for an
  earlier body; the 2026-12-16 dependent-arising ruling reopened it. The
  2026-12-24 repair changed the text again, so it needs a fresh full read. See
  `reviews/newcomer-review-ledger.json`.
- Newcomer comprehension review: pending.

This surface remains provisional until the human reviews are recorded.

## Wave 9 Role

SN 12.44 is the second Wave 9 surface. It directly anchors the stable but
previously orphaned major term `loka` in a short discourse that joins the
reader's dependent-arising and sense-contact pathways.
