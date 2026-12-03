starting_position =[(0,0),(-20,0),(-40,0)]
from turtle import Turtle
class Snake:
    def __init__(self):
        self.segments = []
        self.create_snake()
        self.head = self.segments[0]
    def create_snake(self):
        for position in starting_position:
            self.add_segment(position)
    def add_segment(self,position):
        new_segment = Turtle()
        new_segment.color("white")
        new_segment.shape("square")
        new_segment.hideturtle()
        new_segment.penup()
        new_segment.goto(position)
        new_segment.showturtle()
        self.segments.append(new_segment)
        new_segment.speed("fastest")
    def extend_segment(self):
        self.add_segment(self.segments[-1].position())
    def move(self):
        for seg_num in range(len(self.segments) - 1, 0, -1):
            new_x = self.segments[seg_num - 1].xcor()
            new_y = self.segments[seg_num - 1].ycor()
            self.segments[seg_num].goto(new_x, new_y)
        self.segments[0].forward(20)
    def up(self):
        if self.head.heading() != 270:
            self.segments[0].setheading(90)
    def down(self):
        if self.head.heading() != 90:
            self.segments[0].setheading(270)
    def right(self):
        if self.head.heading() != 180:
            self.segments[0].setheading(0)
    def left(self):
        if self.head.heading() != 0:
            self.segments[0].setheading(180)

