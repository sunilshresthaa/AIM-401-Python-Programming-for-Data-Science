"""LogiTrans Logistics fleet management prototype.

Demonstrates abstraction, encapsulation, inheritance and polymorphism.
"""

from abc import ABC, abstractmethod


class Vehicle(ABC):
    """Abstract blueprint for every rental vehicle."""

    def __init__(self, vehicle_id, model, daily_rate):
        self.vehicle_id = vehicle_id
        self.model = model
        self.__daily_rate = 0.0
        self.set_daily_rate(daily_rate)  # validated through the setter

    # Encapsulation: the rate is private and guarded by a validated setter
    def get_daily_rate(self):
        return self.__daily_rate

    def set_daily_rate(self, rate):
        if rate <= 0.0:
            raise ValueError("Daily rate must be greater than 0.0")
        self.__daily_rate = float(rate)

    @abstractmethod
    def calculate_rental_cost(self, days):
        """Each subclass supplies its own billing logic."""

    # Operator overloading: sort vehicles by daily rate
    def __lt__(self, other):
        return self.get_daily_rate() < other.get_daily_rate()


class PassengerCar(Vehicle):
    SEAT_FEE = 15.0

    def __init__(self, vehicle_id, model, daily_rate, num_seats):
        super().__init__(vehicle_id, model, daily_rate)
        self.num_seats = num_seats

    def calculate_rental_cost(self, days):
        return (self.get_daily_rate() * days) + (self.SEAT_FEE * self.num_seats)

    def __str__(self):
        return (f"PassengerCar [{self.vehicle_id}] {self.model} | "
                f"Seats: {self.num_seats} | Rate: ${self.get_daily_rate():.2f}/day")


class CargoTruck(Vehicle):
    TONNAGE_FEE = 50.0

    def __init__(self, vehicle_id, model, daily_rate, cargo_capacity_tons):
        super().__init__(vehicle_id, model, daily_rate)
        self.cargo_capacity_tons = cargo_capacity_tons

    def calculate_rental_cost(self, days):
        return (self.get_daily_rate() * days) + (self.TONNAGE_FEE * self.cargo_capacity_tons)

    def __str__(self):
        return (f"CargoTruck [{self.vehicle_id}] {self.model} | "
                f"Capacity: {self.cargo_capacity_tons} tons | "
                f"Rate: ${self.get_daily_rate():.2f}/day")


def generate_fleet_manifest(fleet_list, days):
    """Print a manifest for any mix of vehicles using polymorphism only."""
    print(f"FLEET MANIFEST ({days} day rental)")
    print("=" * 78)
    total = 0.0
    for vehicle in fleet_list:
        cost = vehicle.calculate_rental_cost(days)  # dispatched by overriding
        total += cost
        print(f"{vehicle}\n    Rental cost: ${cost:,.2f}")
    print("=" * 78)
    print(f"TOTAL FOR FLEET: ${total:,.2f}")
    return total


def main():
    # Abstract class cannot be instantiated
    try:
        Vehicle("V000", "Generic", 50.0)
    except TypeError as error:
        print(f"Abstract check: {error}\n")

    fleet = [
        CargoTruck("T201", "Volvo FH16", 220.0, 18.5),
        PassengerCar("C101", "Toyota Corolla", 45.0, 5),
        PassengerCar("C102", "Honda Odyssey", 80.0, 7),
        CargoTruck("T202", "Isuzu NPR", 150.0, 4.0),
    ]

    generate_fleet_manifest(fleet, 5)

    print("\nFleet sorted by daily rate (uses __lt__):")
    for vehicle in sorted(fleet):
        print(f"  {vehicle}")

    # Encapsulation and validation
    print()
    car = fleet[1]
    car.set_daily_rate(55.0)
    print(f"Updated rate for {car.vehicle_id}: ${car.get_daily_rate():.2f}")
    try:
        car.set_daily_rate(0.0)
    except ValueError as error:
        print(f"Validation error: {error}")
    try:
        car.__daily_rate = 999  # does not touch the private attribute
        print(f"Rate after outside assignment attempt: ${car.get_daily_rate():.2f}")
    except AttributeError as error:
        print(error)


if __name__ == "__main__":
    main()