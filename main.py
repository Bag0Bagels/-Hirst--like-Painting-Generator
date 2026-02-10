import colorgram
import turtle as t
import random

list_of_colors = colorgram.extract('HirstPainting/HirstPainting.jpg', 30)
t.colormode(255)
tim = t.Turtle()
t.bgcolor(0,0,0)
tim.goto(-350,-250)
tim.speed("fastest")

def fill_left(index):
    while index > 0:
        col_index = random.randint(0, len(list_of_colors) - 1)
        colors = list_of_colors[col_index]
        index -= 1
        rgb = colors.rgb
        print(rgb)
        tim.color(rgb)
        tim.pendown()
        tim.begin_fill()
        tim.circle(20)
        tim.end_fill()
        tim.penup()
        tim.forward(100)

#Can hold 8 per row
def fill_screen(num_of_lines, index):
    pos_change = 100
    while num_of_lines > 0:
        fill_left(index)
        tim.goto(-350, -250 + pos_change)
        pos_change += 100
        num_of_lines -= 1

fill_screen(num_of_lines=6, index=8)

t.Screen().exitonclick()
