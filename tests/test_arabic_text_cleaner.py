import unittest

from arabic_text_cleaner import (
    clean_arabic_text,
    normalize_digits,
    remove_diacritics,
    remove_tatweel,
)


class ArabicTextCleanerTests(unittest.TestCase):
    def test_remove_diacritics(self):
        self.assertEqual(remove_diacritics("السَّلَامُ عَلَيْكُم"), "السلام عليكم")

    def test_remove_tatweel(self):
        self.assertEqual(remove_tatweel("الســـلام"), "السلام")

    def test_normalize_digits(self):
        self.assertEqual(normalize_digits("عام ٢٠٢٦ و ۲۰۲۶"), "عام 2026 و 2026")

    def test_clean_defaults(self):
        self.assertEqual(
            clean_arabic_text("  أهلًا   بالعالم ١٢٣  "),
            "اهلا بالعالم 123",
        )

    def test_ta_marbuta_is_opt_in(self):
        self.assertEqual(clean_arabic_text("مدرسة"), "مدرسة")
        self.assertEqual(clean_arabic_text("مدرسة", ta_marbuta=True), "مدرسه")


if __name__ == "__main__":
    unittest.main()
