class Robot:
    def __init__(self, x=0, y=0):
        self.x = x
        self.y = y
        self.trajectory = [(self.x, self.y)]

    def move_left(self):
        self.x -= 1
        self.trajectory.append((self.x, self.y))
        print("Robot turned left")

    def move_right(self):
        self.x += 1
        self.trajectory.append((self.x, self.y))
        print("Robot turned right")

    def move_up(self):
        self.y += 1
        self.trajectory.append((self.x, self.y))
        print("Robot turned up")

    def move_down(self):
        self.y -= 1
        self.trajectory.append((self.x, self.y))
        print("Robot turned down")

    def status(self):
        print(f"Robot's current position: ({self.x}, {self.y})")

    def show_trajectory(self):
        print("Robot's full trajectory:")
        for position in self.trajectory:
            print(position)


class Soda:
    def __init__(self, taste=None):
        self.taste = taste

    def __str__(self):
        if self.taste:
            return f"You have a {self.taste} flavoured soda"
        else:
            return "You have a classic soda"


class Math:
    @staticmethod
    def addition(a, b):
        return a + b

    @staticmethod
    def subtraction(a, b):
        return a - b

    @staticmethod
    def multiplication(a, b):
        return a * b

    @staticmethod
    def division(a, b):
        return a / b


class Car:
    def __init__(self, color, car_type, year):
        self.color = color
        self.car_type = car_type
        self.year = year

    def car_start(self):
        print("The car is started")

    def car_stop(self):
        print("The car is stopped")

    def car_info(self):
        return f"Color: {self.color}, Type: {self.car_type}, Year: {self.year}"


def robot_task():
    robot = Robot()

    while True:
        command = input("Command: ")

        if command == "left":
            robot.move_left()
        elif command == "right":
            robot.move_right()
        elif command == "up":
            robot.move_up()
        elif command == "down":
            robot.move_down()
        elif command == "status":
            robot.status()  # исправлено
        elif command == "trajectory":
            robot.show_trajectory()  # исправлено
        elif command == "exit":
            break
        else:
            print("Unknown command")


def soda_task():
    print(Soda("strawberry"))
    print(Soda())


def math_task():
    print(Math.addition(10, 5))
    print(Math.subtraction(12, 2))
    print(Math.multiplication(3, 7))
    print(Math.division(14, 2))


def car_task():
    car = Car("black", "pickup", 2025)
    car.car_start()
    print(car.car_info())
    car.car_stop()


print("Our tasks:\n"
      "1 - Robot\n"
      "2 - Soda\n"
      "3 - Math\n"
      "4 - Car\n")

chosen_task = input("Choose task number: ")

if chosen_task == "1":
    robot_task()
elif chosen_task == "2":
    soda_task()
elif chosen_task == "3":
    math_task()
elif chosen_task == "4":
    car_task()
else:
    print("Invalid choice")