from turtle import Turtle, Screen
from ball import Ball
from paddle import Paddle
import time

tim =  Turtle()
screen = Screen()
ball = Ball()
paddle = Paddle((0, -300))

screen.setup(height=700, width=900)
screen.bgpic("bg_resized.gif")
screen.title("BreakOut Game!")
screen.tracer(0)

screen.listen()
screen.onkeypress(paddle.move_left, "Left")
screen.onkeypress(paddle.move_right, "Right")

def game_start():
    game_is_on = True
    while game_is_on:
        time.sleep(0.1)
        screen.update()
        ball.move_ball()

game_start()
screen.mainloop()