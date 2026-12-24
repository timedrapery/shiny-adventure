# Open Sangha Foundation Pali Translation Lexicon

[![CI](https://github.com/timedrapery/shiny-adventure/actions/workflows/ci.yml/badge.svg)](https://github.com/timedrapery/shiny-adventure/actions/workflows/ci.yml)
[![Code: MIT](https://img.shields.io/badge/code-MIT-green.svg)](LICENSE)
[![Content: CC BY-NC-SA 4.0](https://img.shields.io/badge/content-CC%20BY--NC--SA%204.0-lightgrey.svg)](LICENSE-CONTENT.md)

Structured Pali-to-English translation infrastructure for early Buddhist translation work.
This repository stores translation policy as versioned data so term decisions stay explicit, reviewable, machine-checkable, and stable across texts.

**[Read the public sutta edition](https://readings.brickwallunlimited.com/)** —
176 early Buddhist discourses in clear, common English, with newcomer guidance,
reading times, and visible term definitions.

The reader now uses the Brickwall Unlimited visual design.
See [reader hosting](docs/reader-hosting.md) for the custom-domain setup and presentation files.

New here:

1. Read [docs/project-overview.md](docs/project-overview.md) for the operating model.
2. Use [docs/documentation-guide.md](docs/documentation-guide.md) as the main map of the docs set.
3. Read [docs/development-guide.md](docs/development-guide.md) and [CONTRIBUTING.md](CONTRIBUTING.md) before editing live data.
4. If you are working from raw source text rather than refining existing entries, start with [candidates/README.md](candidates/README.md) instead of writing directly into `terms/`.

## What This Repository Does

- encodes term decisions in schema-validated JSON records
- distinguishes major rule-bearing entries from lighter minor entries
- records preferred renderings, governed exceptions, rationale, and provenance
- runs lint, drift, coverage, and health checks in local workflows and CI
- supports candidate intake and review before promotion into the live lexicon

## What This Repository Is Not

- a generic dictionary
- a neutral all-traditions glossary
- an automatic translator
- a place for undocumented synonym rotation

Major entries are policy-bearing records. They exist to preserve translation discipline across doctrinal families, compounds, formulas, and recurring editorial situations.

## Source of Truth

The repository uses a clear source-of-truth stack:

- `terms/major/` and `terms/minor/` hold the live governed lexicon
- top-level governance docs and normative docs in `docs/` explain how to write and review those records
- `candidates/` holds intake evidence that has not yet become live policy
- `docs/generated/` holds derived reference material for browsing, review, and translation support

If a generated sheet or report looks wrong, fix the live term data or the generating script first. Do not settle policy in generated docs.

## How Live Policy Enters the Repo

The repository uses a review-first path:

1. Raw source vocabulary is first handled in [`candidates/`](candidates/README.md), not in the live lexicon.
2. An editor encodes each confirmed decision in `terms/major/` or `terms/minor/`.
3. Scripts and tests validate structure, drift resistance, provenance, and workflow behavior.
4. Generated docs in [`docs/generated/`](docs/generated/generated-docs-guide.md) provide reference surfaces, but they do not replace the live policy records.

Typical candidate outputs include:

- `candidates/candidate_terms.json`
- `candidates/candidate_terms.md`
- `candidates/scaffolds/*.review.json`

Those files are review material. They do not become governed lexicon content until an editor makes an explicit live-entry decision.

## Start Here

- New to the project: [docs/project-overview.md](docs/project-overview.md)
- Need the documentation map: [docs/documentation-guide.md](docs/documentation-guide.md)
- Contributing term or workflow changes: [CONTRIBUTING.md](CONTRIBUTING.md)
- Working on scripts or tests: [docs/development-guide.md](docs/development-guide.md)
- Looking for command examples: [docs/usage.md](docs/usage.md)
- Want the script index: [scripts/README.md](scripts/README.md)
- Need term-directory navigation: [terms/README.md](terms/README.md)
- Working from extracted candidates: [candidates/README.md](candidates/README.md)
- Need generated reference-material guidance: [docs/generated/generated-docs-guide.md](docs/generated/generated-docs-guide.md)
- Improving the public reader for people new to Pali and Buddha-Dhamma:
  [docs/newcomer-accessibility-implementation-plan.md](docs/newcomer-accessibility-implementation-plan.md)

## First Contribution Paths

- Revising existing live policy: start in [terms/README.md](terms/README.md), then use [docs/term-entry-standard.md](docs/term-entry-standard.md) and [docs/data-dictionary.md](docs/data-dictionary.md).
- Working from raw source text: start in [candidates/README.md](candidates/README.md) and [docs/candidate-term-workflow.md](docs/candidate-term-workflow.md).
- Changing workflow code or checks: start in [docs/development-guide.md](docs/development-guide.md) and [scripts/README.md](scripts/README.md).
- Checking project-level rules before any edit: read [TERMINOLOGY_PRINCIPLES.md](TERMINOLOGY_PRINCIPLES.md), [STYLE_GUIDE.md](STYLE_GUIDE.md), [docs/MODERN_ENGLISH_POLICY.md](docs/MODERN_ENGLISH_POLICY.md), and [docs/VOICE_STANDARD.md](docs/VOICE_STANDARD.md).

## Quick Start

### Prerequisites

- Python 3.11 or 3.12
- Node.js 22 and pnpm 10 for rendered browser checks

### Setup

```bash
python -m venv .venv
python -m pip install -r requirements-dev.txt
```

On Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

### Full Verification

```bash
python scripts/run_checks.py
```

That command runs regression tests, schema validation, editorial lint, drift checks, coverage audit, and repository health reporting.

Build and exercise the rendered reader after installing the browser dependency:

```bash
mkdocs build --strict
pnpm install --frozen-lockfile
pnpm exec playwright install chromium
pnpm test:a11y
```

## Common Workflows

Validate a focused term change:

```bash
python scripts/validate_terms.py
python scripts/lint_terms.py
python scripts/check_translation_drift.py
```

Inspect repository-level health:

```bash
python scripts/repo_health.py --top 10
python scripts/audit_term_coverage.py --top 15
```

Run candidate intake:

```bash
python scripts/extract_candidate_terms.py path/to/source.txt
python scripts/generate_candidate_report.py
python scripts/scaffold_candidate_terms.py --priority create_now
```

Backfill policy metadata deliberately:

```bash
python scripts/policy_backfill_queue.py
python scripts/scaffold_policy_metadata.py --check-only --all-missing
python scripts/backfill_policy_metadata.py --check-only
```

For task-based command guidance, see [docs/usage.md](docs/usage.md).

## Repository Map

| Path | Role | Start here |
| --- | --- | --- |
| `terms/` | Live lexicon and translation policy records | [terms/README.md](terms/README.md) |
| `schema/` | Structural contract for term records | [docs/data-dictionary.md](docs/data-dictionary.md) |
| `scripts/` | Validation, drift checks, reports, scaffolding, and helper tooling | [scripts/README.md](scripts/README.md) |
| `tests/` | Regression coverage for scripts and repository workflows | [docs/development-guide.md](docs/development-guide.md) |
| `candidates/` | Review-first intake area for source extraction output | [candidates/README.md](candidates/README.md) |
| `docs/` | Normative policy docs, workflow guides, planning notes, and reference material | [docs/documentation-guide.md](docs/documentation-guide.md) |
| `docs/generated/` | Generated reference outputs derived from live policy and audit scripts | [docs/generated/generated-docs-guide.md](docs/generated/generated-docs-guide.md) |

See [docs/architecture.md](docs/architecture.md) for the operating model and [docs/data-dictionary.md](docs/data-dictionary.md) for field-level definitions.

The live `terms/major/` and `terms/minor/` directories stay flat on disk; use
[terms/README.md](terms/README.md) and the generated term indexes for human
navigation rather than adding subfolders.

## Validation Stack

- schema validation keeps records structurally correct
- editorial lint checks policy completeness and internal consistency
- drift checks catch unstable renderings across related terms
- coverage audit flags missing doctrinal families
- repository health reports summarize machine-checkable maturity signals
- GitHub Actions runs the full suite on pushes and pull requests for Python 3.11 and 3.12

## Governance and Style

- translation principles: [TERMINOLOGY_PRINCIPLES.md](TERMINOLOGY_PRINCIPLES.md)
- translation voice and house preferences: [STYLE_GUIDE.md](STYLE_GUIDE.md)
- modern-English register policy: [docs/MODERN_ENGLISH_POLICY.md](docs/MODERN_ENGLISH_POLICY.md)
- voice-standard sentence patterns: [docs/VOICE_STANDARD.md](docs/VOICE_STANDARD.md)
- authority order: [docs/osf-editorial-authority.md](docs/osf-editorial-authority.md)
- term entry requirements: [docs/term-entry-standard.md](docs/term-entry-standard.md)
- tags and status vocabulary: [docs/tag-status-vocabulary.md](docs/tag-status-vocabulary.md)
- generated-reference guidance: [docs/generated/generated-docs-guide.md](docs/generated/generated-docs-guide.md)

## Current Priorities

The live lexicon has no draft queue. The work now is human review, not more
translations:

- Two of the First 12 texts have a read-aloud review of the current text. None
  has a current source-fidelity sign-off.
- The next step is the three-text newcomer pilot on the
  [newcomer review workboard](reviews/README.md).
- [docs/open-items.md](docs/open-items.md) lists the standing editorial
  rulings, the decisions still waiting, and the next work.

The repository has 176 registered translation surfaces and a plain-English
standard applied across all of them. A program builds the public reading
edition from that corpus and publishes it to GitHub Pages; see
[docs/reader-architecture.md](docs/reader-architecture.md).

Wave 21 is complete: its citation repair is done and all eight of its texts
are published (see the
[Wave 21 execution plan](docs/archive/wave-21-execution-plan.md), approved on
2026-12-20). The orphan count fell from 33 to 22, as the plan expected. Wave 22 is complete: the owner approved the
[Wave 22 execution plan](docs/archive/wave-22-execution-plan.md) on
2026-12-21, both its citation batches are done, and all eight of its texts
are published. The uncited count fell from 477 to 415, and reading set 1
grew from 12 texts to 20. The
[Wave 23 execution plan](docs/archive/wave-23-execution-plan.md) is complete:
the owner approved it on 2026-12-22, and all nine of its items are done. The
uncited count fell from 415 to 308, and six new texts joined the reader. The
[Wave 24 execution plan](docs/archive/wave-24-execution-plan.md) is complete:
the owner approved it on 2026-12-23, and all ten of its items are done. The
uncited count fell from 308 to 210, and seven new texts joined the reader. The
[Wave 25 execution plan](docs/archive/wave-25-execution-plan.md) is complete:
the owner approved it on 2026-12-23, and all eleven of its items are done. The
uncited count fell from 210 to 175, and nine new texts joined the reader.

Translation and review run side by side. A translation goes live once its
automated and editorial checks pass. Read-aloud and newcomer reviews are
records we keep when they happen. They do not block drafting or publishing,
and the reader does not show a status label. Nobody infers or backfills reader
evidence.

After changing a translation, run `python scripts/refresh_derived.py --write`,
then `python scripts/run_checks.py`. Other maintenance tools:

- `python scripts/check_docs_integrity.py`
- `python scripts/check_generated_docs.py`
- `python scripts/translation_surface_index.py --check`

Picking the work up cold: read
[docs/translation-workflow-plan.md](docs/translation-workflow-plan.md) for the
full editorial method and project history. For reader accessibility, start
with the
[newcomer accessibility implementation plan](docs/newcomer-accessibility-implementation-plan.md)
and the [newcomer review workboard](reviews/README.md).

## Contributing

Read [CONTRIBUTING.md](CONTRIBUTING.md) before opening a pull request. Explain editorial effect clearly, especially when changing preferred translations, context rules, doctrinal families, or workflow checks.

## License

- **Translations, term records, and documentation:**
  [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/). You
  may share and adapt them for non-commercial use, with credit, under the same
  license. [LICENSE-CONTENT.md](LICENSE-CONTENT.md) says exactly what it
  covers.
- **Code** (scripts, tests, the feedback service, and the reader's JavaScript
  and CSS): the MIT License. See [LICENSE](LICENSE).
- **Pali source text** quoted in the records keeps its own terms; the project
  license does not cover it. See
  [docs/source-text-policy.md](docs/source-text-policy.md).
