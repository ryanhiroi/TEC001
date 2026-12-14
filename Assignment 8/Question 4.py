import random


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


class Race:
    def __init__(self, name, distance, cars):
        self.name = name
        self.distance = distance
        self.cars = cars

    def hour_passes(self):
        for car in self.cars:
            car.accelerate(random.randint(-10, 15))
            car.drive(1)

    def print_status(self):
        print(f"{'Registration':<15}{'Max speed':>12}{'Speed':>10}{'Distance':>12}")
        for car in self.cars:
            print(f"{car.registration_number:<15}{car.max_speed:>12}{car.speed:>10}{car.distance:>12}")

    def race_finished(self):
        for car in self.cars:
            if car.distance >= self.distance:
                return True
        return False


cars = []
for i in range(10):
    cars.append(Car(f"ABC-{i + 1}", random.randint(150, 200)))

race = Race("Grand Demolition Derby", 8000, cars)
hours = 0
finished = False
while not finished:
    race.hour_passes()
    hours += 1
    finished = race.race_finished()
    if hours % 10 == 0 and not finished:
        print(f"\n{race.name} - {hours} hours")
        race.print_status()

print(f"\n{race.name} finished after {hours} hours")
race.print_status()
