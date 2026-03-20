print("Our tasks:\n"
      "1 - Robot\n"
      "2 - Soda\n"
      "3 - Math\n"
      "4 - Car\n")

chosen_task = input("Choose task number: ")

if chosen_task == "1":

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
            for pos in self.trajectory:
                print(pos)


    robot = Robot()

    while True:
        command = input("\nEnter your command (left/right/up/down/status/trajectory/exit): ")

        if command == "left":
            robot.move_left()
        elif command == "right":
            robot.move_right()
        elif command == "up":
            robot.move_up()
        elif command == "down":
            robot.move_down()
        elif command == "status":
            robot.status()
        elif command == "trajectory":
            robot.show_trajectory()
        elif command == "exit":
            print("Exiting")
            break
        else:
            print("Unknown command")

if chosen_task == "2":

    class Soda:
        def __init__(self, taste=None):
            self.taste = taste

        def __str__(self):
            if self.taste:
                return f"You have a {self.taste} flavoured soda"
            else:
                return "You have a classic soda"


    first_soda = Soda("strawberry")
    print(first_soda)

    second_soda = Soda()
    print(second_soda)

if chosen_task == "3":

    class Math:
        def addition(self, a, b):
            return a + b

        def subtraction(self, a, b):
            return a - b

        def multiplication(self, a, b):
            return a * b

        def division(self, a, b):
            return a / b


    m = Math()

    result = m.addition(10, 5)
    print(result)
    result = m.subtraction(12, 2)
    print(result)
    result = m.multiplication(3, 7)
    print(result)
    result = m.division(14, 2)
    print(result)

if chosen_task == "4":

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


    first_car = Car("black", "pickup truck", 2025)

    first_car.car_start()
    print(first_car.car_info())
    first_car.car_stop()

    second_car = Car("blue", "sedan", 2019)
    second_car.car_start()
    second_car.car_stop()
    second_car.car_start()
    print(second_car.car_info())