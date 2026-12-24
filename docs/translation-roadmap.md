# Translation Roadmap

This page says which suttas to translate next and how to choose them. It
replaces two older roadmaps. Their full audit history, wave by wave, is in
[the roadmap history](archive/translation-roadmap-history.md).

## Where we are

**Wave 21 is complete.** The owner approved its queue on 2026-12-20. Its
citation repair is done, and all eight of its texts are published. Each wave
since Wave 9 has its own execution plan in [the archive](archive/), and the
[Wave 21 execution plan](archive/wave-21-execution-plan.md) cut the orphan
count from 33 to 22. **Wave 22 is complete.** The owner approved the
[Wave 22 execution plan](archive/wave-22-execution-plan.md) on 2026-12-21.
Both its citation batches are done, and
all eight of its texts are published. The uncited count fell from 477 to 415,
and reading set 1 grew from 12 texts to 20. The
[Wave 23 execution plan](archive/wave-23-execution-plan.md) is
complete. The owner approved it on 2026-12-22, and all nine of its items
are done. The uncited count fell from 415 to 308, and six new texts joined the
reader. The [Wave 24 execution plan](archive/wave-24-execution-plan.md) is
complete. The owner approved it on 2026-12-23, and all ten of
its items are done. The uncited count fell from 308 to 210, and seven new
texts joined the reader.

The [Wave 25 execution plan](archive/wave-25-execution-plan.md) is
the latest completed one. The owner approved it on 2026-12-23, and all eleven of its items are done. The
uncited count fell from 210 to 175, and nine new texts joined the reader.

## How we choose the next texts

We choose texts that do the most for the lexicon. A good next text:

- uses word families that the lexicon already governs
- tests distinctions between close terms that could still drift
- fixes the wording of formulas that repeat across texts
- shows the next useful headword, compound, or formula to refine

To find candidates, run:

```bash
python scripts/audit_surface_leverage.py
```

Then apply these lessons from earlier waves:

- **Count orphans, not citations.** An orphan is a governed term whose cited
  texts are all untranslated. A text cited by many records may only repeat
  words that other texts already show.
- **Skip bare lists.** A text of 80 Pali words or fewer is usually just a list.
  A cluster sheet shows a list better than a translation does.
- **Look for dark families.** A term is dark when no translation shows it in
  running text. A family can have few orphans and still be fully dark.
- **Fix missing citations first.** A record can look unshown only because it
  does not cite a text we already translated. A citation costs far less than a
  new translation.
- **Check the source before you queue a text.** In Wave 6, three of five picks
  did not contain the words they were chosen for.

## After each translation

1. Review the headwords, compounds, and formulas the text uses, together.
2. Write the translation and its notes file in one pass.
3. Add a phrase record only when a line repeats or could drift.
4. Update a headword's notes only when the text shows a boundary that applies
   to the whole family.
5. Refresh any map or generated sheet that the text now supports better.
6. Rebuild the indexes and run all the checks.

## Done so far (176 texts)

### Before the roadmap

- `MN 1` Mūlapariyāya Sutta
- `MN 10` Satipaṭṭhāna Sutta
- `MN 18` Madhupindika Sutta
- `MN 19` Dvedhāvitakka Sutta
- `MN 99` Subha Sutta
- `MN 117` Mahācattārīsaka Sutta
- `MN 118` Ānāpānasati Sutta
- `MN 137` Saḷāyatanavibhaṅga Sutta
- `MN 141` Saccavibhaṅga Sutta
- `MN 148` Chachakka Sutta
- `SN 22.59` Anattalakkhaṇa Sutta

### Wave 1: Dense existing support

- `SN 12.2` Paṭiccasamuppāda-vibhaṅga Sutta
- `SN 56.11` Dhammacakkappavattana Sutta
- `DN 2` Sāmaññaphala Sutta
- `MN 2` Sabbāsava Sutta
- `MN 9` Sammādiṭṭhi Sutta

### Wave 2: Distinction-forcing texts

- `MN 44` Cūḷavedalla Sutta
- `MN 64` Mahāmālukya Sutta
- `DN 15` Mahānidāna Sutta
- `SN 22.89` Khemaka Sutta
- `SN 22.48` Khandha Sutta

### Wave 3: Strategic expansion

- `MN 7` Vattha Sutta
- `SN 36.6` Salla Sutta
- `SN 46.51` Āhāra Sutta
- `MN 39` Mahā-Assapura Sutta
- `AN 10.60` Girimānanda Sutta

### Wave 4: Beyond the original roadmap

- `AN 4.113` Patodasutta
- `AN 11.9` Saddhāsutta
- `SN 12.23` Upanisā Sutta
- `SN 35.28` Āditta Sutta
- `MN 38` Mahātaṇhāsaṅkhaya Sutta
- `MN 26` Pāsarāsi Sutta

### Wave 5: Closing source gaps

- `MN 22` Alagaddūpama Sutta
- `SN 12.15` Kaccānagotta Sutta
- `AN 3.65` Kesamutta Sutta (Kālāma Sutta)
- `MN 63` Cūḷamālukya Sutta

### Wave 6: Ungoverned major families

- `SN 12.11` Āhāra Sutta (The Four Nutriments)
- `SN 55.5` Dutiyasāriputta Sutta (The Stream and the Stream-Enterer)
- `AN 6.63` Nibbedhika Sutta (The Penetrating Exposition)
- `SN 12.61` Assutavā Sutta (The Body and the Mind)
- `MN 11` Cūḷasīhanāda Sutta (The Shorter Lion's Roar)

### Wave 7: Dark clusters and orphan majors

- `MN 43` Mahāvedalla Sutta (The Longer Analysis)
- `SN 51.13` Chandasamādhi Sutta (The Four Bases of Power)
- `Iti 44` Nibbānadhātu Sutta (The Two Nibbāna Elements): the first
  Itivuttaka text

### Wave 8: Verified translation queue

- `SN 48.10` Dutiyavibhaṅga Sutta (The Five Faculties)

### Wave 9: Source-verified reader value

- `SN 45.8` Vibhaṅga Sutta (What the Eightfold Path Means): anchors `ariya`
- `SN 12.44` Loka Sutta (How the World Arises—and Ends): anchors `loka`
- `AN 3.88` Tatiyasikkhā Sutta (Three Trainings Cover Everything): anchors
  `adhicitta`
- `Iti 49` Diṭṭhigata Sutta (Taken Over by Views): anchors `pariyuṭṭhāna`

### Wave 10: Portable practice and verified orphans

- `AN 11.12` Dutiyamahānāma Sutta (Six Things to Remember Anywhere)
- `SN 12.20` Paccaya Sutta (Discovered, Not Invented)
- `AN 8.39` Abhisanda Sutta (Eight Streams of Benefit)
- `SN 46.1` Himavanta Sutta (Conduct Is Where Practice Grows)

### Wave 11: Verified anchors after a fresh audit

- `Ud 8.3` Tatiyanibbānapaṭisaṁyutta Sutta (Why There Is a Way Out): the first
  Udāna text; anchors `asaṅkhata-dhātu`
- `SN 22.22` Bhāra Sutta (Putting Down the Burden)
- `Dhp 21-32` Appamādavagga (Heedfulness Is the Path to the Deathless): the
  first Dhammapada and verse text
- `SN 22.26` Assāda Sutta (What the Heaps Offer, and the Way Out)
- `MN 122` Mahāsuññata Sutta (Dwelling in Emptiness)

### Wave 12

- `AN 3.136` Uppāda Sutta (True Whether or Not a Buddha Appears)
- `AN 5.14` Vitthata Sutta (The Five Strengths): anchors `bala`
- `Dhp 273-289` the Maggavagga (The Path)
- `AN 6.19` Maraṇassati Sutta (Recollecting Death, One Breath at a Time)
- `MN 121` Cūḷasuññata Sutta (Emptiness, Step by Step)

### Wave 13

- `Dhp 179-196` the Buddhavagga (The Teaching of the Buddhas)
- `Snp 1.8` Metta Sutta (May All Beings Be Happy): the first Sutta Nipāta text
- `AN 8.41` Saṅkhittūposatha Sutta (Living Like an Arahant for a Day)
- `AN 8.54` Dīghajāṇu Sutta (A Good Life Now and Later)
- `MN 113` Sappurisa Sutta (The Good Person and the Bad Person)

### Wave 14

- `MN 20` Vitakkasaṇṭhāna Sutta (Five Ways to Still a Thought)
- `MN 21` Kakacūpama Sutta (The Simile of the Saw)
- `AN 5.57` Upajjhatthabba Sutta (Five Things to Reflect On Often)
- `SN 56.31` Siṁsapā Sutta (The Handful of Leaves)
- `SN 47.19` Sedaka Sutta (The Acrobats)
- `AN 4.41` Samādhibhāvanā Sutta (Four Ways to Develop Unification of Mind)
- `SN 15.3` Assu Sutta (Tears)
- `AN 8.51` Gotamī Sutta (How the Order of Nuns Began)

### Wave 15

- `Dhp 1-20` Yamakavagga (The Mind Goes First)
- `Dhp 197-208` Sukhavagga (We Live Very Happily)
- `Ud 1.10` Bāhiya Sutta (In the Seen, Only the Seen)
- `SN 35.95` Mālukyaputta Sutta (An Old Monk Asks for a Short Teaching)
- `SN 22.95` Pheṇapiṇḍūpama Sutta (Like a Lump of Foam)
- `AN 4.170` Yuganaddha Sutta (Tranquility and Insight, Yoked Together)
- `Snp 1.1` Uraga Sutta (Like a Snake Shedding Its Skin)
- `DN 21` Sakkapañha Sutta (Where Enmity Comes From)

### Wave 16

- `Dhp 221-234` Kodhavagga (Win Over Anger with Non-Anger)
- `Snp 2.4` Maṅgala Sutta (The Highest Blessings)
- `SN 47.20` Janapadakalyāṇī Sutta (The Bowl of Oil)
- `Iti 27` Mettābhāvanā Sutta (Brighter Than All the Stars)
- `SN 12.65` Nagara Sutta (The Ancient City)
- `MN 62` Mahārāhulovāda Sutta (A Mind Like the Earth)
- `MN 41` Sāleyyaka Sutta (Ten Ways of Acting Well)
- `MN 135` Cūḷakammavibhaṅga Sutta (Heirs to Our Actions)
- `AN 5.161` Āghātapaṭivinaya Sutta (Five Ways to Let Go of Animosity)
- `AN 7.16` Aniccānupassī Sutta (Seven Who Watch Impermanence)
- `AN 3.33` Sāriputta Sutta (No 'I', No 'Mine')
- `AN 4.67` Ahirāja Sutta (Friendliness for the Snakes)
- `SN 48.43` Sāketa Sutta (One Stream or Two)
- `Snp 2.1` Ratana Sutta (The Three Jewels)
- `MN 107` Gaṇakamoggallāna Sutta (One Step at a Time)
- `MN 128` Upakkilesa Sutta (When the Light Fades)
- `Dhp 33-43` Cittavagga (Guarding the Heart)
- `AN 8.53` Saṅkhitta Sutta (Where Does It Lead?)
- `Iti 22` Mettā Sutta (Do Not Be Afraid of Doing Good)
- `Ud 4.1` Meghiya Sutta (Before You Go Off Alone)
- `AN 6.55` Soṇa Sutta (Tuning the Strings)
- `AN 3.100` Loṇakapalla Sutta (A Pinch of Salt)
- `MN 58` Abhayarājakumāra Sutta (True, Helpful, and Well Timed)
- `MN 72` Aggivaccha Sutta (The Fire That Went Out)
- `AN 4.10` Yoga Sutta (The Four Yokes)
- `Dhp 44-59` Pupphavagga (The Scent That Goes Against the Wind)
- `SN 35.23` Sabba Sutta (What Is the All?)
- `AN 4.45` Rohitassa Sutta (The End of the World)
- `SN 3.25` Pabbatūpama Sutta (Mountains Closing In)
- `SN 22.101` Vāsijaṭa Sutta (The Hen and the Adze Handle)
- `MN 24` Rathavinīta Sutta (Seven Relay Chariots)
- `MN 8` Sallekha Sutta (Forty-Four Ways Against the Current)
- `SN 35.24` Pahāna Sutta (Abandoning the All)
- `Ud 5.1` Piyatara Sutta (No One Dearer Than Yourself)
- `SN 47.6` Sakuṇagghi Sutta (The Quail and the Hawk)
- `AN 4.111` Kesi Sutta (The Horse Trainer)
- `AN 3.39` Sukhumāla Sutta (Three Kinds of Pride)
- `SN 22.1` Nakulapitā Sutta (Sick in Body, Not in Heart)
- `MN 27` Cūḷahatthipadopama Sutta (The Elephant's Footprint)
- `MN 77` Mahāsakuludāyi Sutta (Why His Disciples Honor Him)
- `AN 1.49-52` Pabhassara Suttas (The Mind Is Luminous)
- `SN 3.17` Appamāda Sutta (The One Quality That Holds the Rest)
- `AN 10.2` Cetanākaraṇīya Sutta (No Need to Wish)
- `AN 4.62` Ānaṇya Sutta (Four Kinds of Happiness)
- `SN 3.4` Piya Sutta (Who Holds Themselves Dear)
- `AN 5.200` Nissāraṇīya Sutta (Five Ways Out)
- `SN 14.12` Sanidāna Sutta (Put Out the Grass Torch)
- `SN 35.238` Āsīvisopama Sutta (Vipers, Killers, and a Raft)
- `AN 4.55` Samajīvī Sutta (To Meet Again)
- `SN 3.2` Purisa Sutta (Harm from Within)
- `AN 8.38` Sappurisa Sutta (Like a Great Rain Cloud)
- `SN 3.5` Attarakkhita Sutta (Protection from Within)
- `AN 3.79` Gandha Sutta (The Scent That Goes Against the Wind)
- `AN 5.41` Ādiya Sutta (Five Good Uses of Wealth)
- `AN 5.43` Iṭṭha Sutta (Not by Prayer)
- `SN 3.1` Dahara Sutta (Four Not to Look Down On)
- `AN 4.19` Tatiyaagati Sutta (Four Ways Bias Leads Us Wrong)
- `AN 7.6` Vitthatadhana Sutta (Seven Kinds of Wealth)
- `AN 4.37` Aparihāniya Sutta (Four Practices That Keep You From Falling Away)
- `SN 47.7` Makkaṭa Sutta (The Monkey and the Tar Trap)
- `SN 46.2` Kāya Sutta (What the Mind Lives On)
- `SN 22.100` Dutiyagaddulabaddha Sutta (The Dog on a Leash and the Painted Picture)
- `AN 4.99` Sikkhāpada Sutta (Keeping the Precepts and Encouraging Others)
- `Dhp 146-156` Jarāvagga (House-Builder, You Have Been Seen)
- `SN 5.3` Kisāgotamī Sutta (Kisāgotamī and Māra in the Woods)
- `AN 5.121` Gilāna Sutta (Five Things to Keep When You Are Sick)
- `SN 22.54` Bīja Sutta (Five Kinds of Seed)
- `SN 36.31` Nirāmisa Sutta (Worldly and Unworldly Joy)
- `SN 12.51` Parivīmaṃsana Sutta (A Full Inquiry into Dissatisfaction)
- `SN 3.22` Ayyikā Sutta (The King Loses His Grandmother)
- `SN 5.2` Somā Sutta (Somā Answers Māra)
- `Ud 8.8` Visākhā Sutta (Visākhā and the Hundred Dear Ones)
- `AN 5.73` Paṭhamadhammavihārī Sutta (More Than Learning the Dhamma)
- `SN 54.11` Icchānaṅgala Sutta (The Buddha's Three-Month Retreat)
- `Snp 1.11` Vijaya Sutta (Looking at the Body as It Is)
- `SN 22.43` Attadīpa Sutta (Be Your Own Island)
- `SN 44.1` Khemā Sutta (Khemā Teaches the King)
- `MN 123` Acchariyaabbhuta Sutta (The Wonders of the Buddha's Birth)

### Requested directly

- `SN 56.17` Avijjā Sutta (What Ignorance Means)
- `MN 61` Ambalaṭṭhikarāhulovāda Sutta (Advice to Rāhula on Lying)
- `MN 131` Bhaddekaratta Sutta (One Fine Night)
- `SN 22.86` Anurādha Sutta
- `SN 45.2` Upaḍḍha Sutta
- `AN 8.6` Dutiyalokadhamma Sutta
- `MN 119` Kāyagatāsati Sutta
- `AN 2.9` Cariya Sutta
- `AN 3.69` Akusalamūla Sutta
- `AN 4.5` Anusota Sutta
- `SN 1.1` Oghataraṇa Sutta
- `MN 36` Mahāsaccaka Sutta
- `DN 16` Mahāparinibbāna Sutta (The Buddha's Last Days)
- `MN 86` Aṅgulimāla Sutta (The Bandit Who Stopped)
