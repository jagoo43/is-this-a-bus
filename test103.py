class vehicle:
    def __init__(self,name,maxspeed,mileage):
        self.name=name
        self.maxspeed=maxspeed
        self.mileage=mileage
class Bus(vehicle):
        pass
schoolbus=Bus("school volvo",70,8)
print(schoolbus.name)
print(schoolbus.maxspeed)
print(schoolbus.mileage)