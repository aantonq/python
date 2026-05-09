from project.alert.alert import Alert
from project.validator.validator import validator_MonitorStation
from colorama import Fore, init
init(autoreset=True) 
''' Клас MonitoringSystem '''
class MonitoringSystem:
    def __init__(self):#створення системи
        self.stations=[]
        self.alerts=[]

    def add(self,station):# додавання станцій
        station=validator_MonitorStation(station)
        self.stations.append(station)

    def check_all(self):# перевірити всі станції
        self.alerts.clear()
        for station in self.stations:
            if not station.measurements:
                continue

            alert=Alert(station)
            self.alerts.append(alert)
            

    def __len__(self):# повернення кількості станцій в системі
        return len(self.stations)

    def report(self):# вивід звіту
        print(Fore.CYAN +"==============REPORT===========")
        print(f"Кількість станцій: {self.__len__()}")
        for i in range(self.__len__()):
            alert=self.alerts[i]
            print(f"{i+1}.",alert)
            station=self.stations[i]
            for m in station.measurements:
                print(m)
        print(Fore.CYAN + "================================")
        
