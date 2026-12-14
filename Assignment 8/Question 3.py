class Elevator:
    def __init__(self, bottom_floor, top_floor):
        self.bottom_floor = bottom_floor
        self.top_floor = top_floor
        self.current_floor = bottom_floor

    def go_to_floor(self, floor):
        if floor < self.bottom_floor or floor > self.top_floor:
            print(f"Floor {floor} does not exist")
            return
        while self.current_floor < floor:
            self.floor_up()
        while self.current_floor > floor:
            self.floor_down()

    def floor_up(self):
        self.current_floor += 1
        print(f"Elevator is at floor {self.current_floor}")

    def floor_down(self):
        self.current_floor -= 1
        print(f"Elevator is at floor {self.current_floor}")


class Building:
    def __init__(self, bottom_floor, top_floor, elevator_count):
        self.bottom_floor = bottom_floor
        self.top_floor = top_floor
        self.elevators = []
        for i in range(elevator_count):
            self.elevators.append(Elevator(bottom_floor, top_floor))

    def run_elevator(self, number, floor):
        print(f"Elevator {number} going to floor {floor}")
        self.elevators[number - 1].go_to_floor(floor)

    def fire_alarm(self):
        print("Fire alarm! All elevators going to the bottom floor")
        for i in range(len(self.elevators)):
            self.run_elevator(i + 1, self.bottom_floor)


building = Building(1, 8, 3)
building.run_elevator(1, 5)
building.run_elevator(2, 3)
building.run_elevator(3, 7)
building.fire_alarm()
