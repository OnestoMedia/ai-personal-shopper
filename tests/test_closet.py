import sys
import tempfile
import unittest
from contextlib import redirect_stdout
from io import StringIO
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
import closet  # noqa: E402

SNEAKERS = {"name": "White sneakers", "type": ["sneakers"], "colors": ["white"]}


def item(n, **kw):
    return {"id": n, "name": f"piece {n}", "type": "sneakers", "color": "white", **kw}


class Gaps(unittest.TestCase):
    def test_owned_piece_closes_gap(self):
        self.assertEqual(closet.find_gaps([SNEAKERS], [item(1, color=" White ")]), [])

    def test_wish_does_not_count(self):
        self.assertEqual(len(closet.find_gaps([SNEAKERS], [item(1, wish=True)])), 1)

    def test_other_color_is_close(self):
        gap = closet.find_gaps([SNEAKERS], [item(1, color="gray")])[0]
        self.assertIn("different color", gap["close"][0])

    def test_unknown_color_is_not_a_match(self):
        gap = closet.find_gaps([SNEAKERS], [item(1, color=None)])[0]
        self.assertIn("color not filled in", gap["close"][0])

    def test_one_item_fills_one_piece_and_best_split_is_found(self):
        wide = {"name": "Any", "type": ["sneakers"], "colors": ["white", "gray"]}
        self.assertEqual(closet.find_gaps([wide, SNEAKERS], [item(1), item(2, color="gray")]), [])
        self.assertEqual(len(closet.find_gaps([wide, SNEAKERS], [item(1)])), 1)

    def test_count(self):
        self.assertEqual(closet.find_gaps([{**SNEAKERS, "count": 3}], [item(1)])[0]["short"], 2)


class Commands(unittest.TestCase):
    def run_cli(self, *args):
        out = StringIO()
        with redirect_stdout(out):
            closet.main(["--dir", self.dir, *args])
        return out.getvalue()

    def test_add_change_list_remove(self):
        with tempfile.TemporaryDirectory() as self.dir:
            self.run_cli("add", "--name", "Boots", "--type", "boots", "--wish")
            self.assertIn("[WISH]", self.run_cli("list"))
            self.run_cli("change", "1", "--no-wish", "--size", "9")
            self.assertIn("1 pieces owned", self.run_cli("list"))
            self.run_cli("remove", "1")
            self.assertIn("0 pieces owned", self.run_cli("list"))
            with self.assertRaises(SystemExit):
                self.run_cli("remove", "1")

    def test_other_word_for_type_is_reported(self):
        with tempfile.TemporaryDirectory() as self.dir:
            (Path(self.dir) / "key-pieces.json").write_text('[{"name": "Wide", "type": ["trousers"], "count": null}]')
            self.run_cli("add", "--name", "Brown pants", "--type", "pants")
            self.assertIn("Brown pants (pants)", self.run_cli("gaps"))

    def test_broken_file_names_the_file(self):
        with tempfile.TemporaryDirectory() as self.dir:
            (Path(self.dir) / "closet.json").write_text("[{,")
            with self.assertRaisesRegex(SystemExit, "closet.json"):
                self.run_cli("list")

    def test_example_folder_works(self):
        self.dir = str(Path(__file__).resolve().parents[1] / "example")
        self.assertIn("key pieces missing", self.run_cli("gaps"))


if __name__ == "__main__":
    unittest.main()
