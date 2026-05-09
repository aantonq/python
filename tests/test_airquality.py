import unittest
from project.measurement.airQuality.airquality  import AirQuality
from project.location.location import Location
from project.colors.colors import color_status
''' Тести для класа AirQuality'''
class TestAirQuality(unittest.TestCase):
    def setUp(self):
        self.loc=Location("Kyiv",90,-180,"park")
        self.measurement=AirQuality(10,self.loc)
        self.m2=AirQuality(30,self.loc)
        self.m3=AirQuality(40,self.loc)
        self.m4=AirQuality(324,self.loc)

#------------------------- тести методів -------------------------------------------------------------

    def test_init(self):
        self.assertIsInstance(self.loc,Location)
        self.assertIsInstance(self.measurement,AirQuality)
        self.assertEqual(self.measurement.value, 10)
        self.assertEqual(self.measurement.unit,"мкг/м³")
        self.assertEqual(self.measurement.location,self.loc)

    def test_quality_index(self):
        self.assertEqual(self.measurement.quality_index(),300)
        self.assertEqual(self.m2.quality_index(),200)
        self.assertEqual(self.m3.quality_index(),100)
        self.assertEqual(self.m4.quality_index(),0)

    def test_is_safe(self):
        self.assertEqual(self.measurement.is_safe(),True)
        self.assertEqual(self.m2.is_safe(),True)
        self.assertEqual(self.m3.is_safe(),False)
        self.assertEqual(self.m4.is_safe(),False) 

#---------------------- str and repr ---------------------------------------
    
    def test__str__(self):
        text=f"{self.m2.value} {self.m2.unit} ({self.m2.time}) . Знаходиться в межах норми: {color_status(self.m2.is_safe())}"
        self.assertEqual(text,self.m2.__str__())
        text=f"{self.m3.value} {self.m3.unit} ({self.m3.time}) . Знаходиться в межах норми: {color_status(self.m3.is_safe())}"
        self.assertEqual(text,self.m3.__str__())

    def test_repr(self):
        text=f"Measurement: ({self.m3.value})({self.m3.unit})"
        self.assertEqual(text,self.m3.__repr__())

#------------------------------ валідація -----------------------------------------

    def test_invalid_loc(self):
        with self.assertRaises(TypeError):
            AirQuality(10,)

    def test_invalid_value(self):
        with self.assertRaises(ValueError):
            AirQuality(-10,self.loc)
        with self.assertRaises(TypeError):
            AirQuality("1",self.loc)

    def test_invalid_unit(self):
        with self.assertRaises(TypeError):
            AirQuality(10,"",self.loc) 
        with self.assertRaises(TypeError):
            AirQuality(10,12,self.loc)


if __name__ == "__main__":
    unittest.main()

        





        

        

