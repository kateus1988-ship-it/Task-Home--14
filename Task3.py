class Autobus:
    def __init__(self, max_speed, max_passengers):
        self.max_speed = max_speed
        self.current_speed = 0
        self.max_passengers = max_passengers
        self.passengers = []
        self.free_seats = max_passengers
        self.seats = {i: None for i in range(1, max_passengers + 1)}

    @property
    def has_free_seats(self):
        return self.free_seats > 0

    def board_passenger(self, surname):
        if self.has_free_seats:
            for seat_number, occupant in self.seats.items():
                if occupant is None:
                    self.seats[seat_number] = surname
                    self.passengers.append(surname)
                    self.free_seats -= 1
                    print(f"{surname} посажен на место {seat_number}.")
                    return
        else:
            print("Нет свободных мест.")

    def disembark_passenger(self, surname):
        if surname in self.passengers:
            for seat_number, occupant in self.seats.items():
                if occupant == surname:
                    self.seats[seat_number] = None
                    self.passengers.remove(surname)
                    self.free_seats += 1
                    print(f"{surname} высажен с места {seat_number}.")
                    return
        else:
            print(f"Пассажира с фамилией {surname} нет в автобусе.")

    def increase_speed(self, delta):
        self.current_speed = min(self.max_speed, self.current_speed + delta)
        print(f"Скорость увеличена до {self.current_speed} км/ч.")

    def decrease_speed(self, delta):
        self.current_speed = max(0, self.current_speed - delta)
        print(f"Скорость уменьшена до {self.current_speed} км/ч.")

    def __contains__(self, surname):
        return surname in self.passengers

    def __iadd__(self, other):
        if isinstance(other, str):
            self.board_passenger(other)
        elif isinstance(other, list):
            for surname in other:
                self.board_passenger(surname)
        else:
            raise TypeError("Можно добавлять только фамилии (строки) или списки фамилий.")
        return self

    def __isub__(self, other):
        if isinstance(other, str):
            self.disembark_passenger(other)
        elif isinstance(other, list):
            for surname in other:
                self.disembark_passenger(surname)
        else:
            raise TypeError("Можно удалять только фамилии (строки) или списки фамилий.")
        return self

    def increase_speed_by(self, delta):
        self.increase_speed(delta)

    def decrease_speed_by(self, delta):
        self.decrease_speed(delta)

    def __repr__(self):
        return (
            f"Автобус(максимальная скорость: {self.max_speed} км/час, скорость уменьшена на: {self.current_speed} км/час, "
            f"максимальное количество пассажиров: {self.max_passengers} чел, пассажиры: {self.passengers})")


bus = Autobus(120, 10)

bus += "Иванов"
bus += ["Петров", "Сидоров"]
print(bus)

print("Иванов" in bus)  # True
print("Козлов" in bus)  # False

bus.increase_speed(50)
bus.decrease_speed(20)

bus -= "Петров"
print(bus)

bus += ["Козлов", "Морозов"]
print(bus)
