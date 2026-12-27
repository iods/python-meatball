import unittest

from dark.fortune.analyze import summarize


class FortuneTests(unittest.TestCase):
    def test_empty_collection(self):
        self.assertEqual(summarize([]), "Fortunes: 0")

    def test_missing_numbers_and_unknown_restaurant(self):
        rows = [
            dict(color="Red", restaurant="Unknown", condition=3, numbers=""),
            dict(color="Red", restaurant="Bee", condition=4, numbers=[9, 2]),
        ]
        report = summarize(rows)
        self.assertIn("Colors: Red (2)", report)
        self.assertIn("Restaurants: Bee (1), Unknown (1)", report)
        self.assertIn("Conditions: 3 (1), 4 (1)", report)
        self.assertIn("With lucky numbers: 1/2", report)
        self.assertIn("Most common lucky numbers: 2 (1), 9 (1)", report)

    def test_counts_fortunes_not_repeated_numbers_on_one_slip(self):
        row = dict(color="Black", restaurant="Bee", condition=5)
        rows = [dict(row, numbers=[8, 8, 3]), dict(row, numbers=[3])]
        self.assertEqual(summarize(rows).splitlines()[-1],
                         "Most common lucky numbers: 3 (2)")

    def test_no_lucky_numbers(self):
        rows = [dict(color="Blue", restaurant="Unknown", condition=1, numbers="")]
        self.assertIn("With lucky numbers: 0/1", summarize(rows))
        self.assertNotIn("Most common lucky numbers", summarize(rows))
