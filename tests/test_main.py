import unittest
from src.main import analyze

class FunctionalAnalysisTest(unittest.TestCase):
    def test_sample_analysis_has_real_metrics(self):
        report=analyze()
        self.assertEqual(report["rows"],5)
        self.assertGreater(report["total"],0)
        self.assertGreaterEqual(report["maximum"],report["minimum"])

if __name__ == "__main__": unittest.main()
