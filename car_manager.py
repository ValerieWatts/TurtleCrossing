from random import Random
from turtle import Turtle

COLORS = ["red", "orange", "yellow", "green", "blue", "purple"]
MOVE_INCREMENT = 10

class CarManager:
    def __init__(self):
        self.number_cars = Random()
        self.color_cars = Random()
        self.y_coord = Random()
        self.x_coord = 300
        self.cars = []
        self.speed = Random()
        self.STARTING_MOVE_DISTANCE = 5

    def create_cars(self):
        random_color = self.color_cars.randint(0, len(COLORS) - 1)
        random_pos = self.y_coord.randint(-240, 240)
        car = Turtle()
        car.penup()
        car.setheading(180)
        car.shape("square")
        car.shapesize(1,3)
        car.color(COLORS[random_color])
        car.setpos(self.x_coord, random_pos)
        self.cars.append(car)

    def move(self):
        for car in self.cars:
            car.forward(self.STARTING_MOVE_DISTANCE)

    def speed_up(self):
        self.STARTING_MOVE_DISTANCE += self.STARTING_MOVE_DISTANCE*0.2