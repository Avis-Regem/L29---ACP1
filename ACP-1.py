class Vehicle:

    def __init__(self, name, max_speed, ticket_fare):
        self.name=name 
        self.max_speed=max_speed
        self.ticket_fare=ticket_fare


class Bus(Vehicle):
    pass

School_bus=Bus("THE BUS OF BUSES, BUS THE BUS!!!!!", 180, 12)
print("VEHICLE NAME:", School_bus.name, "Speed:", School_bus.max_speed, "Ticket Fare:", School_bus.ticket_fare)