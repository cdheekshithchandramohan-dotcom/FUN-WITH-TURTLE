# FUN WITH TURTLE

import turtle
import colorsys
t=turtle.Screen().bgcolor("black")
t.speed(0)
n = 70
h =0
for i in range(360):
	c=coloursys.hsv_to_rgb(h,0,8)
	h+=1/n
	t.colour(c)
	t.left(1)
	t.fd(1)
	for x in range(2):
		t.left(2)
		t.circle(100)
