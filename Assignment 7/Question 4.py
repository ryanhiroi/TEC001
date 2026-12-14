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


def race():
    cars = []
    for i in range(10):
        cars.append(Car(f"ABC-{i + 1}", random.randint(150, 200)))

    finished = False
    while not finished:
        for car in cars:
            car.accelerate(random.randint(-10, 15))
            car.drive(1)
            if car.distance >= 10000:
                finished = True

    print(f"{'Registration':<15}{'Max speed':>12}{'Speed':>10}{'Distance':>12}")
    for car in cars:
        print(f"{car.registration_number:<15}{car.max_speed:>12}{car.speed:>10}{car.distance:>12}")


race()
