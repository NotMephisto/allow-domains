import contextlib
import importlib.util
import io
import sys
import tempfile
import types
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
sys.modules.setdefault("tldextract", types.SimpleNamespace())

from convert import list_output_name

spec = importlib.util.spec_from_file_location("sort_lists", ROOT / "sort-lists.py")
sort_lists = importlib.util.module_from_spec(spec)
spec.loader.exec_module(sort_lists)


class ListOutputNameTests(unittest.TestCase):
    def test_duplicate_names_are_namespaced(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            for directory in ("Gaming/Categories", "Gaming/Services"):
                path = root / directory / "Cloud_Gaming.lst"
                path.parent.mkdir(parents=True)
                path.touch()

            self.assertEqual(
                list_output_name(
                    "Gaming/Categories",
                    "Cloud_Gaming.lst",
                    ["Gaming/Categories", "Gaming/Services"],
                ),
                "Gaming_Categories_Cloud_Gaming",
            )

    def test_unique_names_are_preserved(self):
        self.assertEqual(
            list_output_name("Categories", "Anime.lst", ["Categories", "Services"]),
            "Anime",
        )


class SortListTests(unittest.TestCase):
    def test_case_insensitive_duplicates_are_reported_and_sorted(self):
        output = io.StringIO()
        with contextlib.redirect_stdout(output):
            result = sort_lists.sort_content("B.example\nb.EXAMPLE\na.example\n")

        self.assertEqual(result, "a.example\nb.EXAMPLE\n")
        self.assertIn("b.EXAMPLE", output.getvalue())
        self.assertIn("duplicate of B.example", output.getvalue())


if __name__ == "__main__":
    unittest.main()
