from turtle import Turtle, Screen

class Scoreboard(Turtle):
    def __init__(self):
        super().__init__()
        self.color("crimson")
        self.hideturtle()
        self.score = 0
        self.update_scoreboard()

    def update_scoreboard(self):
        self.clear()
        self.goto(-430, 330)
        self.write(self.score, align="left", font=("Timer", 20, "normal"))

    def score_scored(self):
        self.score += 1
        