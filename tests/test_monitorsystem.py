from project.location.location import Location
from project.monitoringStation.monitorstation import MonitorStation
import unittest
from project.measurement.airQuality.airquality import AirQuality
from project.measurement.noiseLevel.noiselevel import NoiseLevel
from project.measurement.waterQuality.waterquality import WaterQuality
from project.monitoringSystem.monitorSystem import MonitoringSystem
''' Тест для класа MonitoringSystem '''
class TestMonitoringSystem(unittest.TestCase):
    def setUp(self):
        self.loc=Location("Kyiv",90,-180,"park")
        self.w=WaterQuality(10,self.loc)
        self.n=NoiseLevel(60,self.loc)
        self.a=AirQuality(12,self.loc)
        self.station1=MonitorStation(self.loc)
        self.station2=MonitorStation(self.loc)
        self.station1.take_measurement(self.a)
        self.station1.take_measurement(self.w)
        self.station1.take_measurement(self.n)
        self.w2=WaterQuality(7,self.loc)
        self.n2=NoiseLevel(80,self.loc)
        self.a2=AirQuality(35,self.loc)
        self.station2.take_measurement(self.a2)
        self.station2.take_measurement(self.w2)
        self.station2.take_measurement(self.n2)
        self.station3=MonitorStation(self.loc)
        self.system=MonitoringSystem()
        self.system.add(self.station1)
        self.system.add(self.station2)
        self.system.add(self.station3)
        self.system.check_all()
 
#-------------------------- тести методів ------------------------------------------------------

    def test_add(self):
        self.assertEqual(self.system.stations,[self.station1,self.station2,self.station3])

    def test_check_all(self):
        self.assertEqual([a.station for a in self.system.alerts], [self.station1, self.station2])

    def test_len(self):
        self.assertEqual(self.system.__len__(),3)

#------------------------------- валідація -----------------------------

    def test_invalid_station(self):
        with self.assertRaises(TypeError):
            self.system.add(123)


if __name__ == "__main__":
    unittest.main()

    

    


        
        
