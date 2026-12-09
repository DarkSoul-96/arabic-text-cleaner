"""Small utilities for cleaning and normalizing Arabic text.

No third-party dependencies. Works as a library and as a command-line tool:

    python arabic_text_cleaner.py "السَّلَامُ عَلَيْكُم"
    echo "النص هنا" | python arabic_text_cleaner.py
"""

from __future__ import annotations

import argparse
import re
import sys
import unicodedata

# Arabic diacritics (tashkeel) and related marks.
_DIACRITICS = re.compile(
    "[\u064b-\u065f\u0670\u06d6-\u06dc\u06df-\u06e4\u06e7\u06e8\u06ea-\u06ed]"
)
_TATWEEL = "\u0640"

_ARABIC_DIGITS = str.maketrans("٠١٢٣٤٥٦٧٨٩", "0123456789")
_EASTERN_DIGITS = str.maketrans("۰۱۲۳۴۵۶۷۸۹", "0123456789")

_ALEF_FORMS = str.maketrans({"أ": "ا", "إ": "ا", "آ": "ا", "ٱ": "ا"})
_YA_FORMS = str.maketrans({"ى": "ي", "ئ": "ي"})
_TA_MARBUTA = str.maketrans({"ة": "ه"})


def remove_diacritics(text: str) -> str:
    """Remove Arabic diacritics (tashkeel) from *text*."""
    return _DIACRITICS.sub("", text)


def remove_tatweel(text: str) -> str:
    """Remove tatweel/kashida characters used to stretch words."""
    return text.replace(_TATWEEL, "")


def normalize_digits(text: str) -> str:
    """Convert Arabic-Indic and Eastern Arabic digits to Western digits."""
    return text.translate(_ARABIC_DIGITS).translate(_EASTERN_DIGITS)


def normalize_letters(
    text: str,
    *,
    alef: bool = True,
    ya: bool = True,
    ta_marbuta: bool = False,
) -> str:
    """Normalize common Arabic letter variants.

    By default alef forms become plain alef and alef maksura becomes ya.
    Ta marbuta conversion is opt-in because it changes word endings.
    """
    if alef:
        text = text.translate(_ALEF_FORMS)
    if ya:
        text = text.translate(_YA_FORMS)
    if ta_marbuta:
        text = text.translate(_TA_MARBUTA)
    return text


def collapse_whitespace(text: str) -> str:
    """Collapse repeated whitespace into single spaces and trim the ends."""
    return " ".join(text.split())


def clean_arabic_text(
    text: str,
    *,
    diacritics: bool = True,
    tatweel: bool = True,
    digits: bool = True,
    letters: bool = True,
    ta_marbuta: bool = False,
    whitespace: bool = True,
) -> str:
    """Clean Arabic text with sensible defaults for search and comparison."""
    text = unicodedata.normalize("NFC", text)
    if diacritics:
        text = remove_diacritics(text)
    if tatweel:
        text = remove_tatweel(text)
    if digits:
        text = normalize_digits(text)
    if letters:
        text = normalize_letters(text, ta_marbuta=ta_marbuta)
    if whitespace:
        text = collapse_whitespace(text)
    return text


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Clean and normalize Arabic text."
    )
    parser.add_argument("text", nargs="*", help="Text to clean. Reads stdin if omitted.")
    parser.add_argument(
        "--keep-diacritics",
        action="store_true",
        help="Keep Arabic diacritics (tashkeel).",
    )
    parser.add_argument(
        "--ta-marbuta",
        action="store_true",
        help="Also convert ة to ه.",
    )
    args = parser.parse_args(argv)

    text = " ".join(args.text) if args.text else sys.stdin.read()
    print(
        clean_arabic_text(
            text,
            diacritics=not args.keep_diacritics,
            ta_marbuta=args.ta_marbuta,
        )
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
