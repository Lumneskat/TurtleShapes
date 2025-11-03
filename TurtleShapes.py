import random
from turtle import Turtle, Screen, colormode
from random import Random

def zeros_check(pos):
    if pos == (0.00,0.00):
        return True
    else:
        return False
def random_color():

    r = random.randint(0,255)
    g = random.randint(0, 255)
    b = random.randint(0, 255)

    return r,g,b

def which_angle(angles, degree):
    full_radius = 360
    degree = full_radius / angles
    return degree

def draw(angles, degree, distance):

    for _ in range(angles):

        my_turtle.forward(distance)
        my_turtle.right(degree)

def add_angle(angles):
    angles += 1
    return angles

def start():
    if screen.onscreenclick:
        return True
    else:
        return False

game_start = False
colormode(255)

my_turtle = Turtle()
my_turtle.shape("turtle")

distance_to_move = 30

angles_amount = 3
angle_degree = 0
t_pose = my_turtle.position

my_turtle.penup()
my_turtle.setpos(-50,150)
my_turtle.pendown()

while angles_amount <= 20:

    my_turtle.color(random_color())
    angle_degree = which_angle(angles_amount,angle_degree)
    draw(angles_amount, angle_degree, distance_to_move)
    angles_amount = add_angle(angles_amount)



screen = Screen()
screen.exitonclick()