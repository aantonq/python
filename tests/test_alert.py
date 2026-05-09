from project.location.location import Location
from project.monitoringStation.monitorstation import MonitorStation
import unittest
from project.measurement.airQuality.airquality import AirQuality
from project.measurement.noiseLevel.noiselevel import NoiseLevel
from project.measurement.waterQuality.waterquality import WaterQuality
from project.alert.alert import Alert
from project.alert.Enum import AlertLevel
from project.colors.colors import LEVEL_COLORS 
''' Тести для класа Alert'''
class TestAlert(unittest.TestCase):
    def setUp(self): 
        self.loc=Location("Kyiv",90,-180,"park")
        self.w=WaterQuality(10,self.loc)
        self.n=NoiseLevel(60,self.loc)
        self.a=AirQuality(12,self.loc)
        self.station1=MonitorStation(self.loc)
        self.station1.take_measurement(self.a)
        self.station1.take_measurement(self.w)
        self.station1.take_measurement(self.n)
        self.alert=Alert(self.station1)
        
#---------------------------- тести методів -----------------------------------------

    def test_init(self):
        self.assertIsInstance(self.station1,MonitorStation)
        self.assertEqual(self.alert.station,self.station1)

    def test_type_alert(self):
        self.assertEqual(self.alert.type_alert(),AlertLevel.WARNING)

#----------------------- str and repr ---------------------------------------------

    def test_str(self):
        text=LEVEL_COLORS[self.alert.type_alert()]+ f"{self.alert.type_alert()} : {self.alert.station}"
        self.assertEqual(self.alert.__str__(),text)

    def test_repr(self):
        text=f"class Alert ({self.alert.station})"
        self.assertEqual(self.alert.__repr__(),text)

#------------------------------- валідація ------------------------------------

    def test_invalid_station(self):
        with self.assertRaises(TypeError):
            Alert("13")



if __name__ == "__main__":
    unittest.main()

