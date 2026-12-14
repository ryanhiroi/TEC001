class Car:
    def __init__(self, registration_number, max_speed):
        self.registration_number = registration_number
        self.max_speed = max_speed
        self.speed = 0
        self.distance = 0


car = Car("ABC-123", 142)
print(f"Registration number: {car.registration_number}")
print(f"Maximum speed: {car.max_speed} km/h")
print(f"Current speed: {car.speed} km/h")
print(f"Travelled distance: {car.distance} km")
