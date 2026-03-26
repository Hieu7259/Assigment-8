class Elevator:
    def __init__(self, current_floor=1, top_floor=5, bottom_floor=1):
        self.current_floor = current_floor
        self.top_floor = top_floor
        self.bottom_floor = bottom_floor

    def move_to_floor(self, target_floor):
        while self.current_floor != target_floor:
            if self.current_floor < target_floor and self.current_floor < self.top_floor:
                self.current_floor += 1
                print(f"Moving up to floor {self.current_floor}")
            elif self.current_floor > target_floor and self.current_floor > self.bottom_floor:
                self.current_floor -= 1
                print(f"Moving down to floor {self.current_floor}")
            else:
                break

class Building:
    def __init__(self, top_floors, bottom_floors, num_elevators):
        self.elevators = [Elevator(top_floor=top_floors, bottom_floor=bottom_floors) for _ in range(num_elevators)]

    def run_elevator(self, elevator_index, target_floor):
        if 0 <= elevator_index < len(self.elevators):
            self.elevators[elevator_index].move_to_floor(target_floor)
        else:
            print("Invalid elevator index")
    def fire_alarm(self):
        for elevator in self.elevators:
            elevator.move_to_floor(1)
            print("There's fire! Setting all elevators to floor 1!")
new_building = Building(top_floors=10, bottom_floors=1, num_elevators=3)
new_building.fire_alarm()
