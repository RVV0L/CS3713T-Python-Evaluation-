import unittest

from wordfreq import count_words, top_n


class WordFreqTests(unittest.TestCase):
    def test_counts_case_insensitively(self) -> None:
        c = count_words("The cat and the CAT.")
        self.assertEqual(c["the"], 2)
        self.assertEqual(c["cat"], 2)

    def test_top_n_orders_by_count_then_word(self) -> None:
        c = count_words("b a b c a b")
        self.assertEqual(top_n(c, 2), [("b", 3), ("a", 2)])

    def test_unicode_words(self) -> None:
        self.assertEqual(count_words("مرحبا مرحبا world")["مرحبا"], 2)


if __name__ == "__main__":
    unittest.main()
