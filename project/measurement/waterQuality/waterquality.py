from project.measurement.measurement import Measurement
''' Клас  WaterQuality'''
class WaterQuality(Measurement):
    def __init__(self, value, location):# створення об'єкту 
        if not 0<=value<=14: 
            raise ValueError("РН води повино бути від 0 до 14") 
        super().__init__(value, "pH", location) 

    def quality_index(self):# повертає індекс якості вимірювання (чим менше число повертається тим гірше значення вимірювання)
        if 0<=self.value<=2 or 12<=self.value<=14:
            return 0
        elif 2<self.value<=4 or 10<=self.value<12:
            return 100 
        elif 4<self.value<=6 or 8<=self.value<10:
            return 200
        elif self.value==7:
            return 300
        
        
    def is_safe(self):# повертає булеве значення чи вимірювання в межах норми
        return 6<=self.value<=8
       
        
