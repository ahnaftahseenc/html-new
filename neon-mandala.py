from optparse import BadOptionError
import turtle
screen = turtle.Screen()
screen.bgcolor("black")
screen.title("Neon Mandala")


# PART - 2 - Create the turtle pen
# turtle.Turtle()



board = turtle.Turtle()
board.speed("fastest")
board.hideturtle()

# PArt -3 - OUTER COLOUR SPIRAL 

colors = ['beige','orange', 'yellow', 'lime', 'cyan','violet','pink', 'white','maroon']
for i in range(80):
    board.color(colors[i % len(colors)])
    board.width(2)
    board.forward( i * 2)
    board.right(92)

    #Part - 4 - PEN CONTROL: move to the center and draw a filled star

    board.penup()
    board.goto(0, -60)
    board.setheading(90)
    board.pendown()
    board.color("Gold",'yellow')
    board.begin_fill()
    for i in range(5):
        board.forward(130)
        board.right(144)
    board.end_fill()

    #PArt - 5 - INNER PETAL RING (nested loop + fill)

    board.penup()
    board.goto(0, 0)
    board.pendown()
    petal_colors = ['cyan','violet', 'lime','orange','deeppink']

    for i in range(36):
        board.color(petal_colors[i % len(petal_colors)],
                    petal_colors[(i + 2) % len(petal_colors)])
        board.begin_fill()
    for j in range(4):
             board.forward(55)
             board.right(90)
             board.end_fill()
             board.right(10)

turtle.done()

