import turtle
import random
import time

WIDTH, HEIGHT = 600, 500
COLORS = ['red', 'green', 'blue', 'yellow', 'black', 'purple', 'pink', 'brown', 'cyan', 'orange']
random.shuffle(COLORS)

FINISH_Y = HEIGHT // 2 - 60
START_Y = -HEIGHT // 2 + 30

def get_number_of_turtles():
    while True:
        racers = input("Enter the Number of racers (2-10): ")
        if racers.isdigit():
            racers = int(racers)
        else:
            print("Please enter a valid number.")
            continue
        if 2 <= racers <= 10:
            return racers
        else:
            print("Number not in Range 2-10. TRY AGAIN!")

def draw_track():
    pen = turtle.Turtle()
    pen.hideturtle()
    pen.speed(0)
    pen.penup()

    pen.goto(-WIDTH//2 + 10, START_Y - 15)
    pen.pendown()
    pen.color("green")
    pen.pensize(4)
    pen.forward(WIDTH - 20)
    pen.penup()

    pen.goto(0, START_Y - 35)
    pen.color("green")
    pen.write("START", align="center", font=("Arial", 12, "bold"))
    pen.penup()

    square = 20
    rows = 2
    start_x = -WIDTH//2 + 10
    cols = (WIDTH - 20) // square

    for row in range(rows):
        y = FINISH_Y - (row * square)
        for col in range(cols):
            x = start_x + (col * square)
            pen.goto(x, y)
            pen.pendown()
            if (row + col) % 2 == 0:
                pen.color("black")
            else:
                pen.color("white")
            pen.begin_fill()
            for _ in range(4):
                pen.forward(square)
                pen.right(90)
            pen.end_fill()
            pen.penup()

    pen.goto(start_x, FINISH_Y + square)
    pen.pendown()
    pen.color("black")
    pen.pensize(3)
    pen.goto(start_x + cols * square, FINISH_Y + square)
    pen.goto(start_x + cols * square, FINISH_Y - rows * square)
    pen.goto(start_x, FINISH_Y - rows * square)
    pen.goto(start_x, FINISH_Y + square)
    pen.penup()

    pen.goto(0, FINISH_Y + 30)
    pen.color("red")
    pen.write("🏁 FINISH 🏁", align="center", font=("Arial", 16, "bold"))

def create_turtles(colors):
    turtles = []
    spacingx = WIDTH // (len(colors) + 1)
    for i, color in enumerate(colors):
        racer = turtle.Turtle()
        racer.color(color)
        racer.shape('turtle')
        racer.shapesize(1.3, 1.3)  
        racer.left(90)
        racer.penup()
        racer.setpos(-WIDTH//2 + (i+1) * spacingx, START_Y)
        racer.pendown()
        racer.write(color, align="center", font=("Arial", 8, "bold"))
        racer.penup()
        racer.setpos(-WIDTH//2 + (i+1) * spacingx, START_Y + 15)
        racer.pendown()
        turtles.append(racer)
    return turtles

def race(colors):
    turtles = create_turtles(colors)
    while True:
        for racer in turtles:
            distance = random.randrange(1, 20)
            racer.forward(distance)
            x, y = racer.pos()
            if y >= FINISH_Y:
                return colors[turtles.index(racer)], racer

def init_turtle():
    screen = turtle.Screen()
    screen.setup(WIDTH, HEIGHT)
    screen.title("Turtle Race !!! - BEST VERSION")
    screen.bgcolor("#E8F5E9")  
    return screen

def show_winner(winner_color, winner_turtle):

    pen = turtle.Turtle()
    pen.hideturtle()
    pen.penup()
    pen.goto(0, 0)
    pen.color(winner_color)
    pen.write(f"🏆 {winner_color.upper()} WINS! 🏆", align="center", font=("Arial", 24, "bold"))

    for _ in range(4):
        winner_turtle.right(90)
        time.sleep(0.2)

racers = get_number_of_turtles()
screen = init_turtle()
draw_track()
colors = COLORS[:racers]
winner, winner_turtle = race(colors)
print(f"The Winner turtle is: {winner}")
show_winner(winner, winner_turtle)
time.sleep(4)