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


elevator = Elevator(1, 10)
elevator.go_to_floor(5)
elevator.go_to_floor(elevator.bottom_floor)
