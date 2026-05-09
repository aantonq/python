from project.measurement.measurement import Measurement
'''Клас AirQuality '''
class AirQuality(Measurement):
    def __init__(self, value, location):# створення об'єкту 
        super().__init__(value, "мкг/м³", location)  
 

    def quality_index(self):# повертає індекс якості вимірювання (чим менше число повертається тим гірше значення вимірювання)
        if self.value<12:
            return 300
        elif self.value<35:
            return 200
        elif self.value<55:
            return 100
        else:
            return 0
        
    def is_safe(self):# повертає булеве значення чи вимірювання в межах норми
        return self.value<35  
        