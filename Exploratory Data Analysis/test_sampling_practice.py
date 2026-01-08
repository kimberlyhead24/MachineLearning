import unittest
import pandas as pd
from .sampling_practice import draw_sample

class TestSamplingPractice(unittest.TestCase):

    def test_draw_sample_reproducible(self):
        df = pd.DataFrame({"x": [1, 2, 3, 4, 5]})
        s1 = draw_sample(df, n=2, seed=123)
        s2 = draw_sample(df, n=2, seed=123)
        self.assertEqual(s1.index.tolist(), s2.index.tolist())

if __name__ == "__main__":
    unittest.main()