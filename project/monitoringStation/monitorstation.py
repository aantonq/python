from project.validator.validator import validator_Location,validator_Measurement
'''Клас MonitorStation ''' 
class MonitorStation:
    def __init__(self,location):# створення станції
        self.location=validator_Location(location)
        self.measurements=[]

    def take_measurement(self,measurement):# додавання до списку вимірювання
        measurement= validator_Measurement(measurement)
        self.measurements.append(measurement)
        
    
    def average(self):# розрахунок середнього індекса якості 
        if not self.measurements:
            return 0
        else:
            sum_value=sum(m.quality_index() for m in self.measurements)
            return sum_value/len(self.measurements)
        
    def __str__(self):# вивід для користувача
        return f"{self.location}" 
    def __repr__(self):# вивід для розробника
        return f"class MonitorStation ({self.location})"
    


    
        