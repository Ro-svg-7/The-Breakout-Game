from turtle import Turtle, Screen

class Paddle(Turtle):
    def __init__(self, position):
        super().__init__()
        self.shape("square")
        self.color("sienna")
        self.shapesize(stretch_len=9, stretch_wid=1)
        self.penup()
        self.goto(position)

    def move_left(self):
        if self.xcor() > -360:
            x_left = self.xcor() - 30
            self.goto(x_left, self.ycor())

    def move_right(self):
        if self.xcor() < 360:
            x_right = self.xcor() + 30
            self.goto(x_right, self.ycor())

    def reset_position(self):
        self.goto(0,0)
        self.x_bounce()

    
