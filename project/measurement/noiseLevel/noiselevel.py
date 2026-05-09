from project.measurement.measurement import Measurement
from project.colors.colors import color_status
''' Клас NoiseLevel'''
class NoiseLevel(Measurement):
    def __init__(self, value, location):# створення об'єкту  
        super().__init__(value, "дБ", location) 

    def quality_index(self):# повертає індекс якості вимірювання (чим менше число повертається тим гірше значення вимірювання)
        if self.value<=60:
            return 300
        elif self.value<=80:
            return 200
        elif self.value<=100:
            return 100
        else:
            return 0
        
    def is_safe(self):# повертає булеве значення чи вимірювання в межах норми
        return self.value<=60
    
    def noise_sources(self):# спеціально для вимірювання звуку. повертає рядок джерела звуку
        if self.value<=10:
            return "Дихання"
        elif self.value<=20: 
            return "Тікання годинника"
        elif self.value<=40:
            return "Тихий офіс"
        elif self.value<=60:
            return "Гучна розмова"
        elif self.value<=80:
            return "Крики шумної компанії"  
        elif self.value<=100:
            return "Концерт"
        elif self.value<=120:
            return "Гвинтокрил"
        elif self.value>120:
            return "Двигун літака"
        
    def __str__(self):# вивід для користувача
        return f"{self.value} {self.unit} (як {self.noise_sources()}) ({self.time}). Знаходиться в межах норми: {color_status(self.is_safe())}" 

    




    