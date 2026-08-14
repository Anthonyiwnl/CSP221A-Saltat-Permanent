from abc import ABC, abstractmethod
from functools import wraps
import logging

logging.basicConfig(level=logging.INFO)

class InsufficientBatteryError(Exception):
    def __init__(self, robot_name, required, available):
        self.robot_name = robot_name
        self.required = required
        self.available = available

        super().__init__(
            f"{robot_name} needs {required}% battery for this task "
            f"but only has {available}%."
        )

def log_action(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        logging.info("Starting %s", func.__name__)

        result = func(*args, **kwargs)

        logging.info("Finished %s", func.__name__)

        return result
    return wrapper

class Robot(ABC):
    manufacturer = "Anthony Robotics"
    population = 0

    def __init__(self, name, battery=100):
        self.name = name
        self._battery = 100
        self.battery = battery
        Robot.population += 1

    @property
    def battery(self):
        return self._battery

    @battery.setter
    def battery(self,value):
        self._battery = max(0, min(100, value))

    def __str__(self):
        return f"{self.name} ({self.battery}% battery)"

    def __repr__(self):
        return f"{self.__class__.__name__}(name={self.name!r}, battery={self.battery})"

    def use_battery(self, amount):
        if self.battery < amount:
            raise InsufficientBatteryError(
                self.name,
                amount,
                self.battery
            )

        self.battery -= amount

    @classmethod
    def from_config(cls, config):
        return cls(
            name=config["name"],
            battery=config.get("battery", 100)
        )

    @abstractmethod
    def perform_task(self):
        pass

class CleaningRobot(Robot):
    def __init__(self, name, battery=100, dust_capacity=10):
        super().__init__(name, battery)
        self.dust_capacity = dust_capacity

    def perform_task(self):
        """Clean an area using the robot's cleaning system."""
        self.use_battery(20)
        return f"{self.name} cleaned the area."

class DroneRobot(Robot):
    def __init__(self, name, battery=100, max_altitude=100):
        super().__init__(name, battery)
        self.max_altitude = max_altitude

    @log_action
    def perform_task(self):
        """Fly to the assigned location and collect data."""
        self.use_battery(35)
        return f"{self.name} completed an aerial survey."

def fleet_report(robots):
    for robot in robots:
        print(str(robot))

def run_task_safely(robot, **kwargs):
    try:
        result = robot.perform_task(**kwargs)

    except InsufficientBatteryError as error:
        logging.error(error)

    else:
        print(result)

    finally:
        print(f"{robot.name} battery: {robot.battery}%")

class BrokenRobotGroup:
    robots = []

    def add_robot(self, robot):
        self.robots.append(robot)

class CorrectRobotGroup:
    def __init__(self):
        self.robots = []

    def add_robot(self, robot):
        self.robots.append(robot)

def demonstrate_mutable_class_attribute():
    broken_a = BrokenRobotGroup()
    broken_b = BrokenRobotGroup()

    broken_a.add_robot("Robot A")

    print("Broken version:")
    print("broken_a:", broken_a.robots)
    print("broken_b:", broken_b.robots)

    correct_a = CorrectRobotGroup()
    correct_b = CorrectRobotGroup()

    correct_a.add_robot("Robot A")

    print("\nCorrect version:")
    print("correct_a", correct_a.robots)
    print("correct_b", correct_b.robots)

if __name__ == "__main__":
    cleaning_robot = CleaningRobot(
        "Roomba",
        battery=100,
        dust_capacity=20
    )

    drone = DroneRobot.from_config({
        "name": "Aqua-Drone",
        "battery": 15
    })

    robots = [cleaning_robot, drone]

    print("FLEET REPORT")
    fleet_report(robots)

    print("CLEANING TASK")
    run_task_safely(cleaning_robot)

    print("DRONE TASK")
    run_task_safely(drone)

    print("DRONE TASK AGAIN")
    run_task_safely(drone)

    print("\nMUTABLE CLASS ATTRIBUTE DEMONSTRATION")
    demonstrate_mutable_class_attribute()

    print("\nDECORATOR CHECK")
    print("Method name:", DroneRobot.perform_task.__name__)
    print("Docstring:", DroneRobot.perform_task.__doc__)

    print("\nROBOT POPULATION")
    print(Robot.population)

    print("\nBATTERY CLAMPING")

    cleaning_robot.battery = 150
    print("Set battery to 150:", cleaning_robot.battery)

    cleaning_robot.battery = -20
    print("Set battery to -20:", cleaning_robot.battery)

    cleaning_robot.battery = 100

    print("\nREPR")
    print(repr(cleaning_robot))
    print(repr(drone))

    print("\nMANUFACTURER")
    print(Robot.manufacturer)