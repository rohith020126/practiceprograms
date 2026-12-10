from turtle import Turtle, Screen
import random
is_race_on=False
screen=Screen()
screen.setup(width=500, height=400)
user_bet=screen.textinput(title="Make your bet", prompt="Which turtle will win the race? Enter a color: ")
colors=["red","orange","yellow","green","blue","purple"]
y_positions=[-70,-40,-10,20,50,80]
display=Turtle()
display.hideturtle()
display.penup()
display.goto(x=-200,y=0)
turtles=[]
for i in range(0,6):  
    tim=Turtle()
    tim.shape("turtle")
    tim.color(colors[i])
    tim.penup()
    tim.goto(x=-230,y=y_positions[i])
    turtles.append(tim)
if user_bet:
    is_race_on=True
while is_race_on:
    for turtle in turtles:
        random_distance=random.randint(0,10)
        turtle.forward(random_distance)
        if turtle.xcor() > 230:
            is_race_on = False
            winning_color = turtle.pencolor()
            if winning_color == user_bet:
                print(f"You've won! The {winning_color} turtle is the winner!")
                display.write(f"You've won! The {winning_color} turtle is the winner!", font=("Arial", 16, "normal"))
            else:
                print(f"You've lost! The {winning_color} turtle is the winner!")
                display.write(f"You've lost! The {winning_color} turtle is the winner!", font=("Arial", 16, "normal"))

screen.exitonclick()