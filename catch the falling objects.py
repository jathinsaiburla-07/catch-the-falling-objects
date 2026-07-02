import turtle
import random

# Screen
screen = turtle.Screen()
screen.title("Catch the Falling Objects")
screen.setup(600, 600)

# Basket
basket = turtle.Turtle()
basket.shape("square")
basket.shapesize(stretch_wid=1, stretch_len=3)
basket.penup()
basket.goto(0, -250)

# Ball
ball = turtle.Turtle()
ball.shape("circle")
ball.color("red")
ball.penup()
ball.goto(random.randint(-250, 250), 250)

# Score
score = 0
text = turtle.Turtle()
text.hideturtle()
text.penup()
text.goto(-250, 260)
text.write("Score: 0", font=("Arial", 16, "bold"))

# Move basket
def left():
    basket.setx(basket.xcor() - 20)

def right():
    basket.setx(basket.xcor() + 20)

screen.listen()
screen.onkeypress(left, "Left")
screen.onkeypress(right, "Right")

# Game Loop
while True:
    screen.update()

    # Move ball down
    ball.sety(ball.ycor() - 5)

    # Catch ball
    if ball.distance(basket) < 40 and ball.ycor() < -220:
        score = score + 1
        text.clear()
        text.write("Score: " + str(score), font=("Arial", 16, "bold"))
        ball.goto(random.randint(-250, 250), 250)

    # Ball missed
    if ball.ycor() < -300:
        ball.goto(random.randint(-250, 250), 250)

screen.mainloop()