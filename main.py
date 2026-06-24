import time
from turtle import Screen
from player import Player
from car_manager import CarManager
from scoreboard import Scoreboard

screen = Screen()
screen.tracer(0)

player = Player()
scoreboard = Scoreboard()
cars = CarManager()

screen.setup(width=600, height=600)

screen.listen()

screen.onkeypress(player.move_forward, key="w")

cars.create_cars()

times = 0
cars.create_cars()

speed = 0.1

game_is_on = True
while game_is_on:

    time.sleep(speed)
    screen.update()

    if times == 10:
        cars.create_cars()
        times = 0

    cars.move()

    if player.reset_pos():
        scoreboard.level_up()

    for car in cars.cars:
        if player.distance(car) < 30:
            game_is_on = False

    times += 1

scoreboard.game_over()
screen.exitonclick()