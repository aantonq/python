
from project.validator.validator import validator_for_x,validator_for_y, validator_str
''' Клас Location'''
class Location:

    def __init__(self,name,x,y,type):#створення об'єкта
        self.name = validator_str(name)
        self.x = validator_for_x(x) 
        self.y = validator_for_y(y)
        self.type = validator_str(type)

    def __str__(self):# вивід об'єкту для користувача
        return f"{self.name} ({self.x} , {self.y}) {self.type}"
    def __repr__(self):# вивід для розробника
        return f"Location :({self.name}) (({self.x} , {self.y})) ({self.type})"