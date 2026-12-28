"""GitHub Pages serves site/ alone, so its pages may not reach outside it.

../tokens/base.css worked from disk, but on the server it loaded the tokens of
the site one level up.
"""

import re
import unittest
from pathlib import Path

SITE = Path(__file__).resolve().parent.parent / "site"


class Site(unittest.TestCase):
    def test_pages_load_only_files_that_ship(self):
        for page in SITE.glob("*.html"):
            for ref in re.findall(r'(?:href|src)="([^"#:]+)"', page.read_text()):
                with self.subTest(page=page.name, ref=ref):
                    self.assertFalse(ref.startswith(("..", "/")))
                    self.assertTrue((SITE / ref).is_file())


if __name__ == "__main__":
    unittest.main()
