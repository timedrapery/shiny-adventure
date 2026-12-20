# AN 5.57 Translation Notes

These notes record the source base, house decisions, source-audit calls, and
readability status that govern the
[AN 5.57 translation](an5-57-upajjhatthabba-sutta.md).

## Source Base

- Primary source: the Pali text of AN 5.57 in the Chaṭṭha Saṅgāyana edition
  (VRI, Aṅguttaranikāya, Pañcakanipātapāḷi), read through
  `scripts/vri_source.py`. 802 Pali words.
- The VRI edition titles it `Abhiṇhapaccavekkhitabbaṭhānasuttaṁ`, "the
  discourse on facts to be reflected on often". Other editions call it the
  Upajjhatthabba Sutta. The repository uses the better-known name for the
  file and title and records the VRI title here.
- The discourse has no opening setting. It begins with the Buddha's words,
  as many Aṅguttara discourses do, and the translation adds none.
- Every repetition is printed in full in the source and is translated in
  full.
- It closes with five verses. They are rendered as verse, in the Buddha's
  voice, as in AN 4.5. `sattamaṁ` is `The seventh discourse is finished.`,
  following AN 4.5's `The fifth discourse is finished.`

## Governing Decisions

- `ṭhāna` is `fact`. `abhiṇhaṁ paccavekkhitabbāni` is `should be reflected on
  often`: `paccavekkhaṇa` is `reflection` (its record).
- `itthiyā vā purisena vā gahaṭṭhena vā pabbajitena vā` is `whether by a
  woman or a man, by a householder or a renunciant`. `pabbajita` is
  `renunciant` (its record).
- `jarādhamma`, `byādhidhamma`, and `maraṇadhamma` are `subject to ageing`,
  `subject to illness`, and `subject to death`. `ageing` follows MN 26 and
  the `jarāmaraṇa` record's `ageing and dying`. `anatīta` is `have not gone
  beyond`.
- `sabbehi me piyehi manāpehi nānābhāvo vinābhāvo` is `I will be parted and
  separated from all that is dear and loved`, the wording DN 16 uses for the
  same phrase.
- `kamma` is `action` (its record). The ownership formula `kammassakomhi,
  kammadāyādo kammayoni kammabandhu kammapaṭisaraṇo` is `I am the owner of my
  actions, heir to my actions, born of my actions, related to my actions, and
  my actions are my refuge`. `kammassakatā` is `ownership of action` (its
  record). `kalyāṇaṁ vā pāpakaṁ vā` is `good or bad`.
- `mada` is `intoxication`. Its record gives `arrogant intoxication` for the
  bare headword; here each `mada` is bound to its object (`yobbanamada`,
  `ārogyamada`, `jīvitamada`), so the translation reads `intoxication with
  youth`, `with health`, `with life`. This is document-local.
- `duccarita` is `bad conduct` (its record), by body, by speech, and by mind.
  `manasā` is `by mind`.
- `chandarāga` is `desire and passion` (its record). `yena rāgena rattā` is
  `Inflamed by that passion`: `rāga` keeps its record's `passion`.
- `sabbaso vā pahīyati tanu vā pana hoti` is `is either abandoned entirely or
  grows thin`.
- `ariyasāvaka` is `noble disciple` (its record). `paṭisañcikkhati` is
  `considers`.
- `yāvatā sattānaṁ āgati gati cuti upapatti` is `Wherever beings come and go,
  pass away and reappear`. `satta` is `being` (its record).
- `maggo sañjāyati` is `the path is born`. `magga` is `path` (its record).
  `āsevati bhāveti bahulīkaroti` is `pursue ... develop ... keep developing`,
  following SN 45.2's `develops` / `keeps developing`.
- `saṁyojana` is `fetter` and `anusaya` `underlying tendency` (their records).
  `byantīhonti` is `are ended`.
- In the verses: `puthujjana` is `ordinary person`; `nirupadhi` is `free of
  supports`, keeping `upadhi` as `support`; `nekkhamma` is `renunciation`;
  `khema` is `security`, as in the corpus's `supreme security from the yoke`;
  `brahmacariya` is `the spiritual life`. `ussāha` is `zeal`, kept apart
  from `vīriya`, `energy`. `kāmāni` is `sensual pleasures`, as in AN 4.5's
  verses; the headword `kāma` stays `sensuality`.

## Practice Clarifications

- The five reflections are for everyone. The text says so in every line:
  women and men, householders and renunciants.
- Each reflection has a target. Ageing works on the pride of youth, illness
  on the pride of health, death on the pride of being alive, separation on
  desire and passion for loved ones, and ownership of action on bad conduct
  itself.
- The second half turns the reflection outward. Seeing that every being
  shares these facts is what makes the path arise. In the verses the same
  seeing removes the disgust an ordinary person feels at ageing, illness, and
  death.

## Wording Revision: 2026-12-20

- These changes apply the [December 2026 house term decisions](../house-term-decisions-2026-12.md).
- `brahmacariya` now reads `holy life`, in place of `spiritual life`: what is more holy than to see dissatisfaction and bring it to an end? `Celibate life` stays where the Pali means abstaining from sex. Earlier notes above keep the older wording as history.

## Readability Review

- Standard: `plain-english-v1`
- Status: `provisional`
- Source check: drafted against the VRI text; every sentence of the
  discourse and its verses is rendered.
- Automated governance review: complete; the full repository suite passed on
  2026-12-16.
- Human read-aloud usability review: optional, not recorded.
- Newcomer comprehension review: optional, not recorded.

## Wave 14 Role

AN 5.57 is the third Wave 14 queue item. It was chosen for reader value: the
five reflections are among the most widely recited passages in the canon. It
follows AN 8.6 in reading set 2.
