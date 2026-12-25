from __future__ import annotations

import re
import unittest
from pathlib import Path

from tests.helpers import load_module


reader = load_module("generate_reader", "scripts/generate_reader.py")
registry = load_module("surface_registry", "scripts/surface_registry.py")

REPO_ROOT = Path(__file__).resolve().parent.parent
READER_DIR = REPO_ROOT / "reader-src"
SUTTA_DIR = READER_DIR / "suttas"


def unwrapped(text: str) -> str:
    """One line for each paragraph, so only plain line wraps are ignored."""
    return "\n\n".join(" ".join(block.split()) for block in text.split("\n\n"))


class MetadataCoverageTests(unittest.TestCase):
    def test_every_surface_has_reader_metadata(self) -> None:
        keys = {s.key for s in registry.TRANSLATION_SURFACES}
        self.assertEqual(keys - set(registry.READER_METADATA), set())

    def test_no_orphan_reader_metadata(self) -> None:
        keys = {s.key for s in registry.TRANSLATION_SURFACES}
        self.assertEqual(set(registry.READER_METADATA) - keys, set())

    def test_every_surface_has_a_known_stage(self) -> None:
        stages = {number for number, _, _ in registry.STAGES}
        for key, meta in registry.READER_METADATA.items():
            self.assertIn(meta.stage, stages, key)

    def test_every_surface_has_a_nonempty_reader_title(self) -> None:
        for key, meta in registry.READER_METADATA.items():
            self.assertIsInstance(meta.reader_title, str, key)
            self.assertTrue(meta.reader_title.strip(), key)

    def test_anapanasati_is_not_labeled_breath_meditation(self) -> None:
        meta = registry.READER_METADATA["mn118"]
        self.assertEqual(
            meta.reader_title,
            "Remembering the Dhamma While Breathing In and Out",
        )
        self.assertIn("remembering the Dhamma while breathing in and out", meta.path_note)
        self.assertNotIn("breath meditation", meta.path_note.casefold())

    def test_reading_order_covers_the_corpus_exactly_once(self) -> None:
        ordered = registry.surfaces_in_reading_order()
        self.assertEqual(len(ordered), len(registry.TRANSLATION_SURFACES))
        self.assertEqual(len({s.key for s in ordered}), len(ordered))

    def test_stage_positions_are_unique(self) -> None:
        seen: set[tuple[int, int]] = set()
        for key, meta in registry.READER_METADATA.items():
            position = (meta.stage, meta.order)
            self.assertNotIn(position, seen, f"duplicate position at {key}")
            seen.add(position)

    def test_essential_five_are_registered_surfaces(self) -> None:
        keys = {s.key for s in registry.TRANSLATION_SURFACES}
        for key in registry.ESSENTIAL_FIVE:
            self.assertIn(key, keys)

    def test_first_twelve_are_registered_unique_surfaces(self) -> None:
        keys = {s.key for s in registry.TRANSLATION_SURFACES}
        self.assertEqual(len(registry.FIRST_TWELVE), 12)
        self.assertEqual(len(set(registry.FIRST_TWELVE)), 12)
        for key in registry.FIRST_TWELVE:
            self.assertIn(key, keys)

    def test_quick_start_and_pathways_use_first_twelve_surfaces(self) -> None:
        first = set(registry.FIRST_TWELVE)
        self.assertIn(registry.QUICK_START, first)
        self.assertEqual(len(registry.NEWCOMER_PATHWAYS), 3)
        for title, description, keys in registry.NEWCOMER_PATHWAYS:
            self.assertTrue(title.strip())
            self.assertTrue(description.strip())
            self.assertGreaterEqual(len(keys), 3)
            self.assertLessEqual(len(keys), 5)
            self.assertEqual(set(keys) - first, set())

    def test_every_surface_has_discovery_metadata(self) -> None:
        for surface in registry.TRANSLATION_SURFACES:
            self.assertTrue(registry.reader_topics(surface), surface.key)
            self.assertIn(
                registry.reader_difficulty(surface),
                {"Introductory", "Practical", "Intermediate", "Advanced"},
            )
            self.assertTrue(registry.reader_form(surface), surface.key)
            self.assertEqual(registry.canonical_pali_url(surface), registry.PALI_EDITION_URL)
            self.assertNotIn("suttacentral", registry.canonical_pali_url(surface))
            self.assertTrue(registry.pali_source_book(surface), surface.key)

    def test_topic_groups_only_name_registered_surfaces(self) -> None:
        keys = {surface.key for surface in registry.TRANSLATION_SURFACES}
        named = {key for group in registry.TOPIC_GROUPS.values() for key in group}
        self.assertEqual(named - keys, set())


class GeneratedStateTests(unittest.TestCase):
    def test_reader_is_current(self) -> None:
        self.assertEqual(reader.check(), [])

    def test_generation_is_deterministic(self) -> None:
        first = reader.planned_files()
        second = reader.planned_files()
        self.assertEqual(
            {p: c for p, c in first.items()},
            {p: c for p, c in second.items()},
        )

    def test_every_surface_has_a_reader_page(self) -> None:
        for surface in registry.TRANSLATION_SURFACES:
            page = SUTTA_DIR / surface.main_name
            self.assertTrue(page.exists(), surface.label)

    def test_no_orphan_reader_pages(self) -> None:
        self.assertEqual(reader.orphan_pages(), [])

    def test_reader_body_matches_the_governed_surface(self) -> None:
        for surface in registry.TRANSLATION_SURFACES:
            want = reader.surface_body(
                surface.main_path.read_text(encoding="utf-8")
            )
            page = (SUTTA_DIR / surface.main_name).read_text(encoding="utf-8")
            # Verse presentation only adds stanza markers, and a glossary phrase
            # split by a plain wrap is joined; the words are unchanged.
            presented = reader.present_verse(want).strip()
            self.assertIn(unwrapped(presented), unwrapped(page), surface.label)
            published = page.split("\n## Translation\n", 1)[1]
            for line in presented.splitlines():
                if line.startswith(">") or line.endswith("  "):
                    self.assertIn(line, published.splitlines(), surface.label)

    def test_hand_written_intros_survive_regeneration(self) -> None:
        page = SUTTA_DIR / "mn26-pasarasi-sutta.md"
        intro = reader.existing_intro(page)
        self.assertIsNotNone(intro)
        self.assertIn("Most of these texts are the Buddha teaching", intro)
        regenerated = reader.planned_files()[page]
        self.assertIn("Most of these texts are the Buddha teaching", regenerated)

    def test_every_page_has_a_sound_reader_hierarchy(self) -> None:
        planned = reader.planned_files()
        for surface in registry.TRANSLATION_SURFACES:
            page = planned[SUTTA_DIR / surface.main_name]
            self.assertEqual(page.count("\n# "), 1, surface.label)
            self.assertIn("\n## Before you read\n", page, surface.label)
            self.assertIn("\n## Translation\n", page, surface.label)
            self.assertRegex(page, r"\n### .+", surface.label)
            self.assertLess(
                page.index("## Before you read"),
                page.index("## Translation"),
                surface.label,
            )

    def test_every_page_has_reading_time_visible_terms_and_named_navigation(self) -> None:
        planned = reader.planned_files()
        for surface in registry.TRANSLATION_SURFACES:
            page = planned[SUTTA_DIR / surface.main_name]
            self.assertRegex(
                page,
                r"Reading time:</strong> about \d+ min · [\d,]+ words",
            )
            self.assertIn('<details class="reader-terms">', page, surface.label)
            self.assertIn('<details class="reader-source-status"', page, surface.label)
            self.assertIn(registry.canonical_pali_url(surface), page, surface.label)
            self.assertIn(registry.pali_source_book(surface), page, surface.label)
            self.assertNotIn("suttacentral.net", page, surface.label)
            self.assertIn("Report a problem with this page", page, surface.label)
            self.assertIn('aria-label="Reading order"', page, surface.label)

    def test_the_default_intro_never_displaces_a_written_one(self) -> None:
        planned = reader.planned_files()
        pages = [
            p for p in planned
            if p.parent == SUTTA_DIR and p.name != "index.md"
        ]
        self.assertEqual(len(pages), len(registry.TRANSLATION_SURFACES))
        for path in pages:
            intro = reader.existing_intro(path)
            uses_default = reader.DEFAULT_INTRO in planned[path]
            if intro and intro != reader.DEFAULT_INTRO:
                self.assertFalse(
                    uses_default,
                    f"{path.name} has a written intro but regenerates to the default",
                )

    def test_the_hand_written_intros_are_present_and_counted(self) -> None:
        written = [
            p for p in SUTTA_DIR.glob("*.md")
            if p.name != "index.md"
            and (reader.existing_intro(p) or "") != reader.DEFAULT_INTRO
            and reader.existing_intro(p)
        ]
        # Five prototype pages plus the five added in the reader phase.
        self.assertGreaterEqual(len(written), 10)


class CorpusCountTests(unittest.TestCase):
    def _read(self, name: str) -> str:
        return (READER_DIR / name).read_text(encoding="utf-8")

    def test_home_page_states_the_real_corpus_size(self) -> None:
        total = len(registry.TRANSLATION_SURFACES)
        self.assertIn(f"All {total} translations", self._read("index.md"))

    def test_home_page_has_a_computed_quick_start(self) -> None:
        by_key = {surface.key: surface for surface in registry.TRANSLATION_SURFACES}
        quick = by_key[registry.QUICK_START]
        words = reader.translation_word_count(reader.surface_body(
            quick.main_path.read_text(encoding="utf-8")
        ))
        minutes = (words + reader.WORDS_PER_MINUTE - 1) // reader.WORDS_PER_MINUTE
        home = reader.render_home()
        self.assertIn(reader.display_title(quick), home)
        self.assertIn(f"about {minutes} minutes", home)
        self.assertIn("You need no Pali and no Buddhist background", home)

    def test_start_here_lists_first_twelve_in_order(self) -> None:
        text = reader.render_start_here()
        positions = []
        by_key = {surface.key: surface for surface in registry.TRANSLATION_SURFACES}
        first_section = text.split("## The complete reading order", 1)[0]
        for key in registry.FIRST_TWELVE:
            needle = f"suttas/{by_key[key].main_name}"
            positions.append(first_section.index(needle))
        self.assertEqual(positions, sorted(positions))

    def test_no_stale_hardcoded_counts_in_reader_prose(self) -> None:
        total = len(registry.TRANSLATION_SURFACES)
        for name in ("index.md", "start-here.md", "about.md"):
            text = self._read(name)
            for stale in ("36 translations", "36 suttas", "five readings",
                          "Five readings"):
                self.assertIsNone(
                    re.search(rf"\b{re.escape(stale)}\b", text),
                    f"{name} has stale count {stale!r}",
                )
            for match in re.findall(r"\b(\d{2,4})\s+(?:translations|texts)\b", text):
                self.assertEqual(int(match), total, name)

    def test_all_suttas_index_lists_every_surface(self) -> None:
        text = (SUTTA_DIR / "index.md").read_text(encoding="utf-8")
        for surface in registry.TRANSLATION_SURFACES:
            self.assertIn(surface.main_name, text, surface.label)

    def test_start_here_and_all_suttas_show_reading_time(self) -> None:
        for text in (reader.render_start_here(), reader.render_all_suttas()):
            self.assertGreaterEqual(text.count("about "), len(registry.TRANSLATION_SURFACES))
            self.assertIn(" words", text)

    def test_find_page_has_progressive_filters_and_every_surface(self) -> None:
        text = reader.render_find_a_sutta()
        for control in ("sutta-query", "sutta-topic", "sutta-difficulty", "sutta-form", "sutta-length"):
            self.assertIn(f'id="{control}"', text)
        self.assertIn('role="status" aria-live="polite"', text)
        self.assertIn('data-search=', text)
        self.assertIn('<div class="sutta-grid">', text)
        self.assertIn('<h2><a href="../suttas/', text)
        for surface in registry.TRANSLATION_SURFACES:
            self.assertIn(f"../suttas/{surface.main_path.stem}/", text, surface.label)


class LinkTests(unittest.TestCase):
    def _internal_links(self, text: str) -> list[str]:
        return [
            target for target in re.findall(r"\]\(([^)]+)\)", text)
            if not target.startswith(("http://", "https://", "#"))
        ]

    def test_start_here_links_all_resolve_internally(self) -> None:
        text = (READER_DIR / "start-here.md").read_text(encoding="utf-8")
        targets = self._internal_links(text)
        self.assertTrue(targets)
        for target in targets:
            self.assertTrue(
                (READER_DIR / target.split("#")[0]).exists(), target
            )

    def test_start_here_covers_every_surface(self) -> None:
        text = (READER_DIR / "start-here.md").read_text(encoding="utf-8")
        for surface in registry.TRANSLATION_SURFACES:
            self.assertIn(f"suttas/{surface.main_name}", text, surface.label)

    def test_start_here_has_no_raw_github_translation_links(self) -> None:
        text = (READER_DIR / "start-here.md").read_text(encoding="utf-8")
        self.assertNotIn("blob/main/docs/translations", text)

    def test_all_suttas_links_resolve(self) -> None:
        text = (SUTTA_DIR / "index.md").read_text(encoding="utf-8")
        for target in self._internal_links(text):
            self.assertTrue((SUTTA_DIR / target.split("#")[0]).exists()
                            or (READER_DIR / target.split("#")[0]).exists(), target)

    def test_reading_path_navigation_is_linked_end_to_end(self) -> None:
        ordered = registry.surfaces_in_reading_order()
        first = (SUTTA_DIR / ordered[0].main_name).read_text(encoding="utf-8")
        last = (SUTTA_DIR / ordered[-1].main_name).read_text(encoding="utf-8")
        self.assertIn(ordered[1].main_name, first)
        self.assertIn(ordered[-2].main_name, last)

    def test_first_sentence_keeps_closing_quotes(self) -> None:
        self.assertEqual(
            reader.first_sentence('"The root of all things." Traditionally difficult.'),
            '"The root of all things."',
        )
        self.assertEqual(
            reader.first_sentence("Between 'it exists' and 'it doesn't.' Read next."),
            "Between 'it exists' and 'it doesn't.'",
        )


class NavigationTests(unittest.TestCase):
    def test_generated_nav_includes_every_surface(self) -> None:
        nav = reader.render_nav()
        for surface in registry.TRANSLATION_SURFACES:
            self.assertIn(f"suttas/{surface.main_name}", nav, surface.label)

    def test_mkdocs_nav_block_is_current(self) -> None:
        self.assertEqual(
            reader.MKDOCS.read_text(encoding="utf-8"), reader.planned_mkdocs()
        )

    def test_progressive_reader_guidance_asset_is_registered(self) -> None:
        mkdocs = reader.MKDOCS.read_text(encoding="utf-8")
        asset = READER_DIR / "javascripts" / "reader-guidance.js"
        self.assertTrue(asset.is_file())
        self.assertIn("javascripts/reader-guidance.js", mkdocs)
        script = asset.read_text(encoding="utf-8")
        self.assertIn("aria-expanded", script)
        self.assertIn("content.hidden", script)
        self.assertIn("visible by default", script)


class GlossaryTests(unittest.TestCase):
    def test_glossary_source_parses(self) -> None:
        entries = reader.load_glossary()
        self.assertGreater(len(entries), 20)

    def test_glossary_page_generates_and_lists_terms(self) -> None:
        page = reader.render_glossary()
        entries = reader.load_glossary()
        sample = sorted(entries)[0]
        self.assertIn(sample.casefold(), page.casefold())

    def test_per_page_glossary_only_includes_terms_on_that_page(self) -> None:
        entries = {"arrow": "a definition", "zebra": "not present here"}
        body = "There was an arrow in the story."
        found = dict(reader.glossary_for_page(body, entries))
        self.assertIn("arrow", found)
        self.assertNotIn("zebra", found)

    def test_per_page_glossary_is_case_insensitive_and_deduplicated(self) -> None:
        entries = {
            "Bhante": "a respectful form of address",
            "bhante": "a respectful form of address",
        }
        found = reader.glossary_for_page("BHANTE, please listen.", entries)
        self.assertEqual(len(found), 1)

    def test_inline_abbreviations_preserve_exact_case(self) -> None:
        entries = {
            "Bhante": "upper-case definition",
            "bhante": "lower-case definition",
        }
        found = reader.glossary_abbreviations_for_page(
            "Bhante, please listen.", entries
        )
        self.assertEqual(found, [("Bhante", "upper-case definition")])

    def test_case_variants_with_different_meanings_remain_distinct(self) -> None:
        entries = {
            "Dhamma": "the Buddha's teaching",
            "dhamma": "a thing or quality",
        }
        found = reader.glossary_for_page("The Dhamma explains each dhamma.", entries)
        self.assertEqual(dict(found), entries)

    def test_wrapped_glossary_phrase_is_kept_on_one_line(self) -> None:
        body = (
            "They reach final\nnibbāna.\n\n- the third mental\n  theme\n\n"
            "> a final\n> nibbāna in verse\n\nfinal\n\nnibbāna\n\nfinal  \nnibbāna"
        )
        joined = reader.keep_phrases_on_one_line(
            body, [("final nibbāna", "x"), ("mental theme", "y")],
        )
        self.assertIn("They reach final nibbāna.", joined)
        self.assertIn("- the third mental theme", joined)
        self.assertIn("> a final\n> nibbāna in verse", joined)
        self.assertIn("final\n\nnibbāna", joined)
        self.assertIn("final  \nnibbāna", joined)

    def test_longer_glossary_phrase_blocks_nested_unrelated_term(self) -> None:
        entries = {
            "clearly knowing": "clear awareness in action",
            "knowing": "sense awareness",
        }

        found = dict(reader.glossary_for_page("They remain clearly knowing.", entries))

        self.assertEqual(found, {"clearly knowing": "clear awareness in action"})

    def test_wrapped_glossary_phrase_blocks_nested_unrelated_term(self) -> None:
        entries = {
            "clearly knowing": "clear awareness in action",
            "knowing": "sense awareness",
        }

        found = dict(reader.glossary_for_page("They remain clearly\nknowing.", entries))

        self.assertEqual(found, {"clearly knowing": "clear awareness in action"})

    def test_nested_term_is_kept_when_it_also_appears_standalone(self) -> None:
        entries = {
            "clearly knowing": "clear awareness in action",
            "knowing": "sense awareness",
        }

        found = dict(
            reader.glossary_for_page("Clearly knowing differs from knowing.", entries)
        )

        self.assertEqual(found, entries)

    def test_standalone_glossary_only_collapses_identical_case_variants(self) -> None:
        page = reader.render_glossary().casefold()
        self.assertEqual(page.count("<dfn>bhante</dfn>"), 1)
        self.assertEqual(page.count("<dfn>dhamma</dfn>"), 2)


class NewcomerGuideTests(unittest.TestCase):
    def test_guides_cover_the_first_twelve_exactly(self) -> None:
        guides = reader.load_newcomer_guides()
        self.assertEqual(set(guides), set(registry.FIRST_TWELVE))

    def test_first_twelve_pages_render_the_structured_orientation(self) -> None:
        planned = reader.planned_files()
        by_key = {surface.key: surface for surface in registry.TRANSLATION_SURFACES}
        for key in registry.FIRST_TWELVE:
            page = planned[SUTTA_DIR / by_key[key].main_name]
            for heading in (
                "### What happens",
                "### Central question",
                "### Main point",
                "### Reading tip",
                "### This text is not saying",
                "### Key words",
            ):
                self.assertIn(heading, page, key)

    def test_first_twelve_pages_show_position_and_next_step(self) -> None:
        planned = reader.planned_files()
        by_key = {surface.key: surface for surface in registry.TRANSLATION_SURFACES}
        for position, key in enumerate(registry.FIRST_TWELVE, start=1):
            page = planned[SUTTA_DIR / by_key[key].main_name]
            self.assertIn('aria-label="First 12 reading route"', page, key)
            self.assertIn(
                f"Your First 12: {position} of {len(registry.FIRST_TWELVE)}",
                page,
                key,
            )
            if position < len(registry.FIRST_TWELVE):
                following = by_key[registry.FIRST_TWELVE[position]]
                self.assertIn(following.main_name, page, key)

    def test_guide_validation_checks_terms_and_governed_headings(self) -> None:
        # Loading is the validation boundary; malformed terms or evidence
        # headings raise instead of becoming untraceable reader prose.
        self.assertTrue(reader.load_newcomer_guides())


if __name__ == "__main__":
    unittest.main()


class VersePresentationTests(unittest.TestCase):
    def test_stanzas_in_a_verses_section_get_the_verse_class(self) -> None:
        body = (
            "### The Setting\n\nA prose line\nwrapped in the source.\n\n"
            "### Verses\n\n\"First line,\nsecond line.\"\n\n"
            "The first discourse is finished."
        )
        out = reader.present_verse(body)
        self.assertIn(
            '<span class="verse-line">"First line,</span>\n'
            '<span class="verse-line verse-line--last">second line."</span>\n{: .verse }',
            out,
        )
        self.assertNotIn("in the source.\n{: .verse }", out)
        self.assertNotIn("finished.\n{: .verse }", out)

    def test_a_bold_leading_number_becomes_the_verse_number(self) -> None:
        out = reader.present_verse("### Verses\n\n**21** Heedfulness,\nthe path.")
        self.assertIn(
            '<span class="verse-number">21</span><span class="verse-line">Heedfulness,</span>',
            out,
        )

    def test_lists_and_later_prose_sections_are_left_alone(self) -> None:
        body = (
            "### Verses\n\n- one\n- two\n\n### After\n\n"
            "Then the brahmin rose from his seat, bowed to the Buddha, walked around him\n"
            "with his right side toward him, and left."
        )
        out = reader.present_verse(body)
        self.assertNotIn("{: .verse }", out)

    def test_a_stanza_is_found_without_a_verse_heading(self) -> None:
        out = reader.present_verse(
            "### One Fine Night\n\nThe Buddha said this:\n\n"
            "\"Don't chase after the past\nor long for the future.\""
        )
        self.assertIn('<span class="verse-line">"Don\'t chase after the past</span>', out)
        self.assertEqual(out.count("{: .verse }"), 1)

    def test_quoted_stanzas_keep_their_lines_inside_the_quote(self) -> None:
        out = reader.present_verse("> First line,\n> second line.\n>\n> Third,\n> fourth.")
        self.assertEqual(out.count("\n> {: .verse }"), 2)
        self.assertTrue(all(line.startswith(">") for line in out.splitlines()))

    def test_wrapped_prose_is_never_set_as_verse(self) -> None:
        prose = (
            "That is what the Buddha said. Having said this, the Sugata, the Teacher, said\n"
            "further:"
        )
        quote = "> " + prose.replace("\n", "\n> ")
        for body in (prose, quote, f"### Verses\n\n{prose}"):
            self.assertEqual(reader.present_verse(body), body)

    def test_every_verse_page_marks_its_stanzas(self) -> None:
        for page in ("an4-5-anusota-sutta", "an5-57-upajjhatthabba-sutta",
                     "sn1-1-oghatara-sutta", "mn131-bhaddekaratta-sutta",
                     "mn7-vattha-sutta", "snp2-1-ratana-sutta", "dn21-sakkapanha-sutta",
                     "iti44-nibbanadhatu-sutta", "iti49-ditthigata-sutta",
                     "sn22-22-bhara-sutta", "sn36-6-salla-sutta"):
            text = (SUTTA_DIR / f"{page}.md").read_text(encoding="utf-8")
            self.assertIn("{: .verse }", text, page)
