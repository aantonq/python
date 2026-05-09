import unittest
from project.measurement.waterQuality.waterquality import WaterQuality
from project.location.location import Location
from project.colors.colors import color_status
''' Тести для класа WaterQuality'''
class TestWaterQuality(unittest.TestCase):
    def setUp(self):
        self.loc=Location("Kyiv",90,-180,"park")
        self.w1=WaterQuality(0,self.loc)
        self.w2=WaterQuality(3,self.loc)
        self.w3=WaterQuality(6,self.loc)
        self.w4=WaterQuality(7,self.loc)
        self.w5=WaterQuality(13,self.loc)
        self.w6=WaterQuality(10,self.loc)
        self.w7=WaterQuality(8,self.loc)

#------------------------- тести методів ---------------------------------

    def test_init(self):
        self.assertIsInstance(self.loc,Location)
        self.assertIsInstance(self.w1,WaterQuality)
        self.assertEqual(self.w1.value, 0)
        self.assertEqual(self.w1.unit,"pH")
        self.assertEqual(self.w1.location,self.loc)

    def test_quality_index(self):
        self.assertEqual(self.w1.quality_index(),0)
        self.assertEqual(self.w2.quality_index(),100)
        self.assertEqual(self.w3.quality_index(),200)
        self.assertEqual(self.w4.quality_index(),300)
        self.assertEqual(self.w5.quality_index(),0)
        self.assertEqual(self.w6.quality_index(),100)
        self.assertEqual(self.w7.quality_index(),200)

    def test_is_safe(self):
        self.assertEqual(self.w1.is_safe(),False)
        self.assertEqual(self.w2.is_safe(),False)
        self.assertEqual(self.w3.is_safe(),True)
        self.assertEqual(self.w4.is_safe(),True)
        self.assertEqual(self.w5.is_safe(),False)
        self.assertEqual(self.w6.is_safe(),False)
        self.assertEqual(self.w7.is_safe(),True)

#---------------------------- str and repr -------------------------------------------

    def test__str__(self):
        text=f"{self.w1.value} {self.w1.unit} ({self.w1.time}) . Знаходиться в межах норми: {color_status(self.w1.is_safe())}"
        self.assertEqual(text,self.w1.__str__())
        text=f"{self.w4.value} {self.w4.unit} ({self.w4.time}) . Знаходиться в межах норми: {color_status(self.w4.is_safe())}"
        self.assertEqual(text,self.w4.__str__()) 

    def test_repr(self):
        text=f"Measurement: ({self.w3.value})({self.w3.unit})"
        self.assertEqual(text,self.w3.__repr__())

#------------------------------ валідація ----------------------------------

    def test_invalid_loc(self):
        with self.assertRaises(TypeError):
            WaterQuality(10,)

    def test_invalid_value(self):
        with self.assertRaises(ValueError):
            WaterQuality(-10,self.loc)
        with self.assertRaises(TypeError):
            WaterQuality("1",self.loc)
        with self.assertRaises(ValueError):
            WaterQuality(34,self.loc)
        

    def test_invalid_unit(self):
        with self.assertRaises(TypeError):
            WaterQuality(10,"",self.loc)
        with self.assertRaises(TypeError):
            WaterQuality(10,12,self.loc)

if __name__ == "__main__":
    unittest.main()

    