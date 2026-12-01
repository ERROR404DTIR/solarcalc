import unittest
from main import estimate

class SolarCalcTests(unittest.TestCase):
    def test_one_hour_energy(self):
        rows=[{"timestamp":"2026-06-01T10:00:00Z","ghi_w_m2":"500"},{"timestamp":"2026-06-01T11:00:00Z","ghi_w_m2":"500"}]
        self.assertAlmostEqual(estimate(rows,2,0.8)["total_kwh"],0.8)
    def test_requires_two_samples(self):
        with self.assertRaises(ValueError): estimate([{"timestamp":"2026-06-01T10:00:00Z","ghi_w_m2":"500"}],2,0.8)
    def test_ratio_range(self):
        with self.assertRaises(ValueError): estimate([{"timestamp":"2026-06-01T10:00:00Z","ghi_w_m2":"1"},{"timestamp":"2026-06-01T11:00:00Z","ghi_w_m2":"1"}],2,1.2)
if __name__=="__main__": unittest.main()
