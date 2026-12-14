class Car:
    def __init__(self, registration_number, max_speed):
        self.registration_number = registration_number
        self.max_speed = max_speed
        self.speed = 0
        self.distance = 0

    def accelerate(self, change):
        self.speed += change
        if self.speed > self.max_speed:
            self.speed = self.max_speed
        elif self.speed < 0:
            self.speed = 0

    def drive(self, hours):
        self.distance += self.speed * hours


car = Car("ABC-123", 142)
car.accelerate(30)
car.accelerate(70)
car.accelerate(50)
print(f"Current speed: {car.speed} km/h")
car.drive(1.5)
print(f"Travelled distance: {car.distance} km")
car.accelerate(-200)
print(f"Final speed: {car.speed} km/h")
