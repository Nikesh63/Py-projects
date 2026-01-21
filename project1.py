from turtle import *
from colorsys import *

speed(0)
bgcolor('black')
h = 0
for i in range(360):
    c = hsv_to_rgb(h, 1, 1)
    pencolor(c)
    forward(i * 3 / 4)
    right(59)
    h += 1 / 360