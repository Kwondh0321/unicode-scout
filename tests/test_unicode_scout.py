import unittest
from unicode_scout import inspect_text

class Tests(unittest.TestCase):
    def test_codepoint(self):
        row = inspect_text("é")[0]
        self.assertEqual(row["codepoint"], "U+00E9")
        self.assertEqual(row["category"], "Ll")

if __name__ == "__main__":
    unittest.main()
