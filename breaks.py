from turtle import Turtle, Screen

class Break(Turtle):
    def __init__(self, color, position):
        super().__init__()
        self.shape("square")
        self.penup()
        self.shapesize(stretch_len=3.5, stretch_wid=1.5)
        self.color(color)
        self.goto(position)

class Breaks:   
    def __init__(self):
        self.all_bricks =[]
        self.create_bricks()

    def create_bricks(self):
        colors = ["#00FF7F", "#00CC66", "#00994C"]

        cols, row = 12,3
        brick_h, brick_w = 30, 80
        px,py = 8, 20

        start_x = -(cols * (brick_w + px) - px) // 2 + brick_w // 2

        for r in range(row):
            y = 290 - r  * (brick_h + py)
            for c in range(cols):
                x = start_x + c * (brick_w + px)
                self.all_bricks.append(Break(colors[r], (x,y)))



    