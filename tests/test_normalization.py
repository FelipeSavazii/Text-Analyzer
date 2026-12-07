import unittest
from analyzer import TextAnalyzer

class TestNormalization(unittest.TestCase):
    def test_punctuation(self):
        analyzer = TextAnalyzer("hello, world!")
        with self.subTest(text=analyzer.text):
            self.assertEqual(analyzer.distinct_words, ["hello", "world"])

        analyzer = TextAnalyzer("hello... world")
        with self.subTest(text=analyzer.text):
            self.assertEqual(analyzer.distinct_words, ["hello", "world"])

        analyzer = TextAnalyzer("hello!!!")
        with self.subTest(text=analyzer.text):
            self.assertEqual(analyzer.distinct_words, ["hello"])

        analyzer = TextAnalyzer("(hello)")
        with self.subTest(text=analyzer.text):
            self.assertEqual(analyzer.distinct_words, ["hello"])

        analyzer = TextAnalyzer('"hello"')
        with self.subTest(text=analyzer.text):
            self.assertEqual(analyzer.distinct_words, ["hello"])

        analyzer = TextAnalyzer("hello: world; test")
        with self.subTest(text=analyzer.text):
            self.assertEqual(analyzer.distinct_words, ["hello", "world", "test"])

        analyzer = TextAnalyzer("hello?!world")
        with self.subTest(text=analyzer.text):
            self.assertEqual(analyzer.distinct_words, ["hello", "world"])

        analyzer = TextAnalyzer("...!!!???")
        with self.subTest(text=analyzer.text):
            self.assertEqual(analyzer.distinct_words, [])


    def test_apostrophe(self):
        analyzer = TextAnalyzer("don't")
        with self.subTest(text=analyzer.text):
            self.assertEqual(analyzer.distinct_words, ["don't"])

        analyzer = TextAnalyzer("I'm")
        with self.subTest(text=analyzer.text):
            self.assertEqual(analyzer.distinct_words, ["i'm"])

        analyzer = TextAnalyzer("they've")
        with self.subTest(text=analyzer.text):
            self.assertEqual(analyzer.distinct_words, ["they've"])

        analyzer = TextAnalyzer("wouldn't")
        with self.subTest(text=analyzer.text):
            self.assertEqual(analyzer.distinct_words, ["wouldn't"])

        analyzer = TextAnalyzer("'hello'")
        with self.subTest(text=analyzer.text):
            self.assertEqual(analyzer.distinct_words, ["hello"])

        analyzer = TextAnalyzer("don't stop")
        with self.subTest(text=analyzer.text):
            self.assertEqual(analyzer.distinct_words, ["don't", "stop"])

        analyzer = TextAnalyzer("rock 'n' roll")
        with self.subTest(text=analyzer.text):
            self.assertEqual(analyzer.distinct_words, ["rock", "n", "roll"])

        analyzer = TextAnalyzer("hello''world")
        with self.subTest(text=analyzer.text):
            self.assertEqual(analyzer.distinct_words, ["hello", "world"])

        analyzer = TextAnalyzer("''hello")
        with self.subTest(text=analyzer.text):
            self.assertEqual(analyzer.distinct_words, ["hello"])

        analyzer = TextAnalyzer("don’t")
        with self.subTest(text=analyzer.text):
            self.assertEqual(analyzer.distinct_words, ["don’t"])

    def test_hyphens_and_dashes(self):
        analyzer = TextAnalyzer("hello-world")
        with self.subTest(text=analyzer.text):
            self.assertEqual(analyzer.distinct_words, ["hello", "world"])

        analyzer = TextAnalyzer("mother-in-law")
        with self.subTest(text=analyzer.text):
            self.assertEqual(analyzer.distinct_words, ["mother", "in", "law"])

        analyzer = TextAnalyzer("state-of-the-art")
        with self.subTest(text=analyzer.text):
            self.assertEqual(analyzer.distinct_words, ["state", "of", "the", "art"])

        analyzer = TextAnalyzer("hello - world")
        with self.subTest(text=analyzer.text):
            self.assertEqual(analyzer.distinct_words, ["hello", "world"])

        analyzer = TextAnalyzer("hello—world")
        with self.subTest(text=analyzer.text):
            self.assertEqual(analyzer.distinct_words, ["hello", "world"])

        analyzer = TextAnalyzer("-hello-")
        with self.subTest(text=analyzer.text):
            self.assertEqual(analyzer.distinct_words, ["hello"])

        analyzer = TextAnalyzer("well-known")
        with self.subTest(text=analyzer.text):
            self.assertEqual(analyzer.distinct_words, ["well", "known"])

    def test_numbers(self):
        analyzer = TextAnalyzer("123 apples")
        with self.subTest(text=analyzer.text):
            self.assertEqual(analyzer.distinct_words, ["123", "apples"])

        analyzer = TextAnalyzer("hello123")
        with self.subTest(text=analyzer.text):
            self.assertEqual(analyzer.distinct_words, ["hello123"])

        analyzer = TextAnalyzer("123hello")
        with self.subTest(text=analyzer.text):
            self.assertEqual(analyzer.distinct_words, ["123hello"])

        analyzer = TextAnalyzer("3.14")
        with self.subTest(text=analyzer.text):
            self.assertEqual(analyzer.distinct_words, ["3.14"])

        analyzer = TextAnalyzer("-42")
        with self.subTest(text=analyzer.text):
            self.assertEqual(analyzer.distinct_words, ["-42"])

        analyzer = TextAnalyzer("2026-12-05")
        with self.subTest(text=analyzer.text):
            self.assertEqual(analyzer.distinct_words, ["2026-12-05"])

        analyzer = TextAnalyzer("1,000")
        with self.subTest(text=analyzer.text):
            self.assertEqual(analyzer.distinct_words, ["1,000"])

        analyzer = TextAnalyzer("R$ 20,50")
        with self.subTest(text=analyzer.text):
            self.assertEqual(analyzer.distinct_words, ["r$", "20,50"])

    def test_special_characters(self):
        analyzer = TextAnalyzer("cachaça pé")
        with self.subTest(text=analyzer.text):
            self.assertEqual(analyzer.distinct_words, ["cachaça", "pé"])

        analyzer = TextAnalyzer("ação coração")
        with self.subTest(text=analyzer.text):
            self.assertEqual(analyzer.distinct_words, ["ação", "coração"])

        analyzer = TextAnalyzer("São Paulo")
        with self.subTest(text=analyzer.text):
            self.assertEqual(analyzer.distinct_words, ["são", "paulo"])

        analyzer = TextAnalyzer("über café")
        with self.subTest(text=analyzer.text):
            self.assertEqual(analyzer.distinct_words, ["über", "café"])

        analyzer = TextAnalyzer("naïve façade")
        with self.subTest(text=analyzer.text):
            self.assertEqual(analyzer.distinct_words, ["naïve", "façade"])

        analyzer = TextAnalyzer("hello@world")
        with self.subTest(text=analyzer.text):
            self.assertEqual(analyzer.distinct_words, ["hello", "world"])

        analyzer = TextAnalyzer("hello#world")
        with self.subTest(text=analyzer.text):
            self.assertEqual(analyzer.distinct_words, ["hello", "world"])

        analyzer = TextAnalyzer("hello_world")
        with self.subTest(text=analyzer.text):
            self.assertEqual(analyzer.distinct_words, ["hello", "world"])

        analyzer = TextAnalyzer("café™")
        with self.subTest(text=analyzer.text):
            self.assertEqual(analyzer.distinct_words, ["café"])

        analyzer = TextAnalyzer("😀 hello 🌎")
        with self.subTest(text=analyzer.text):
            self.assertEqual(analyzer.distinct_words, ["hello"])

    def test_blank_spaces(self):
        analyzer = TextAnalyzer("")
        with self.subTest(text=analyzer.text):
            self.assertEqual(analyzer.distinct_words, [])

        analyzer = TextAnalyzer(" ")
        with self.subTest(text=analyzer.text):
            self.assertEqual(analyzer.distinct_words, [])

        analyzer = TextAnalyzer("   hello   ")
        with self.subTest(text=analyzer.text):
            self.assertEqual(analyzer.distinct_words, ["hello"])

        analyzer = TextAnalyzer("hello     world")
        with self.subTest(text=analyzer.text):
            self.assertEqual(analyzer.distinct_words, ["hello", "world"])

        analyzer = TextAnalyzer("hello\nworld")
        with self.subTest(text=analyzer.text):
            self.assertEqual(analyzer.distinct_words, ["hello", "world"])

        analyzer = TextAnalyzer("hello\tworld")
        with self.subTest(text=analyzer.text):
            self.assertEqual(analyzer.distinct_words, ["hello", "world"])

        analyzer = TextAnalyzer("\n\t  ")
        with self.subTest(text=analyzer.text):
            self.assertEqual(analyzer.distinct_words, [])

    def test_mixes(self):
        analyzer = TextAnalyzer("Don't stop-believing!")
        with self.subTest(text=analyzer.text):
            self.assertEqual(analyzer.distinct_words, ["don't", "stop", "believing"])

        analyzer = TextAnalyzer("I'm 18 years old.")
        with self.subTest(text=analyzer.text):
            self.assertEqual(analyzer.distinct_words, ["i'm", "18", "years", "old"])

        analyzer = TextAnalyzer("Olá, mundo! Tudo bem?")
        with self.subTest(text=analyzer.text):
            self.assertEqual(analyzer.distinct_words, ["olá", "mundo", "tudo", "bem"])

        analyzer = TextAnalyzer("It's a well-known fact.")
        with self.subTest(text=analyzer.text):
            self.assertEqual(analyzer.distinct_words, ["it's", "a", "well", "known", "fact"])

        analyzer = TextAnalyzer("Hello—world, it's 2026!")
        with self.subTest(text=analyzer.text):
            self.assertEqual(analyzer.distinct_words, ["hello", "world", "it's", "2026"])

        analyzer = TextAnalyzer("C++ is not C.")
        with self.subTest(text=analyzer.text):
            self.assertEqual(analyzer.distinct_words, ["c", "is", "not"])
            self.assertEqual(analyzer.repeated_words, [("c", 2)])

if __name__ == '__main__':
    unittest.main()