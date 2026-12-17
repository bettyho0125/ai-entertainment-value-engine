import io
import unittest
from unittest.mock import patch

import comparables as app


FILM = dict(id=11, title="A & B", original_title="AB", release_date="2012-02-03")
SEARCH = dict(total_pages=1, results=[FILM])


class ComparisonTests(unittest.TestCase):
    def run_csv(self, rows, responses):
        stream = io.StringIO("title,year,reason\n" + rows)
        with (patch("sys.argv", ["comparables.py", "-"]),
              patch("sys.stdin", stream),
              patch("sys.stdout", new_callable=io.StringIO) as output,
              patch("tmdb.token", return_value="fixture"),
              patch("tmdb.request", side_effect=responses) as request):
            code = app.main()
        return code, output.getvalue(), request.call_args_list

    def test_alias_duplicates_and_missing_data(self):
        code, text, calls = self.run_csv(
            "A & B,2012,premise|tone\nAB,2012,alias\nAB,2012,repeat",
            [SEARCH, dict(FILM, budget=0, revenue=None), SEARCH])
        self.assertEqual(code, 0)
        self.assertEqual(len(calls), 3)
        self.assertIn("A+%26+B", calls[0].args[0])
        self.assertEqual(text.count("Duplicate of"), 2)
        self.assertIn("Unknown | Unknown", text)
        self.assertIn("premise&#124;tone", text)

    def test_unresolved_and_partial_results(self):
        code, text, calls = self.run_csv(
            "A & B,2012,test\nAB,2011,test\nXY,2012,test\nAB,2012,test",
            [dict(SEARCH, total_pages=2),
             dict(total_pages=2, page=2, results=[dict(FILM, id=12)]),
             SEARCH, TimeoutError(), SEARCH, FILM])
        self.assertEqual(code, 1)
        for marker in ["Ambiguous", "No exact", "Network", "Matched"]:
            self.assertIn(marker, text)
        self.assertEqual(len(calls), 6)

    def test_detail_mismatch(self):
        code, text, _ = self.run_csv("AB,2012,test", [SEARCH, dict(FILM, id=99)])
        self.assertEqual(code, 1)
        self.assertIn("Unexpected TMDB", text)

    def test_validation_before_search(self):
        with self.assertRaises(ValueError):
            app.shortlist(io.StringIO("title,year,reason\nAB,2012,test\nCD,2000,"))
