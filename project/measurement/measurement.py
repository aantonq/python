from abc import ABC, abstractmethod 
from datetime import datetime
from project.colors.colors import color_status
from functools import total_ordering
from project.validator.validator import validator_int_or_float,validator_str, validator_Location

'''Абстрактний клас Measurement'''
class Measurement(ABC):

    def __init__(self,value,unit,location):# створення об'єкта
        self.value=validator_int_or_float(value)
        self.unit=validator_str(unit)
        self.location=validator_Location(location)
        self.time = datetime.now() 

    @ abstractmethod
    def quality_index(self):# повертає індекс якості вимірювання
        return 0
    
    def is_safe(self):# повертає булеве значення чи вимірювання в межах норми
        return None
    
    @total_ordering
    def __eq__(self, other):# порівняння вимірювань
        return self.quality_index()==other.quality_index() 
    
    def __lt__(self,other):#порівняння вимірювань
        return self.quality_index()< other.quality_index()
    
    def __str__(self):# вивід для користувача
        return f"{self.value} {self.unit} ({self.time}) . Знаходиться в межах норми: {color_status(self.is_safe())}"
    
    def __repr__(self):# вивід для розробника
        return f"Measurement: ({self.value})({self.unit})" 
    


        