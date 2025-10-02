from turtle import Turtle, Screen
import random
is_race_on=False
all_turtles = []
screen = Screen()
screen.setup(width=500,height=400)
user_input=screen.textinput(title="Make your bet", prompt="Which turtle will win the race ? Enter a color:")
colors=["red","yellow","green","blue","purple","orange"]
x=-230
y=-150
for color in colors:
    turtle=Turtle("turtle")
    turtle.color(color)
    turtle.penup()
    y+=50
    turtle.goto(x=x,y=y)
    all_turtles.append(turtle)

if user_input:
    is_race_on=True
while is_race_on:
    for turtle in all_turtles:
        if turtle.xcor()>230:
            is_race_on=False
            wincolor=turtle.pencolor()
            if wincolor==user_input:
                print(f"You Win! The {wincolor} turtle is the winner!")
            else:
                print(f"You Lose! The {wincolor} turtle is the winner!")
        random_distance=random.randint(1,10)
        turtle.forward(random_distance)



screen.exitonclick()