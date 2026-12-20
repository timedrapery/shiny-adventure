# Documentation Guide

This folder holds the repository's editorial, structural, and workflow
reference material. Use this page as the main index instead of opening files
at random.

## What This Guide Covers

Use this page to answer three questions quickly:

- where live policy actually lives
- which document governs the task in front of you
- which files are reference-only outputs rather than source material

## File Naming

Docs in `docs/` use lowercase-kebab-case filenames.

Examples:

- `documentation-guide.md`
- `osf-editorial-authority.md`
- `knowledge-seeing-understanding-cluster-map.md`

This keeps links predictable across platforms and simplifies repository
automation.

## Start Here

If you are new to the project, read these first:

1. [`../README.md`](../README.md)
2. [`project-overview.md`](project-overview.md)
3. [`architecture.md`](architecture.md)
4. [`development-guide.md`](development-guide.md)
5. [`usage.md`](usage.md)

Then move into the editorial rules that govern live term data:

6. [`../TERMINOLOGY_PRINCIPLES.md`](../TERMINOLOGY_PRINCIPLES.md)
7. [`../STYLE_GUIDE.md`](../STYLE_GUIDE.md)
8. [`MODERN_ENGLISH_POLICY.md`](MODERN_ENGLISH_POLICY.md)
9. [`VOICE_STANDARD.md`](VOICE_STANDARD.md)
10. [`PLAIN_ENGLISH_STANDARD.md`](PLAIN_ENGLISH_STANDARD.md)
10. [`osf-editorial-authority.md`](osf-editorial-authority.md)
11. [`data-dictionary.md`](data-dictionary.md)
12. [`term-entry-standard.md`](term-entry-standard.md)
13. [`tag-status-vocabulary.md`](tag-status-vocabulary.md)

If you are starting from raw source text rather than revising existing live
entries, also read:

14. [`candidate-term-workflow.md`](candidate-term-workflow.md)
15. [`../candidates/README.md`](../candidates/README.md)

## Quick Paths

- New contributor: [`../README.md`](../README.md) -> [`project-overview.md`](project-overview.md) -> [`development-guide.md`](development-guide.md) -> [`../CONTRIBUTING.md`](../CONTRIBUTING.md)
- Editing a live term entry: [`../terms/README.md`](../terms/README.md) -> [`data-dictionary.md`](data-dictionary.md) -> [`term-entry-standard.md`](term-entry-standard.md) -> [`../STYLE_GUIDE.md`](../STYLE_GUIDE.md)
- Working from raw source text: [`candidate-term-workflow.md`](candidate-term-workflow.md) -> [`../candidates/README.md`](../candidates/README.md)
- Reviewing generated reference material: [`generated/generated-docs-guide.md`](generated/generated-docs-guide.md)
- Changing tooling or tests: [`development-guide.md`](development-guide.md) -> [`../scripts/README.md`](../scripts/README.md)

## Source of Truth vs. Reference Output

Use these layers deliberately:

- live policy: `terms/major/` and `terms/minor/`
- normative guidance: top-level governance docs and rule docs in `docs/`
- intake evidence: `candidates/`
- generated reference material: `docs/generated/`

Generated docs help translators and reviewers navigate the repository, but they
do not override live term records or normative policy docs.

## By Task

### Understand the Repository

- [`project-overview.md`](project-overview.md): scope, entry model, and design intent
- [`architecture.md`](architecture.md): how terms, schema, scripts, tests, and review layers fit together
- [`reader-feedback-system.md`](reader-feedback-system.md): how reader feedback is collected, tied to passages and terms, reviewed, and staged as evidence
- [`reader-feedback-plan.md`](reader-feedback-plan.md): the design decisions behind the feedback system
- [`../README.md`](../README.md): public-facing overview and quick-start path
- [`../terms/README.md`](../terms/README.md): how the live lexicon is laid out on disk
- [`../candidates/README.md`](../candidates/README.md): what belongs in intake versus the live lexicon

### Set Up and Run Checks

- [`reader-hosting.md`](reader-hosting.md): Brickwall styling, reader domain setup, and publication checks

- [`development-guide.md`](development-guide.md): local setup, edit loop, and targeted test runs
- [`usage.md`](usage.md): task-based command recipes
- [`../scripts/README.md`](../scripts/README.md): script-by-script CLI index

### Work With Translation Surfaces

- [`translations/translation-documents.md`](translations/translation-documents.md): index of shareable translation pairs
- [`translation-roadmap.md`](translation-roadmap.md): which suttas to translate next, how to choose them, and what is done
- [`archive/translation-roadmap-history.md`](archive/translation-roadmap-history.md): the full audit history of earlier waves
- [`wave-16-execution-plan.md`](archive/wave-16-execution-plan.md): Wave 16 queue and validation gates (active)
- [`wave-15-execution-plan.md`](archive/wave-15-execution-plan.md), [`wave-14-execution-plan.md`](archive/wave-14-execution-plan.md), [`wave-13-execution-plan.md`](archive/wave-13-execution-plan.md), [`wave-12-execution-plan.md`](archive/wave-12-execution-plan.md), [`wave-11-execution-plan.md`](archive/wave-11-execution-plan.md), [`wave-10-execution-plan.md`](archive/wave-10-execution-plan.md), and [`wave-9-execution-plan.md`](archive/wave-9-execution-plan.md): superseded records of completed waves, kept for their source findings
- [`first-wave-sutta-translation-prep.md`](first-wave-sutta-translation-prep.md): operational prep packet for completed first-wave translation surfaces
- [`asava-method-sequence-sheet.md`](asava-method-sequence-sheet.md): control sheet for the `MN 2` outflow-method sequence
- [`tanha-origin-formula-sheet.md`](tanha-origin-formula-sheet.md): control sheet for the `SN 56.11` taṇhā-definition line
- [`first-jhana-entry-sheet.md`](first-jhana-entry-sheet.md): control sheet for the first-jhāna entry sequence used by `DN 2` and linked live translations
- [`generated/next-sutta-priority-table.md`](generated/next-sutta-priority-table.md): generated queue table and live orphan counts, written by `scripts/next_sutta_priority_report.py`
- [`mn1-mn18-mn148-linked-surface-brief.md`](mn1-mn18-mn148-linked-surface-brief.md): linked control brief for recognition, proliferation, selfing, taking personally, identity, and de-appropriation across MN 1, MN 18, and MN 148
- [`practice-text-surface-map.md`](practice-text-surface-map.md): shared MN 10 / MN 118 practice control lines
- [`sensory-response-surface-map.md`](sensory-response-surface-map.md): shared MN 137 / MN 148 feeling-domain control lines

### Edit Term Records Safely

- [`data-dictionary.md`](data-dictionary.md): field meanings
- [`term-entry-standard.md`](term-entry-standard.md): what good major and minor entries should contain
- [`tag-status-vocabulary.md`](tag-status-vocabulary.md): permitted tag and status language
- [`MODERN_ENGLISH_POLICY.md`](MODERN_ENGLISH_POLICY.md): modern-English register rules and anti-translationese guidance
- [`VOICE_STANDARD.md`](VOICE_STANDARD.md): default sentence patterns for notes, context rules, examples, and contributor docs
- [`PLAIN_ENGLISH_STANDARD.md`](PLAIN_ENGLISH_STANDARD.md): the neutral readability and source-fidelity standard for running translation text
- [`support-text-standard.md`](support-text-standard.md): sentence, voice, and wording rules for reader introductions, guides, and glossary definitions, drawn from Simplified Technical English principles
- [`plain-english-rollout-plan.md`](plain-english-rollout-plan.md): the active plan for applying that standard across the corpus, with current state and deferred decisions
- [`reader-architecture.md`](reader-architecture.md): how the public reading edition is generated from the governed corpus, what is authoritative, and how to add a surface or a reader introduction
- [`headword-compound-formula-policy.md`](headword-compound-formula-policy.md): when policy belongs on a headword versus a compound or formula
- [`drift-risk-terms.md`](drift-risk-terms.md): doctrinal terms most likely to destabilize translation choices
- [`translation-drift-checker.md`](translation-drift-checker.md): what `check_translation_drift.py` flags and why
- [`dukkha-nirodha-scope.md`](dukkha-nirodha-scope.md): the SN 22.86 scope principle behind practice-facing records
- [`awakening-factors-faculties-strengths-cluster-map.md`](awakening-factors-faculties-strengths-cluster-map.md): the `bojjhaṅga` / `indriya` / `bala` interface

### Review Editorial Decisions

- [`editorial-review-checklist.md`](editorial-review-checklist.md): merge and promotion gate
- [`review-status-model.md`](review-status-model.md): how major entries move from draft to reviewed to stable
- [`decision-record-template.md`](decision-record-template.md): lightweight structure for major decisions that should not live only in commit history
- [`house-term-decisions-2026-12.md`](house-term-decisions-2026-12.md): the editor's plain-English meanings for the most common Dhamma terms, the page wording that follows, and the plan to apply it
- [`osf-editorial-authority.md`](osf-editorial-authority.md): authority order for source conflicts and house decisions
- [`review-lifecycle-hardening-plan.md`](review-lifecycle-hardening-plan.md): how review gates protect human evidence through the newcomer pilot

### Work in Bulk or Expand Coverage

- [`bulk-editing-playbook.md`](bulk-editing-playbook.md): safe operating pattern for large edit batches
- [`candidate-term-workflow.md`](candidate-term-workflow.md): intake and review flow for proposed terms
- [`translation-workflow-plan.md`](translation-workflow-plan.md): current editorial sequencing and roadmap
- [`wave-16-execution-plan.md`](archive/wave-16-execution-plan.md): the latest wave plan
- [`translation-roadmap.md`](translation-roadmap.md): which suttas to translate next, how to choose them, and what is done
- [`archive/translation-roadmap-history.md`](archive/translation-roadmap-history.md): the full audit history of earlier waves
- [`expansion-batch-001.md`](archive/expansion-batch-001.md): concrete expansion batch reference
- [`lexicon-expansion-plan-500.md`](lexicon-expansion-plan-500.md): larger-scale planning note

### Source Profiles

- [`osf-glossary-profile.md`](osf-glossary-profile.md)
- [`what-is-and-is-not-the-path-profile.md`](what-is-and-is-not-the-path-profile.md)
- [`dhammarato-quotes-profile.md`](dhammarato-quotes-profile.md)
- [`dhammarato-chanting-profile.md`](dhammarato-chanting-profile.md)
- [`dhammarato-talk-transcripts-profile.md`](dhammarato-talk-transcripts-profile.md)
- [`buddhadasa-usage-profile.md`](buddhadasa-usage-profile.md)
- [`idappaccayata-practical-talk-profile.md`](idappaccayata-practical-talk-profile.md)
- [`punnaji-usage-profile.md`](punnaji-usage-profile.md)
- [`hillside-nyanamoli-usage-profile.md`](hillside-nyanamoli-usage-profile.md)

These profiles support notes, context rules, alternates, and authority reasoning. They do not override house policy on their own unless the repository explicitly says they do.

### Current State

- [`source-text-policy.md`](source-text-policy.md): which Pali edition the source checks read, and why SuttaCentral content is not used
- [`open-items.md`](open-items.md): standing editorial rulings, decisions still waiting, and next work
- [`repository-review-2026-03.md`](archive/repository-review-2026-03.md): structural review snapshot from 2026-03 (archived)

### Generated Reference Material

- [`generated/generated-docs-guide.md`](generated/generated-docs-guide.md): what generated docs are for and what they are not
- [`health-dashboard.md`](health-dashboard.md): what the coverage, drift, review-queue, and failure-history numbers mean
- [`generated/major-term-index.md`](generated/major-term-index.md): human navigation for `terms/major/`
- [`generated/minor-term-index.md`](generated/minor-term-index.md): human navigation for `terms/minor/`

## Document Types

Use the docs set in layers:

- normative policy docs: repository rules that govern live data
- workflow docs: how contributors and scripts operate on that data
- source profiles: named authority and comparison material used in notes and provenance
- planning docs: backlog, sequencing, and review notes
- generated docs: reference outputs derived from live policy

Generated docs are useful reference material, but they do not override live
term data or normative policy docs.

## Practical Workflow

When editing or adding a term:

1. Confirm the project-level translation rule in [`../TERMINOLOGY_PRINCIPLES.md`](../TERMINOLOGY_PRINCIPLES.md).
2. Check wording expectations in [`../STYLE_GUIDE.md`](../STYLE_GUIDE.md).
3. Confirm field semantics in [`data-dictionary.md`](data-dictionary.md).
4. Draft against [`term-entry-standard.md`](term-entry-standard.md).
5. Validate and lint before committing.

The normal full-suite command is:

```bash
python scripts/run_checks.py
```

For targeted local checking, see [`usage.md`](usage.md).

## Key Directories Outside `docs/`

Some important navigation surfaces live outside this directory:

- [`../terms/README.md`](../terms/README.md): live lexicon layout and navigation
- [`../candidates/README.md`](../candidates/README.md): review-first intake layer
- [`../scripts/README.md`](../scripts/README.md): script-by-script command index

## External Source Profiles

When an outside source or author strongly influences a rendering decision:

1. Add the rendering first as an alternate or source-specific context rule.
2. Mention the source influence explicitly in `notes` or `authority_basis`.
3. Prefer a small number of named source profiles over silent drift.
4. Only replace `preferred_translation` when the repository has made a deliberate editorial decision to do so.

The OSF glossary and named OSF books are internal house sources, not outside-source profiles.
