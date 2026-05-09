from project.location.location import Location
from project.monitoringStation.monitorstation import MonitorStation
import unittest
from project.measurement.airQuality.airquality import AirQuality
from project.measurement.noiseLevel.noiselevel import NoiseLevel
from project.measurement.waterQuality.waterquality import WaterQuality
''' Тести для класа MonitorStation'''
class TestStation(unittest.TestCase):

    def setUp(self):
        self.loc=Location("Kyiv",90,-180,"park")
        self.w=WaterQuality(10,self.loc)
        self.n=NoiseLevel(60,self.loc)
        self.a=AirQuality(12,self.loc)
        self.station1=MonitorStation(self.loc)
        self.station2=MonitorStation(self.loc)

#------------------------- тести методів ------------------------------------

    def test_init(self):
        self.assertIsInstance(self.loc,Location)
        self.assertEqual(self.station1.location,self.loc)

    def test_take__measurement(self):
        self.station1.take_measurement(self.a)
        self.station1.take_measurement(self.w)
        self.station1.take_measurement(self.n)
        self.assertEqual(self.station1.measurements,[AirQuality(12,self.loc),WaterQuality(10,self.loc),NoiseLevel(60,self.loc)])

    def test_average(self):
        self.station1.take_measurement(self.a)
        self.station1.take_measurement(self.w)
        self.station1.take_measurement(self.n)
        self.assertEqual(self.station1.average(),200)
        self.assertEqual(self.station2.average(),0)

#--------------- str and repr --------------------------------------------------
    
    def test_str(self):
        text=f"{self.station1.location}"
        self.assertEqual(self.station1.__str__(),text)

    def test_repr(self):
        text=f"class MonitorStation ({self.station1.location})"
        self.assertEqual(self.station1.__repr__(),text)

#-------------------------------- валідація -----------------------------------
    
    def test_invalid_loc(self):
        with self.assertRaises(TypeError):
            MonitorStation(123)
        with self.assertRaises(TypeError):
            MonitorStation("loc")

    def test_invalid_measurement(self):
        with self.assertRaises(TypeError):
            self.station1.take_measurement(123)

    
        
if __name__ == "__main__":
    unittest.main()

        



        



