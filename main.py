from tkinter import *
lives=3
score=0
colors = ["red", "orange", "yellow"]
# FUNCTIONS TO MOVE LEFT AND RIGHT
game_active = True

def move_right():
    global game_active
    if not game_active:
        return
    coord = canvas.coords(paddle)
    x2 = coord[2]
    if x2 < 750:
        canvas.move(paddle, 50, 0)

def move_left():
    global game_active
    if not game_active:
        return
    coord = canvas.coords(paddle)
    x1 = coord[0]
    if x1 > 50:
        canvas.move(paddle, -50, 0)

# MOVING THE BALL
x_move=5
y_move=5
lives=3

def move_ball():

    global x_move, y_move, lives,score
    global game_active
    coord = canvas.coords(ball)
    paddle_coord = canvas.coords(paddle)
    p_x1 = paddle_coord[0]
    p_x2 = paddle_coord[2]
    p_y1 = paddle_coord[1]
    x1, y1, x2, y2 = coord

    # paddle hit
    if x2 > p_x1 and x1 < p_x2 and y1 < p_y1 and y2 > p_y1:
        y_move = -y_move

    # side walls
    if x2 > 790:
        x_move = -x_move
    if x1 < 10:
        x_move = -x_move
    if y1 < 10:
        y_move = -y_move

    #if miss the paddle
    if y2 > 590:
        lives -= 1
        label_lives.config(text=f"Lives : {lives} ")
        canvas.coords(ball, 385, 285, 415, 315)  # reset ball to center
        x_move = 5
        y_move = 5
        if lives <= 0:
            game_active = False
            canvas.create_text(400, 300, text=f"GAME OVER!  Score : {score}", fill="#DC143C", font=("Impact", 40))
            canvas.delete(ball)
            canvas.create_window(400, 400, window=restart_button)
            return
    for brick in bricks:
        b_coords = canvas.coords(brick)
        if b_coords:  # still exists?
            b_x1, b_y1, b_x2, b_y2 = b_coords
            if x2 > b_x1 and x1 < b_x2 and y1 < b_y2 and y2 > b_y1:
                y_move = -y_move
                score += 1
                Score_display.config(text=f"Score : {score} ")
                canvas.delete(brick)
                bricks.remove(brick)
                break
    canvas.move(ball, x_move, y_move)

    if len(bricks) == 0:
        game_active = False
        canvas.delete(ball)
        canvas.create_text(400, 300, text=f"YOU WIN! Score: {score}", fill="#00FF7F", font=("Impact", 42))
        canvas.create_window(400, 400, window=restart_button)
        return
    if score >=12:
        window.after(18, move_ball)


    elif score >=6:
        window.after(25, move_ball)
    else:

        window.after(33, move_ball)


# RESTARTING THE GAME
def restart_game():

    global lives, score, x_move, y_move, bricks, ball, paddle, game_active
    game_active = True
    restart_button.pack_forget()
    lives = 3
    score = 0
    x_move = 5
    y_move = 5
    label_lives.config(text=f"Lives : {lives} ")
    Score_display.config(text=f"Score : {score} ")
    canvas.delete("all")
    bricks = []
    globals()['ball'] = canvas.create_oval(385, 285, 415, 315, fill="Blue")
    globals()['paddle'] = canvas.create_rectangle(310, 540, 490, 600, fill="white")
    for i in range(3):
        for j in range(6):
            x1 = 20 + j * (width + gap)
            x2 = x1 + width
            y1 = 20 + i * (brick_height + row_gap)
            y2 = y1 + brick_height
            brick = canvas.create_rectangle(x1, y1, x2, y2, fill=colors[i])
            bricks.append(brick)

# UI
window=Tk()
window.title("Break-out Game")
window.configure(padx=25, pady=20, bg='Black')

label=Label(window,text="Break-out Game",font=("Verdana",30,'bold'),fg="#00BFFF",bg="Black")
label.pack()

top_frame = Frame(window, bg="Black")
top_frame.pack(fill=X)

label_lives = Label(top_frame, text=f"Lives : {lives} ", font=("Impact", 20), fg="#FFD700", bg="Black")
label_lives.pack(side=LEFT)

Score_display = Label(top_frame, text=f"Score : {score} ", font=("Impact", 20), fg="#FFD700", bg="Black")
Score_display.pack(side=RIGHT)

canvas=Canvas(width=800, height=600, bg='Black')
paddle=canvas.create_rectangle(310, 540, 490, 600, fill="white")

window.bind("<Right>",lambda e: move_right())
window.bind("<Left>",lambda e: move_left())

ball=canvas.create_oval(385,285,415,315,fill="Blue")
window.bind("<Return>",lambda e: move_ball())
canvas.pack()

# CREATING THE BRICKS
gap=6
width=120
brick_height=60
row_gap=20
bricks=[]
for i in range(3):

    for j in range(6):
        x1 = 20 +j * (width + gap)
        x2 = x1 + width
        y1 = 20 + i * (brick_height + row_gap)
        y2 = y1 + brick_height
        brick=canvas.create_rectangle(x1, y1, x2, y2, fill="white")
        canvas.itemconfig(brick, fill=colors[i])
        bricks.append(brick)
restart_button = Button(window, text="Restart", command=restart_game, font=("Impact", 16), bg="#333", fg="white")


window.mainloop()