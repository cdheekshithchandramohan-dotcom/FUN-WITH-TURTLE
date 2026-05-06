# FUN WITH TURTLE

import turtle
import colorsys

t = turtle.Turtle()  # Create turtle object
turtle.Screen().bgcolor("black")
t.speed(0)
n = 70
h = 0

for i in range(360):
    c = colorsys.hsv_to_rgb(h, 1.0, 1.0)  # Fixed: saturation=1.0, value=1.0
    h += 1/n
    t.color(c)
    t.left(1)
    t.fd(1)
    for x in range(2):
        t.left(2)
        t.circle(100)

turtle.done()  # Keeps window open
