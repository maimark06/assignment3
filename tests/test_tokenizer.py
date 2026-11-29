"""Stem cache and token counting for the indexer."""

import unittest
from collections import Counter

from nltk.stem import PorterStemmer

from src import tokenizer
from src.tokenizer import count_tokens, tokenize


class StemCacheTests(unittest.TestCase):
    def setUp(self):
        self._saved_limit = getattr(tokenizer, "MAX_STEM_CACHE", None)
        tokenizer._stem_cache.clear()

    def tearDown(self):
        tokenizer._stem_cache.clear()
        if self._saved_limit is None:
            if hasattr(tokenizer, "MAX_STEM_CACHE"):
                delattr(tokenizer, "MAX_STEM_CACHE")
        else:
            tokenizer.MAX_STEM_CACHE = self._saved_limit

    def test_full_stem_cache_drops_entries_without_changing_stems(self):
        """A full cache is cleared, and every stem still matches Porter."""
        porter = PorterStemmer()
        tokenizer.MAX_STEM_CACHE = 3
        words = ["students", "running", "projects", "learning", "students"]
        for word in words:
            self.assertEqual(tokenizer.stem(word), porter.stem(word))
            self.assertLessEqual(len(tokenizer._stem_cache), tokenizer.MAX_STEM_CACHE)


class CountTokensTests(unittest.TestCase):
    def test_count_tokens_matches_counting_the_token_list(self):
        """Counting while scanning equals counting the list tokenize returns."""
        text = "Running students run, students learn 3rd!"
        self.assertEqual(count_tokens(text), Counter(tokenize(text)))

    def test_count_tokens_empty_text_is_empty(self):
        self.assertEqual(count_tokens(""), Counter())
        self.assertEqual(count_tokens("... ---"), Counter())
