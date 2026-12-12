import unittest
from fitexpert import recommend


class SizingTests(unittest.TestCase):
    def test_policy(self):
        inputs = dict(bust=32.5, waist=25.5, hips=35.5, fabric="lace_overlay")
        self.assertEqual(recommend(**inputs).size, "S")
        self.assertEqual(recommend(**inputs, policy_bias=False).size, "XS")

    def test_correction(self):
        self.assertEqual(
            recommend(32, 25, 35, fabric="jersey_knit", runs_small=True).verdict,
            "SIZE UP",
        )

    def test_proportions(self):
        self.assertEqual(recommend(33, 23, 34, fabric="jersey_knit").verdict, "REVIEW")

    def test_stretch(self):
        self.assertEqual(recommend(44, 35, 45, fabric="jersey_knit").verdict, "REVIEW")
        self.assertEqual(
            recommend(44, 35, 45, fabric="beaded_embellished").verdict, "FIT RISK"
        )

    def test_limit(self):
        self.assertEqual(recommend(43, 36, 46, fabric="lace_overlay").verdict, "REVIEW")

    def test_invalid(self):
        for n in (0, -1, float("nan"), float("inf")):
            with self.assertRaises(ValueError):
                recommend(n, 25, 35, fabric="lace_overlay")
        with self.assertRaises(ValueError):
            recommend(32, 25, 35, fabric="unknown")
