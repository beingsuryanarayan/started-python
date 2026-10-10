import tkinter as tk
import random


window = tk.Tk()

window.title("Ping Pong Game")


canvas = tk.Canvas(
    window, 
    height=600,
    width=1000,
    bg = "blue"
)
canvas.pack()

# Player1

player1 = canvas.create_rectangle(
    20,250,
    35, 350,
    fill="yellow"
)

# Player2

player2= canvas.create_rectangle(
    965,250, # top left reading
    980,350, # bottom right reading
    fill="yellow"
)

# create ball 

ball = canvas.create_oval(
    488,288,
    512,312,
    fill="white"
    
)
# ScoreBoard

player1_score = 0
player2_score = 0

score1 = canvas.create_text(
    250, 50, 
    text="0",
    fill="white",
    font=("Arial", 50)
)

score2 = canvas.create_text(
    750, 50, 
    text="0",
    fill="white",
    font=("Arial", 50)
)

def point_won(player):
    global player1_score, player2_score
    if player == 1:
        player1_score += 1
    if player == 2:
        player2_score += 1

    canvas.itemconfig(score1, text=str(player1_score))
    canvas.itemconfig(score2, text=str(player2_score))

    reset_ball()



# Move Player 1
player1_speed = 0
def animate_player1():
    canvas.move(
        player1, 
        0,
        player1_speed
    )

    x1, y1, x2, y2 = canvas.coords(player1)

    if y1 <= 0 :
        canvas.move(
            player1,
            0,
            -y1
        )

    if y2 >= 600 :
        canvas.move(
            player1,
            0,
            600-y2
        )

# Move Player 2
player2_speed = 0
def animate_player2():
    canvas.move(
        player2,
        0,
        player2_speed
    )

    x1, y1, x2, y2 = canvas.coords(player2)

    if y1 <= 0 :
        canvas.move(
            player2,
            0,
            -y1
        )

    if y2 >= 600 :
        canvas.move(
            player2,
            0,
            600-y2
        )

# Move Ball
ball_speed_x = 5
ball_speed_y = 5

def animate_ball():
    global ball_speed_y, ball_speed_x
    canvas.move(
        ball,
        ball_speed_x,
        ball_speed_y
    )

    ball_left, ball_top, ball_right, ball_bottom = canvas.coords(ball)

    if ball_top <= 0:
        ball_speed_y = 5

    if ball_bottom >= 600:
        ball_speed_y = -5

    if check_collision(ball, player1):
        ball_speed_x = 5
    if check_collision(ball, player2):
        ball_speed_x = -5

    if ball_right <= 0 :  # ball right coordinate
        point_won(2)
    if ball_left >= 1000 :  # ball left coordinate
        point_won(1)


def check_collision(object1, object2):
    x1, y1, x2, y2 = canvas.coords(object1)
    a1, b1, a2, b2 = canvas.coords(object2)

    if x1 <= a2 and x2 >= a1 and y1 <= b2 and y2 >= b1 :  # condition for collision
        return True

    return False


def reset_ball():
    global ball_speed_y, ball_speed_x
    canvas.coords(ball, 488, 288, 512, 312)

    ball_speed_x = 5*random.choice([1,-1])
    ball_speed_y = 5*random.choice([1,-1])



# Key Pressed
def key_down(event):
    global player1_speed
    global player2_speed
    # Player 1
    if event.keysym.lower() == "w" :
        player1_speed = -7
    if event.keysym.lower() == "s" :
        player1_speed = 7

    # Player 2
    if event.keysym == "Up":
        player2_speed = -7
    if event.keysym == "Down":
        player2_speed = 7


# Key Released
def key_up(event):
    global player1_speed
    global player2_speed
    # Player 1
    if event.keysym.lower() == "w":
        player1_speed = 0
    if event.keysym.lower() == "s":
        player1_speed = 0
    # Player 2
    if event.keysym == "Up":
        player2_speed = 0
    if event.keysym == "Down":
        player2_speed = 0
    


# Key Binding

window.bind(
    "<KeyPress>",
    key_down
)
window.bind(
    "<KeyRelease>",
    key_up
)


def gameloop():
    animate_player1()
    animate_player2()
    animate_ball()

    window.after(
    16,
    gameloop
    )

gameloop()

window.mainloop()