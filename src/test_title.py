import unittest
from title import extract_title


class TestTitle(unittest.TestCase):
    def test_extract_title(self):
        md = "# Hello"
        self.assertEqual(extract_title(md), "Hello")

    def test_extract_title_with_whitespace(self):
        md = "   \n#   Tolkien Fan Club   \n\nSome text"
        self.assertEqual(extract_title(md), "Tolkien Fan Club")

    def test_extract_title_raises_value_error(self):
        md = "## Subsection\n\nNo h1 title here."
        with self.assertRaises(ValueError):
            extract_title(md)


if __name__ == "__main__":
    unittest.main()