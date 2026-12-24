#!/usr/bin/env python3
"""Generate the next-sutta priority table from the live corpus.

`docs/generated/next-sutta-priority-table.md` used to be written by hand into
`docs/generated/`, where nothing regenerated it. It went stale the moment the
corpus moved: by 2026-09-13 it still reported 61 surfaces and 101 orphans
against an actual 64 and 91, and still listed a finished text as queue item 1.

Everything numeric here is now derived from `terms/` and the surface registry,
so `scripts/check_generated_docs.py` fails when the committed file drifts. The
queue itself is editorial and stays in `QUEUE` below, next to the reader
metadata it belongs with.

The Pali word counts in `QUEUE` are recorded rather than computed. Word counts
come from the VRI edition in `.vri-cache`, which is gitignored, so computing
them here would make the generated file differ between a machine that has
fetched the VRI books and one that has not.
"""

from __future__ import annotations

import argparse
import textwrap
from dataclasses import dataclass
from pathlib import Path

try:
    from scripts.audit_surface_leverage import (
        build_leverage,
        load_entries,
        covered_refs,
        translated_suttas,
    )
except ModuleNotFoundError:
    from audit_surface_leverage import (
        build_leverage,
        load_entries,
        covered_refs,
        translated_suttas,
    )


REPO_ROOT = Path(__file__).resolve().parent.parent
TERMS_DIR = REPO_ROOT / "terms"
OUTPUT_DIR = REPO_ROOT / "docs" / "generated"


@dataclass(frozen=True)
class QueueItem:
    """One row of the queue, in the order it is worked.

    `position` is display text only. `published` is the fact the tests check,
    so a row cannot drift out of step with the corpus by being relabelled.
    """

    position: str
    sutta: str
    pali_title: str
    pali_words: int
    orphan_anchor: str
    value: str
    published: bool = False


# Waves 10 to 23, as committed in their docs/archive execution plans. Keep the two in step.
# Earlier waves' completed items stay listed: the table is the corpus's queue
# history, and dropping finished rows would hide what each wave actually cost.
QUEUE: tuple[QueueItem, ...] = (
    QueueItem(
        "wave 10", "AN 11.12", "Dutiyamahānāma", 367, "—",
        "published 2026-08-25; six verified recollection anchors for daily life",
        published=True,
    ),
    QueueItem(
        "wave 10", "SN 12.20", "Paccaya", 355, "—",
        "published 2026-08-27; anchored four of five ranked orphan signals, not five",
        published=True,
    ),
    QueueItem(
        "wave 10", "AN 8.39", "Abhisanda", 268, "—",
        "published 2026-09-13; both ranked orphan signals anchored, plus `dāna`, `saraṇa`, `saṅgha`",
        published=True,
    ),
    QueueItem(
        "wave 10", "SN 46.1", "Himavanta", 125, "—",
        "published 2026-09-13; closed Wave 10; its one ranked orphan signal was a phrase the discourse does not contain",
        published=True,
    ),
    QueueItem(
        "wave 11", "Dhp 21-32", "Appamādavagga", 124, "`appamāda`",
        "published 2026-11-09; anchors `appamāda` and `amatapada`, and settles Dhammapada and verse framing",
        published=True,
    ),
    QueueItem(
        "wave 11", "Ud 8.3", "Tatiyanibbānapaṭisaṁyutta", 84, "—",
        "published 2026-09-13; anchors `asaṅkhata-dhātu`, and settles the Udāna framing formula",
        published=True,
    ),
    QueueItem(
        "wave 11", "SN 22.22", "Bhāra", 108, "—",
        "published 2026-11-08; anchors the burden formula, and records the `puggalo tissa vacanīyaṁ` crux in the notes without settling it",
        published=True,
    ),
    QueueItem(
        "wave 11", "SN 22.26", "Assāda", 223, "—",
        "published 2026-11-09; anchors the gratification, danger, and escape formula for the five heaps",
        published=True,
    ),
    QueueItem(
        "wave 11", "MN 122", "Mahāsuññata", 1547, "—",
        "published 2026-11-09; anchors `appicchatā` and `asaṁsagga` through the ten topics of talk",
        published=True,
    ),
    QueueItem(
        "wave 12", "AN 3.136", "Uppāda", 94, "—",
        "published 2026-11-09; the three characteristics as a law that holds whether or not Tathāgatas arise; anchors all three formula lines",
        published=True,
    ),
    QueueItem(
        "wave 12", "AN 5.14", "Vitthata", 181, "`bala`",
        "published 2026-11-09; names and defines the five strengths, anchoring `bala` and the five strength records",
        published=True,
    ),
    QueueItem(
        "wave 12", "Dhp 273-289", "Maggavagga", 209, "—",
        "published 2026-11-09; the Path chapter, with verses 277 to 279 in AN 3.136's formula wording",
        published=True,
    ),
    QueueItem(
        "wave 12", "AN 6.19", "Maraṇassati", 487, "—",
        "published 2026-11-09; recollection of death sorted into heedless and heedful; anchors `maraṇassati`",
        published=True,
    ),
    QueueItem(
        "wave 12", "MN 121", "Cūḷasuññata", 995, "—",
        "published 2026-11-09; the gradual entry into emptiness, with the emptiness-cluster citation pass",
        published=True,
    ),
    QueueItem(
        "wave 13", "Dhp 179-196", "Buddhavagga", 210, "—",
        "published 2026-11-09; the Buddha chapter, with verses 183 to 185; anchors `khanti`",
        published=True,
    ),
    QueueItem(
        "wave 13", "Snp 1.8", "Karaṇīyamettā", 134, "—",
        "published 2026-11-09; friendliness for all beings; the first Sutta Nipāta surface",
        published=True,
    ),
    QueueItem(
        "wave 13", "AN 8.41", "Saṅkhittūposatha", 337, "—",
        "published 2026-11-09; the eight factors of the observance day; anchors `uposatha`",
        published=True,
    ),
    QueueItem(
        "wave 13", "AN 8.54", "Dīghajāṇu", 626, "—",
        "published 2026-11-09; welfare here and now and in the future, for a householder; anchors `pāpamitta`",
        published=True,
    ),
    QueueItem(
        "wave 13", "MN 113", "Sappurisa", 1448, "—",
        "published 2026-11-09; the good person and the bad person; anchors `asappurisadhamma`; replaced AN 1.49-52",
        published=True,
    ),
    QueueItem(
        "wave 14", "MN 20", "Vitakkasaṇṭhāna", 876, "—",
        "published 2026-12-16; five ways to deal with unwanted thoughts; the companion to MN 19",
        published=True,
    ),
    QueueItem(
        "wave 14", "MN 21", "Kakacūpama", 1965, "—",
        "published 2026-12-16; the saw simile; friendliness under attack, in the house friendliness formula",
        published=True,
    ),
    QueueItem(
        "wave 14", "AN 5.57", "Upajjhatthabba", 802, "—",
        "published 2026-12-16; the five things to reflect on often",
        published=True,
    ),
    QueueItem(
        "wave 14", "SN 56.31", "Siṁsapā", 146, "—",
        "published 2026-12-17; the handful of leaves",
        published=True,
    ),
    QueueItem(
        "wave 14", "SN 47.19", "Sedaka", 193, "—",
        "published 2026-12-17; the acrobats; guarding oneself guards others",
        published=True,
    ),
    QueueItem(
        "wave 14", "AN 4.41", "Samādhibhāvanā", 231, "—",
        "published 2026-12-17; four developments of unification of mind, in the house mental-theme wording",
        published=True,
    ),
    QueueItem(
        "wave 14", "SN 15.3", "Assu", 183, "—",
        "published 2026-12-17; tears and the oceans; anchors `saṁsāra`",
        published=True,
    ),
    QueueItem(
        "wave 14", "AN 8.51", "Gotamī", 893, "—",
        "published 2026-12-17; the founding of the nuns' order; anchors `bhikkhunī`",
        published=True,
    ),
    QueueItem(
        "wave 15", "Dhp 1-20", "Yamakavagga", 274, "—",
        "published 2026-12-17; the Pairs: the mind goes first, and enmity ends only through non-enmity",
        published=True,
    ),
    QueueItem(
        "wave 15", "Dhp 197-208", "Sukhavagga", 133, "—",
        "published 2026-12-17; the Happiness chapter; chapter context for `santi` and Dhp 203",
        published=True,
    ),
    QueueItem(
        "wave 15", "Ud 1.10", "Bāhiya", 592, "—",
        "published 2026-12-17; in the seen only the seen; reader value",
        published=True,
    ),
    QueueItem(
        "wave 15", "SN 35.95", "Mālukyaputta", 807, "—",
        "published 2026-12-17; the same instruction for an older monk; the companion to Ud 1.10",
        published=True,
    ),
    QueueItem(
        "wave 15", "SN 22.95", "Pheṇapiṇḍūpama", 465, "—",
        "published 2026-12-17; the five heaps as foam, bubble, mirage, plantain, and magic trick",
        published=True,
    ),
    QueueItem(
        "wave 15", "AN 4.170", "Yuganaddha", 211, "—",
        "published 2026-12-18; four ways calm and insight work together; tests `samatha` and `vipassanā`",
        published=True,
    ),
    QueueItem(
        "wave 15", "Snp 1.1", "Uraga", 242, "—",
        "published 2026-12-18; letting go like a snake sheds its skin; the second Sutta Nipāta surface",
        published=True,
    ),
    QueueItem(
        "wave 15", "DN 21", "Sakkapañha", 3216, "—",
        "published 2026-12-18; Sakka's questions; anchors `issā`",
        published=True,
    ),
    QueueItem(
        "wave 16", "Dhp 221-234", "Kodhavagga", 160, "—",
        "published 2026-12-18; the Anger chapter; pairs with DN 21 and MN 21",
        published=True,
    ),
    QueueItem(
        "wave 16", "Snp 2.4", "Maṅgala", 162, "—",
        "published 2026-12-18; the highest blessings; the third Sutta Nipāta surface",
        published=True,
    ),
    QueueItem(
        "wave 16", "SN 47.20", "Janapadakalyāṇī", 163, "—",
        "published 2026-12-18; the bowl of oil; remembering under pressure",
        published=True,
    ),
    QueueItem(
        "wave 16", "Iti 27", "Mettābhāvanā", 255, "—",
        "published 2026-12-18; friendliness outshines every other benefit",
        published=True,
    ),
    QueueItem(
        "wave 16", "SN 12.65", "Nagara", 546, "—",
        "published 2026-12-18; the ancient path to a lost city; how the Buddha found dependent arising",
        published=True,
    ),
    QueueItem(
        "wave 16", "MN 62", "Mahārāhulovāda", 1169, "—",
        "published 2026-12-19; advice to Rāhula: the elements, the five meditations, and the breath",
        published=True,
    ),
    QueueItem(
        "wave 16", "MN 41", "Sāleyyaka", 1295, "—",
        "published 2026-12-19; the ten wholesome and ten unwholesome courses of action",
        published=True,
    ),
    QueueItem(
        "wave 16", "MN 135", "Cūḷakammavibhaṅga", 1450, "—",
        "published 2026-12-20; why people's lives differ; the kamma text newcomers ask for",
        published=True,
    ),
    QueueItem(
        "wave 17", "AN 5.161", "Paṭhamaāghātapaṭivinaya", 110, "—",
        "published 2026-12-20; five ways of removing animosity",
        published=True,
    ),
    QueueItem(
        "wave 17", "AN 7.16", "Aniccānupassī", 133, "—",
        "published 2026-12-20; seven people worthy of gifts; anchors `aniccānupassanā`",
        published=True,
    ),
    QueueItem(
        "wave 17", "AN 3.33", "Sāriputta", 164, "—",
        "published 2026-12-20; no I-making, mine-making, or conceit; the Udaya verse",
        published=True,
    ),
    QueueItem(
        "wave 17", "AN 4.67", "Ahirāja", 213, "—",
        "published 2026-12-20; friendliness toward snakes and a protection verse; anchors `paritta`",
        published=True,
    ),
    QueueItem(
        "wave 17", "SN 48.43", "Sāketa", 308, "—",
        "published 2026-12-20; the faculties are the strengths; anchors `indriyabala`",
        published=True,
    ),
    QueueItem(
        "wave 17", "Snp 2.1", "Ratana", 346, "—",
        "published 2026-12-20; the Jewel verses; Dhamma, Saṅgha, and `nibbāna` in verse",
        published=True,
    ),
    QueueItem(
        "wave 17", "MN 107", "Gaṇakamoggallāna", 1117, "—",
        "published 2026-12-20; the gradual training, step by step",
        published=True,
    ),
    QueueItem(
        "wave 17", "MN 128", "Upakkilesa", 2244, "—",
        "published 2026-12-20; the quarrel at Kosambī and the defilements of collectedness",
        published=True,
    ),
    QueueItem(
        "wave 18", "Dhp 33-43", "Cittavagga", 111, "—",
        "published 2026-12-20; the heart chapter: hard to guard, made straight by the wise",
        published=True,
    ),
    QueueItem(
        "wave 18", "AN 8.53", "Saṅkhitta (Gotamī)", 149, "—",
        "published 2026-12-20; eight tests for what is and is not the Dhamma",
        published=True,
    ),
    QueueItem(
        "wave 18", "Iti 22", "Mettā", 161, "—",
        "published 2026-12-20; do not be afraid of merit; seven years of friendliness",
        published=True,
    ),
    QueueItem(
        "wave 18", "Ud 4.1", "Meghiya", 763, "—",
        "published 2026-12-20; five things that ripen release of heart, starting with a good friend",
        published=True,
    ),
    QueueItem(
        "wave 18", "AN 6.55", "Soṇa", 817, "—",
        "published 2026-12-20; the lute simile: energy neither too tight nor too loose",
        published=True,
    ),
    QueueItem(
        "wave 18", "AN 3.100", "Loṇakapalla", 822, "—",
        "published 2026-12-20; the salt crystal: the same action weighs differently",
        published=True,
    ),
    QueueItem(
        "wave 18", "MN 58", "Abhayarājakumāra", 960, "—",
        "published 2026-12-20; what speech to use, and when",
        published=True,
    ),
    QueueItem(
        "wave 18", "MN 72", "Aggivaccha", 1516, "—",
        "published 2026-12-20; the fire that has gone out; questions set aside",
        published=True,
    ),
    QueueItem(
        "wave 19", "AN 4.10", "Yoga", 434, "—",
        "published 2026-12-20; the four yokes and release from them; anchors five orphans",
        published=True,
    ),
    QueueItem(
        "wave 19", "Dhp 44-59", "Pupphavagga", 180, "—",
        "published 2026-12-20; the flowers chapter: the bee and the scent of virtue",
        published=True,
    ),
    QueueItem(
        "wave 19", "SN 35.23", "Sabba", 65, "—",
        "published 2026-12-20; what is the all: the six senses and their objects",
        published=True,
    ),
    QueueItem(
        "wave 19", "AN 4.45", "Rohitassa", 294, "—",
        "published 2026-12-20; the end of the world is in this fathom-long body",
        published=True,
    ),
    QueueItem(
        "wave 19", "SN 3.25", "Pabbatūpama", 393, "—",
        "published 2026-12-20; four mountains closing in: aging and death",
        published=True,
    ),
    QueueItem(
        "wave 19", "SN 22.101", "Vāsijaṭa", 487, "—",
        "published 2026-12-20; the hen and the adze handle: unseen progress",
        published=True,
    ),
    QueueItem(
        "wave 19", "MN 24", "Rathavinīta", 1266, "—",
        "published 2026-12-20; seven purifications as relay chariots",
        published=True,
    ),
    QueueItem(
        "wave 19", "MN 8", "Sallekha", 1471, "—",
        "published 2026-12-20; effacement: forty-four ways of wearing down",
        published=True,
    ),
    QueueItem(
        "wave 20", "SN 35.24", "Pahāna", 105, "—",
        "published 2026-12-20; giving up the all; the sequel to SN 35.23",
        published=True,
    ),
    QueueItem(
        "wave 20", "Ud 5.1", "Piyatara", 168, "—",
        "published 2026-12-20; no one is dearer than oneself; reading set 1",
        published=True,
    ),
    QueueItem(
        "wave 20", "SN 47.6", "Sakuṇagghi", 274, "—",
        "published 2026-12-20; the quail and the hawk: your own ground",
        published=True,
    ),
    QueueItem(
        "wave 20", "AN 4.111", "Kesi", 340, "—",
        "published 2026-12-20; the horse trainer: gentle, harsh, or both",
        published=True,
    ),
    QueueItem(
        "wave 20", "AN 3.39", "Sukhumāla", 426, "—",
        "published 2026-12-20; the three intoxications; reading set 1",
        published=True,
    ),
    QueueItem(
        "wave 20", "SN 22.1", "Nakulapitā", 761, "—",
        "published 2026-12-20; ill in body, not ill in mind",
        published=True,
    ),
    QueueItem(
        "wave 20", "MN 27", "Cūḷahatthipadopama", 1793, "—",
        "published 2026-12-20; the elephant's footprint: the gradual training",
        published=True,
    ),
    QueueItem(
        "wave 20", "MN 77", "Mahāsakuludāyi", 4351, "—",
        "published 2026-12-20; methods of practice, with the ten kasiṇas; anchors nine orphans",
        published=True,
    ),
    QueueItem(
        "wave 21", "AN 1.49-52", "Pabhassara", 55, "—",
        "published 2026-12-20; the luminous mind; anchors `pabhassara-citta`",
        published=True,
    ),
    QueueItem(
        "wave 21", "SN 3.17", "Appamāda", 133, "—",
        "published 2026-12-20; heedfulness holds all good qualities; reading set 1",
        published=True,
    ),
    QueueItem(
        "wave 21", "AN 10.2", "Cetanākaraṇīya", 195, "—",
        "published 2026-12-20; each good quality leads to the next; anchors `dhammatā`",
        published=True,
    ),
    QueueItem(
        "wave 21", "AN 4.62", "Ānaṇya", 204, "—",
        "published 2026-12-20; four kinds of happiness for a householder; reading set 1",
        published=True,
    ),
    QueueItem(
        "wave 21", "SN 3.4", "Piya", 281, "—",
        "published 2026-12-20; who holds themselves dear; reading set 1",
        published=True,
    ),
    QueueItem(
        "wave 21", "AN 5.200", "Nissāraṇīya", 317, "—",
        "published 2026-12-20; five elements of escape; anchors `nissaraṇa-dhātu`",
        published=True,
    ),
    QueueItem(
        "wave 21", "SN 14.12", "Sanidāna", 365, "—",
        "published 2026-12-20; thoughts arise from a source; anchors `kāma-dhātu`",
        published=True,
    ),
    QueueItem(
        "wave 21", "SN 35.238", "Āsīvisopama", 519, "—",
        "published 2026-12-20; the vipers and the raft; anchors the four floods",
        published=True,
    ),
    QueueItem(
        "wave 22", "AN 4.55", "Samajīvī", 170, "—",
        "published 2026-12-21; a couple who wish to meet again; reading set 1",
        published=True,
    ),
    QueueItem(
        "wave 22", "SN 3.2", "Purisa", 106, "—",
        "published 2026-12-21; greed, hatred, and delusion harm from within; reading set 1",
        published=True,
    ),
    QueueItem(
        "wave 22", "AN 8.38", "Sappurisa", 158, "—",
        "published 2026-12-21; a good person is like a rain cloud; reading set 1",
        published=True,
    ),
    QueueItem(
        "wave 22", "SN 3.5", "Attarakkhita", 224, "—",
        "published 2026-12-21; who protects themselves; reading set 1",
        published=True,
    ),
    QueueItem(
        "wave 22", "AN 3.79", "Gandha", 267, "—",
        "published 2026-12-21; the scent that goes against the wind; reading set 1",
        published=True,
    ),
    QueueItem(
        "wave 22", "AN 5.41", "Ādiya", 291, "—",
        "published 2026-12-21; five good uses of wealth; reading set 1",
        published=True,
    ),
    QueueItem(
        "wave 22", "AN 5.43", "Iṭṭha", 307, "—",
        "published 2026-12-21; what is wished for is not won by prayer; reading set 1",
        published=True,
    ),
    QueueItem(
        "wave 22", "SN 3.1", "Dahara", 365, "—",
        "published 2026-12-21; four things not to look down on; reading set 1",
        published=True,
    ),
    QueueItem(
        "wave 24", "AN 4.99", "Sikkhāpada", 241, "—",
        "published 2026-12-23; keeping the five precepts and encouraging others; reading set 1",
        published=True,
    ),
    QueueItem(
        "wave 24", "Dhp 146-156", "Jarāvagga", 125, "—",
        "published 2026-12-23; the old age chapter and the house-builder; reading set 2",
        published=True,
    ),
    QueueItem(
        "wave 24", "SN 5.3", "Kisāgotamī", 140, "—",
        "published 2026-12-23; the first text from the nuns' collection; reading set 2",
        published=True,
    ),
    QueueItem(
        "wave 24", "AN 5.121", "Gilāna", 102, "—",
        "published 2026-12-23; five things to keep in the sick room; reading set 3",
        published=True,
    ),
    QueueItem(
        "wave 24", "SN 22.54", "Bīja", 213, "—",
        "published 2026-12-23; five kinds of seed and what knowing stands on; reading set 4",
        published=True,
    ),
    QueueItem(
        "wave 24", "SN 36.31", "Nirāmisa", 463, "—",
        "published 2026-12-23; worldly and unworldly joy; reading set 5",
        published=True,
    ),
    QueueItem(
        "wave 24", "SN 12.51", "Parivīmaṃsana", 688, "—",
        "published 2026-12-23; a full inquiry back through dependent arising; reading set 5",
        published=True,
    ),
    QueueItem(
        "wave 25", "SN 3.22", "Ayyikā", 175, "—",
        "published 2026-12-23; King Pasenadi grieves for his grandmother; reading set 1",
        published=True,
    ),
    QueueItem(
        "wave 25", "SN 5.2", "Somā", 143, "—",
        "published 2026-12-23; what being a woman has to do with the goal; reading set 2",
        published=True,
    ),
    QueueItem(
        "wave 25", "Ud 8.8", "Visākhā", 339, "—",
        "published 2026-12-23; a hundred dear ones; reading set 2",
        published=True,
    ),
    QueueItem(
        "wave 25", "AN 5.73", "Paṭhamadhammavihārī", 229, "—",
        "published 2026-12-23; learning is not yet living by the Dhamma; reading set 3",
        published=True,
    ),
    QueueItem(
        "wave 25", "SN 54.11", "Icchānaṅgala", 204, "—",
        "published 2026-12-23; a three-month retreat with the breath; reading set 3",
        published=True,
    ),
    QueueItem(
        "wave 25", "Snp 1.11", "Vijaya", 159, "—",
        "published 2026-12-23; verses on the body as it is; reading set 3",
        published=True,
    ),
    QueueItem(
        "wave 25", "SN 22.43", "Attadīpa", 269, "—",
        "published 2026-12-23; be your own island; reading set 4",
        published=True,
    ),
    QueueItem(
        "wave 25", "SN 44.1", "Khemā", 1171, "—",
        "published 2026-12-23; a bhikkhuni teaches the king; reading set 5",
        published=True,
    ),
    QueueItem(
        "wave 25", "MN 123", "Acchariyaabbhuta", 1203, "—",
        "published 2026-12-23; the wonders around the birth; reading set 5",
        published=True,
    ),
)

METHOD_NOTES: tuple[str, ...] = (
    "Wave 25 repairs headwords that the suttas do not use in that form, and "
    "then adds nine texts. Few records are left that one short text can show, "
    "so the texts are chosen first for readers.",
    "Every claimed word was counted in the VRI root text on 2026-12-23 "
    "before the item was given a position.",
)


def load_terms() -> list[dict[str, object]]:
    """The term records this report is derived from.

    Named `load_terms` because `scripts/check_generated_docs.py` requires a
    generator to expose `OUTPUT_DIR`, `load_terms()`, and `write_outputs()`.
    """
    return load_entries(TERMS_DIR)


def build_report(terms: list[dict[str, object]]) -> dict[str, int]:
    """Corpus-wide counts, computed the same way the leverage audit computes them."""
    translated = translated_suttas()
    cited = [entry for entry in terms if entry["refs"]]
    orphans = [
        entry for entry in cited if not (set(entry["refs"]) & covered_refs(translated))
    ]
    leverage = build_leverage(terms, translated)
    orphan_majors = {
        name
        for row in leverage.values()
        for name in row.orphan_majors
    }
    return {
        "surfaces": len(translated),
        "records": len(terms),
        "cited": len(cited),
        "anchored": len(cited) - len(orphans),
        "orphans": len(orphans),
        "orphan_majors": len(orphan_majors),
    }


def render_table(report: dict[str, int]) -> str:
    lines = [
        "# Next Sutta Priority Table",
        "",
        "Generated by `scripts/next_sutta_priority_report.py`. Do not edit this",
        "file by hand; change the script or the live term data instead.",
        "",
    ]
    lines += textwrap.wrap(
        f"The corpus has {report['records']:,} term records and "
        f"{report['surfaces']} translation surfaces. Of {report['cited']} cited "
        f"records, {report['anchored']} are anchored by a translated surface and "
        f"{report['orphans']} are orphaned; {report['orphan_majors']} of those "
        "orphans are major terms.",
        width=78,
        break_long_words=False,
        break_on_hyphens=False,
    )
    lines += [
        "",
        "Use the [Wave 25 execution plan](../archive/wave-25-execution-plan.md) for the",
        "active queue, validation, and handoff gates, and the",
        "[roadmap history](../archive/translation-roadmap-history.md) for historical method notes.",
        "",
        "| Queue | Sutta | Pali length | Orphan major | Reader and policy value |",
        "| ---: | --- | ---: | --- | --- |",
    ]
    for item in QUEUE:
        lines.append(
            f"| {item.position} | `{item.sutta}` {item.pali_title} "
            f"| {item.pali_words} words | {item.orphan_anchor} | {item.value} |"
        )
    lines.append("")
    if any(not item.published for item in QUEUE):
        lines += [
            "After the last queue item, run a fresh audit rather than extending",
            "this ranking. Every wave so far has found leverage signals that were",
            "wrong until they were checked against the source.",
        ]
    else:
        lines += [
            "**Every item in this queue is published, and there is no next item.**",
            "The next translation task is to run a fresh audit and build a new",
            "queue from it. Do not extend this ranking: it was computed against a",
            "61-surface corpus, and every wave so far has found leverage signals",
            "that were wrong until they were checked against the source.",
        ]
    lines.append("")
    lines += [f"- {note}" for note in METHOD_NOTES]
    lines += [
        "",
        "Reproduce the numbers:",
        "",
        "```bash",
        "python scripts/audit_surface_leverage.py --top 20",
        "python scripts/verify_example_sources.py --strict --top 30",
        "```",
    ]
    return "\n".join(lines)


def write_outputs(terms: list[dict[str, object]]) -> list[Path]:
    """Render the table into OUTPUT_DIR.

    `scripts/check_generated_docs.py` calls this with OUTPUT_DIR pointed at a
    temporary directory and compares the result against the committed file, so
    everything written here has to be a pure function of repository content.
    """
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    path = OUTPUT_DIR / "next-sutta-priority-table.md"
    content = render_table(build_report(terms))
    path.write_text(content + ("" if content.endswith("\n") else "\n"), encoding="utf-8")
    return [path]


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--write",
        action="store_true",
        help="Write the generated table under docs/generated/ instead of printing it.",
    )
    args = parser.parse_args()

    terms = load_terms()
    if args.write:
        for path in write_outputs(terms):
            print(f"Wrote {path.relative_to(REPO_ROOT).as_posix()}")
        return 0
    print(render_table(build_report(terms)))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
