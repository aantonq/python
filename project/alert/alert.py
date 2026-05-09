from project.alert.Enum import AlertLevel
from project.colors.colors import LEVEL_COLORS 
from project.validator.validator import validator_MonitorStation

''' Клас Alert '''
class Alert:
    def __init__(self,station):# створення повідомлення попередження
        self.station=validator_MonitorStation(station) 

    def type_alert(self):# призначення типy тривоги. підрахувавши середне індеків якості вимірювання призначаємо тип повідомлення
        self.avg=self.station.average()

        if self.avg<=50:
            return AlertLevel.CRITICAL
        elif self.avg <= 150:
            return AlertLevel.DANGER
        elif self.avg <= 250:
            return AlertLevel.WARNING 
        else:
            return AlertLevel.INFO
        
        
    def __str__(self):# вивід для користувача
        return  LEVEL_COLORS[self.type_alert()]+ f"{self.type_alert()} : {self.station}"
    
    def __repr__(self):# вивід для розробника
        return f"class Alert ({self.station})"

    
        