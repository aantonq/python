'''  Функції для валідації   '''

def validator_int_or_float(value):#перевірка на число
    if not isinstance(value,(int,float)):
        raise TypeError(f"{value} повинно бути числом ")
    if value<0:
        raise ValueError(f"{value} повинно бути більше 0 ")
    return value 

def validator_str(value):#перевірка на рядок
    if not isinstance(value,str):
        raise TypeError(f"{value} повинно бути рядком ")
    
    if not value or not value.strip():
        raise TypeError(f"{value} не може бути порожнім")
    return value.strip()

    
def validator_for_x(x):#перевірка х для класа Location
    if not isinstance(x,(int,float)) or not -90<=x<=90:
        raise ValueError("Х це число що не може виходити за межі -90<=x<=90")
    return x

def validator_for_y(y):#перевірка у для класа Location
    if not isinstance(y,(int,float)) or not -180<=y<=180:
        raise ValueError("У це число що не може виходити за межі -180<=y<=180")
    return y

def validator_Location(object):# перевірка об'єкта класа Location
    from project.location.location import Location
    if not isinstance(object,Location):
        raise TypeError(f"{object} це об'єкт класу Location")
    return object 

def validator_MonitorStation(object):#перевірка об'єкта класа MonitorStation
    from  project.monitoringStation.monitorstation import MonitorStation
    if not isinstance(object,MonitorStation):
        raise TypeError(f"{object} це об'єкт класу MonitorStation")
    return object
    
def validator_Measurement(object):#перевірка об'єкта класа Measurement
    from project.measurement.measurement import Measurement
    if not isinstance(object,Measurement):
        raise TypeError(f"{object} це об'єкт класу Measurement")
    return object

    
