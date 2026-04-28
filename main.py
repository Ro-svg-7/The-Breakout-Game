from turtle import Turtle, Screen
from ball import Ball
from paddle import Paddle
from breaks import Breaks
from scoreboard import Scoreboard
import time

screen = Screen()
screen.setup(height=700, width=900)
screen.bgpic("bg_resized.gif")
screen.title("BreakOut Game!")
screen.tracer(0)

tim =  Turtle()
ball = Ball()
scoreboard = Scoreboard()
paddle = Paddle((0, -300))
bricks = Breaks()

screen.listen()
screen.onkeypress(paddle.move_left, "Left")
screen.onkeypress(paddle.move_right, "Right")

def game_start():
    game_is_on = True
    while game_is_on:
        time.sleep(0.1)
        screen.update()
        ball.move_ball()

        #Detect collision with calls
        if ball.ycor() > 320:
            ball.y_bounce() 

        if ball.ycor() < - 320:
            game_is_on = False
            ball.reset_pos() 
            scoreboard.game_over(scoreboard.score)
        
        if ball.xcor() > 420 or ball.xcor() < -420:
            ball.x_bounce()

        #Detect collision with paddle
        if (ball.ycor() < -260 and ball.ycor() > -280 and
            abs(ball.xcor()  - paddle.xcor() < 40)):
            ball.y_bounce()
        
        #brick collision
        for brick in bricks.all_bricks[:]:
            if abs(ball.xcor() - brick.xcor()) < 60 and abs(ball.ycor() - brick.ycor()) < 40:
                ball.y_bounce()
                brick.hideturtle()
                bricks.all_bricks.remove(brick)
                scoreboard.score_scored()
                scoreboard.update_scoreboard()
        
        if scoreboard.score % 10 == 0 and scoreboard.score != 0:
            ball.inc_speed()

game_start()
screen.mainloop()