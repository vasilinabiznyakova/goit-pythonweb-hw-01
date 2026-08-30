from abc import ABC, abstractmethod
import logging

logging.basicConfig(level=logging.INFO, format="%(message)s")


class Vehicle(ABC):
    def __init__(self, make: str, model: str) -> None:
        self.make = make
        self.model = model

    def start_engine(self) -> None:
        logging.info("%s %s: %s", self.make, self.model, self.engine_start_message)

    @property
    @abstractmethod
    def engine_start_message(self) -> str:
        pass


class Car(Vehicle):
    @property
    def engine_start_message(self) -> str:
        return "Engine started"


class Motorcycle(Vehicle):
    @property
    def engine_start_message(self) -> str:
        return "Motor started"


class VehicleFactory(ABC):
    @abstractmethod
    def create_car(self, make: str, model: str) -> Car:
        pass

    @abstractmethod
    def create_motorcycle(self, make: str, model: str) -> Motorcycle:
        pass


class USVehicleFactory(VehicleFactory):
    def create_car(self, make: str, model: str) -> Car:
        return Car(make, f"{model} (US Spec)")

    def create_motorcycle(self, make: str, model: str) -> Motorcycle:
        return Motorcycle(make, f"{model} (US Spec)")


class EUVehicleFactory(VehicleFactory):
    def create_car(self, make: str, model: str) -> Car:
        return Car(make, f"{model} (EU Spec)")

    def create_motorcycle(self, make: str, model: str) -> Motorcycle:
        return Motorcycle(make, f"{model} (EU Spec)")


def start_vehicles(factory: VehicleFactory) -> None:
    car = factory.create_car("Ford", "Mustang")
    motorcycle = factory.create_motorcycle("Harley-Davidson", "Sportster")

    car.start_engine()
    motorcycle.start_engine()


if __name__ == "__main__":
    logging.info("US vehicles:")
    start_vehicles(USVehicleFactory())

    logging.info("\nEU vehicles:")
    start_vehicles(EUVehicleFactory())
