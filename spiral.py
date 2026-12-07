import turtle



screen = turtle.Screen()
screen.bgcolor("black")
screen.title("Colorful Spiral")

pen = turtle.Turtle()
pen.speed(0)
pen.pensize(3)

score = 0
completed = 0



def draw_spiral(colors, turns, angle):

    pen.clear()

    for i in range(turns):

        pen.color(colors[i % len(colors)])
        pen.forward(i * 2 + 5)
        pen.right(angle)
    pen.hideturtle()

def main_menu():
    screen.clear()
    screen.bgcolor("Pink")

    menu = turtle.Turtle()
    menu.hideturtle()
    menu.color("Black")
    menu.penup()

    menu.goto(0, 300)
    menu.write("Spiral Game",
                align="center",
                font=("Arial", 45, "bold"))
    menu.goto(0,100)
    menu.write("1. Play",
               align="center",
               font=("Arial", 24, "bold"))

    menu.goto(0, 40)
    menu.write("2. View Score",
               align="center" ,
               font=("Arial", 24, "bold"))

    menu.goto(0, -20)
    menu.write("3. Exit",
               align="center",
               font=("Arial", 24, "bold"))

    choice = screen.textinput(
        "Spiral Game",
        "Choose 1, 2, or 3:"
    )

    if choice == "1":
        play_game()

    elif choice == "2":
        view_score()

    elif choice == "3":
        turtle.bye()

    else:
        main_menu()

def play_game():
    global score, completed

    difficulty = screen.textinput(
            "Difficulty",
            "1 = Easy\n2 = Medium\n3 = Hard"
    )

    if difficulty == "1":
        turns = 40
        angle = 91
        points = 40

    elif difficulty == "2":
        turns = 70
        angle = 121
        points = 200

    elif difficulty == "3":
        turns = 100
        angle = 137 
        points = 300

    else:
        main_menu()
        return

    colors = screen.textinput(
        "Choose Colors",
        "Enter 3 colors separated by commas:\n"
        "Example: red, blue, purple"
    )

    if colors == None:
        main_menu
        return

    colors = colors.split(",")

    for i in range(len(colors)):
        colors[i] = colors[i].strip()

    draw_spiral(colors, turns, angle)

    score = score + points
    completed = completed + 1

    screen.textinput(
        "Challenge Complete!",
        "You completed the challenge!\n\n"
        "Points earned: " + str(points) +
        "\nTotal Score:" + str(score)
    )

    main_menu()



def view_score():

    screen.textinput(
        "Your Statistics",
        "Total Score:" + str(score) +
        "\nChallenges Completed: " + str(completed)
    )

    main_menu()


main_menu()
turtle.done()
