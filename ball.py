from turtle import Turtle, Screen

class Ball(Turtle):
    def __init__(self):
       super().__init__()
       self.shape("circle")
       self.color("#483D8B")
       self.shapesize(2,2,5)
       self.penup()
       self.goto(x=0, y=0)
       self.x_move = 10
       self.y_move = 10

    def move_ball(self):
        new_x = self.xcor() + self.x_move
        new_y = self.ycor() + self.y_move
        self.goto(new_x, new_y)

    def x_bounce(self):
        self.x_move *= -1
    
    def y_bounce(self):
        self.y_move *= -1
    
    def reset_pos(self):
        self.goto(0,0)
        self.x_bounce()
    
    def inc_speed(self):
        self.x_move *= 1.1
        self.y_move *= 1.1