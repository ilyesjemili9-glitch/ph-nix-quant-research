import unittest
from phoenix import Trade, simulate

class SimulationTests(unittest.TestCase):
    def test_cost(self):
        self.assertAlmostEqual(simulate([Trade(100, 100)])["equity"][-1], 9998)
    def test_short(self):
        self.assertAlmostEqual(simulate([Trade(100, 90, -1)], cost_bps=0)["total_return"], .01)
    def test_drawdown(self):
        self.assertAlmostEqual(simulate([Trade(100, 90)], cost_bps=0)["max_drawdown"], .01)
    def test_invalid(self):
        with self.assertRaises(ValueError):
            simulate([Trade(0, 100)])
    def test_empty(self):
        self.assertEqual(simulate([])["total_return"], 0)
