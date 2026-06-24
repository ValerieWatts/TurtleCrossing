from turtle import Turtle
FONT = ("Minecraft", 24, "normal")
text_pos = (-220,250)


class Scoreboard(Turtle):
    def __init__(self):
        super().__init__()
        self.penup()
        self.goto(text_pos)
        self.color("black")
        self.hideturtle()
        self.level = 1
        self.write(f"Level: {self.level}", align="center", font=FONT)

    def level_up(self):
        self.level += 1
        self.clear()
        self.write(f"Level: {self.level}", align="center", font=FONT)

    def game_over(self):
        self.goto(0,0)
        self.color("black")
        self.write("GAME OVER", align="center", font=FONT)


