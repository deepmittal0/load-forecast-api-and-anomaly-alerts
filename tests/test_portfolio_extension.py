import unittest
from load_forecast import seasonal_forecast,anomaly,mape
class TestLoad(unittest.TestCase):
    def test_forecast(self): self.assertEqual(seasonal_forecast([1,2,3,4],2),3)
    def test_alert(self): self.assertTrue(anomaly(150,100,[-2,0,2]))
    def test_normal(self): self.assertFalse(anomaly(100,100,[-2,0,2]))
    def test_mape(self): self.assertEqual(mape([100],[90]),10)
    def test_zero(self): self.assertIsNone(mape([0],[1]))
    def test_short(self):
        with self.assertRaises(ValueError): seasonal_forecast([1],2)
