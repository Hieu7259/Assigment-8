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


h = Elevator()
h.move_to_floor(5)
h.move_to_floor(1)
