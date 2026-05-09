from enum import Enum
#повідомлення для станції
class AlertLevel(Enum):
    
    INFO = "Інформація"
    WARNING = "Попередження"
    DANGER = "Небезпека"
    CRITICAL = "Критично" 



    def __str__(self): 
        return self.value

    


