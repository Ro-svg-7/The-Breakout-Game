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
        self.penup()
        self.goto(-430, 312)
        self.write(f"Score:{self.score}", align="left", font=("Timer", 20, "normal"))

    def score_scored(self):
        self.score += 1
    
    def game_over(self, score):
        self.goto(0,0)
        self.color("red")
        self.write("THE END", align="center", font=("Courier", 80, "bold"))
        self.goto(0,-60)
        self.write(f"Your Score is: {score}", align="center", font=("Times", 40))
        