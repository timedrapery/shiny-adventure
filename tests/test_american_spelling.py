from __future__ import annotations

import re
import unittest
from pathlib import Path


REPO_ROOT = Path(__file__).resolve().parent.parent

# Readers see these files. Spelling is American in all of them.
READER_FILES = (
    "docs/translations/*.md",
    "includes/**/*.md",
    "includes/**/*.json",
    "reader-src/**/*.md",
    "reader-src/**/*.js",
    "terms/**/*.json",
    "scripts/surface_registry.py",
)

BRITISH = re.compile(
    r"\b(?:ageing|towards|practis(?:e|ed|es|ing)|behaviours?|colour(?:s|ed)?"
    r"|favour(?:s|ed)?|honour(?:s|ed)?"
    r"|fulfil|fulfilment|judgement|labelled|neighbours?|recognis(?:e|ed|es|ing)"
    r"|rumours?|summaris(?:e|ed|es)|travelled|ploughed)\b",
    re.IGNORECASE,
)
CODE_SPAN = re.compile(r"`[^`\n]*`")


def british_spellings(text: str) -> list[str]:
    """Return British spellings, except where a note quotes one as code."""
    return BRITISH.findall(CODE_SPAN.sub("", text))


class AmericanSpellingTests(unittest.TestCase):
    def test_british_spellings_are_found(self) -> None:
        text = "Ageing, colour, favours, honoured, and kindness towards others"
        self.assertEqual(
            british_spellings(text),
            ["Ageing", "colour", "favours", "honoured", "towards"],
        )

    def test_american_spellings_and_quoted_words_are_clean(self) -> None:
        text = "Aging, color, colors, favor, honored, fulfill, toward; was `ageing`"
        self.assertEqual(british_spellings(text), [])

    def test_reader_files_use_american_spelling(self) -> None:
        found = {}
        for pattern in READER_FILES:
            for path in REPO_ROOT.glob(pattern):
                words = british_spellings(path.read_text(encoding="utf-8"))
                if words:
                    found[path.relative_to(REPO_ROOT).as_posix()] = words
        self.assertEqual(found, {})


if __name__ == "__main__":
    unittest.main()
