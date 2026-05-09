from project.location.location import Location
from project.measurement.waterQuality.waterquality import WaterQuality
from project.measurement.noiseLevel.noiselevel import NoiseLevel
from project.measurement.airQuality.airquality import AirQuality
from project.monitoringStation.monitorstation import MonitorStation
from project.monitoringSystem.monitorSystem import MonitoringSystem

''' Тестування коду ''' 

if __name__=="__main__":
    loc1=Location("Асканія-Нова",90,180,"заповідник")
    loc2=Location("Київ",30,70,"город")
    loc3=Location("Одеса",30,90,"житлова зона")
    loc4=Location("Лісопарк",10,100,"парк")
    m1= WaterQuality(7,loc1)
    m2=WaterQuality(10,loc2)
    m3=AirQuality(12,loc1)
    m4=NoiseLevel(100,loc2)
    m5=NoiseLevel(50,loc1)
    m6=WaterQuality(12,loc3)
    m7=AirQuality(40,loc3)
    m8=NoiseLevel(80,loc4)
    m9=AirQuality(40,loc4)
    m10=WaterQuality(7,loc4)
    station1= MonitorStation(loc1)
    station2=MonitorStation(loc2)
    station3=MonitorStation(loc3)
    station4=MonitorStation(loc4)
    station1.take_measurement(m1)
    station1.take_measurement(m3)
    station1.take_measurement(m5)
    station2.take_measurement(m2)
    station2.take_measurement(m4)
    station3.take_measurement(m6)
    station3.take_measurement(m7)
    station4.take_measurement(m8)
    station4.take_measurement(m9)
    station4.take_measurement(m10)
    system=MonitoringSystem()
    system.add(station1)
    system.add(station2)
    system.add(station3)
    system.add(station4)
    system.check_all()
    system.report()