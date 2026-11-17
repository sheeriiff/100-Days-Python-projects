import random
import turtle
from turtle import Turtle, Screen
timmy_the_turtle = Turtle()
# timmy_the_turtle.shape("turtle")
timmy_the_turtle.speed("fastest")
turtle.colormode(255)

color = ()
def random_color():
    r = random.randint(0, 255)
    g = random.randint(0, 255)
    b = random.randint(0, 255)
    random_color = (r, g, b)
    return random_color

print(random_color)

color_data = {}
angle_data = {}

for i in range(300):
    # random_generated_color = random_color()
    random_angle = random.choice(angle)
    random_generated_color = random_color()
    timmy_the_turtle.color(random_generated_color)
    timmy_the_turtle.right(random_angle)
    print(random_generated_color, random_angle)

    color_data[random_generated_color] = color_data.get(random_generated_color, 0) + 1
    angle_data[random_angle] = angle_data.get(random_angle, 0) + 1
    timmy_the_turtle.forward(15)

angle_data_list = list(angle_data.items())
print(angle_data_list)
angle_count = 0
values_count = 0

for i in range(0, len(angle_data_list)):
    angle_count += angle_data_list[i][0] * angle_data_list[i][1]
    values_count += angle_data_list[i][1]

print(f"Average of angles generated: {angle_count/values_count}")
print(f"Most repeated angle: {max(angle_data, key=angle_data.get)}\n")
print(f"Most repeated color: {max(color_data, key=color_data.get)}")

screen = Screen()
screen.exitonclick()

