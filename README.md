# Arabic Text Cleaner | منظّف النص العربي

[![CI](https://github.com/DarkSoul-96/arabic-text-cleaner/actions/workflows/ci.yml/badge.svg)](https://github.com/DarkSoul-96/arabic-text-cleaner/actions/workflows/ci.yml)

A tiny, dependency-free Python tool for cleaning and normalizing Arabic text:
removing diacritics (tashkeel) and tatweel, converting Arabic digits to Western
digits, normalizing common letter variants, and collapsing extra whitespace.
Useful before search, comparison, deduplication, or feeding text into other tools.

أداة بايثون صغيرة بدون أي مكتبات خارجية لتنظيف النص العربي وتوحيده:
إزالة التشكيل والتطويل، تحويل الأرقام العربية إلى أرقام غربية، توحيد صور
الحروف الشائعة، وضغط المسافات الزائدة. مفيدة قبل البحث والمقارنة وإزالة
التكرار أو تمرير النص لأدوات أخرى.

## Transparency | الشفافية

This project was built with AI assistance and published under Mohamed's
supervision and review. It was not hand-written by him.

هذا المشروع اتعمل بمساعدة الذكاء الاصطناعي واتنشر تحت إشراف محمد ومراجعته،
ومش مكتوب بإيده.

## Usage | الاستخدام

```bash
python arabic_text_cleaner.py "السَّلَامُ عَلَيْكُم ١٢٣"
# السلام عليكم 123

echo "أهلًا بالعالم" | python arabic_text_cleaner.py
# اهلا بالعالم
```

As a library:

```python
from arabic_text_cleaner import clean_arabic_text

clean_arabic_text("  أهلًا   بالعالم ١٢٣  ")
# "اهلا بالعالم 123"
```

Options:

- `--keep-diacritics` — keep tashkeel instead of removing it.
- `--ta-marbuta` — also convert ة to ه (off by default).

## Tests | الاختبارات

```bash
python -m unittest discover -s tests
```

## License

MIT — see [LICENSE](LICENSE).
