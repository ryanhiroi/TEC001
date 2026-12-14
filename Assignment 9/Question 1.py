class Ride:
    def __init__(self, driver_name, distance_km):
        self.driver_name = driver_name
        self.distance_km = distance_km

    def calculate_fare(self):
        return 0

    def ride_type(self):
        return "Ride"

    def print_receipt(self):
        fare = self.calculate_fare()
        print(f"[{self.ride_type()}] Driver: {self.driver_name} | {self.distance_km} km | Fare: {fare:,.0f} VND")


class BikeRide(Ride):
    def __init__(self, driver_name, distance_km):
        super().__init__(driver_name, distance_km)

    def calculate_fare(self):
        return 12000 + 4500 * self.distance_km

    def ride_type(self):
        return "Bike"


class CarRide(Ride):
    def __init__(self, driver_name, distance_km, seats):
        super().__init__(driver_name, distance_km)
        self.seats = seats

    def calculate_fare(self):
        if self.seats == 4:
            return 25000 + 10000 * self.distance_km
        return 30000 + 13000 * self.distance_km

    def ride_type(self):
        return f"Car {self.seats}-seat"


class PremiumCarRide(CarRide):
    def calculate_fare(self):
        return CarRide.calculate_fare(self) * 1.2

    def ride_type(self):
        return f"Premium {self.seats}-seat"


rides = [
    BikeRide("Minh", 5),
    CarRide("Lan", 10, 4),
    CarRide("Tuan", 8, 7),
    PremiumCarRide("Hoa", 10, 4),
    PremiumCarRide("Nam", 8, 7),
]

for ride in rides:
    ride.print_receipt()
