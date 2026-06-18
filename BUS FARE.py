class parent:
    def __init__(self,name,max_speed,mileage,bus_fare):
        self.max_speed=max_speed
        self.mileage= mileage
        self.name=name
        self.bus_fare=bus_fare
          
class bus(parent):
    pass

school_bus=bus("school bus",180,13,50)

print("Vehicle name=",school_bus.name, "maximum speed=",school_bus.max_speed , "mileage=",school_bus.mileage)
print("bus_fare=",school_bus.bus_fare)
