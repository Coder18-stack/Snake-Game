from turtle import Turtle
class Score(Turtle):
    def __init__(self):
        super().__init__()
        self.score = 0
        self.penup()
        self.color("white")
        self.hideturtle()
    def write_score(self):
        self.speed("fastest")
        self.goto(0,260)
        self.pendown()
        self.write(f"Score = {self.score}", align="center", font=("Courier", 24, "normal"))
    def burp(self):
        self.clear()
        self.score +=1
        self.write_score()
    def end(self):
        self.penup()
        self.goto(0,0)
        self.write("Game Over", align="center", font=("Courier", 24, "normal"))