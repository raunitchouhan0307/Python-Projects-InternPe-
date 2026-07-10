import tkinter as tk
import random


win = tk.Tk()
win.title("Snake Game")
win.geometry("600x600")
win.config(bg="black")


snake_pos = [[100, 50], [90, 50], [80, 50]]
food_pos = [random.randrange(1, 60)*10, random.randrange(1, 60)*10]
direction = "Right"

score = 0

canvas = tk.Canvas(win, bg="black", width=600, height=600)
canvas.pack()

def move_snake():
    global snake_pos, food_pos, score

    head_x, head_y = snake_pos[0]

    if direction == "Up":
        head_y -= 10
    if direction == "Down":
        head_y += 10
    if direction == "Left":
        head_x -= 10
    if direction == "Right":
        head_x += 10

    new_head = [head_x, head_y]
    snake_pos.insert(0, new_head)

    if head_x == food_pos[0] and head_y == food_pos[1]:
        score += 1
        food_pos = [random.randrange(1, 60)*10, random.randrange(1, 60)*10]
    else:
        snake_pos.pop()

    # Check game over (wall or self collision)
    if (head_x < 0 or head_x >= 600 or head_y < 0 or head_y >= 600
        or new_head in snake_pos[1:]):
        game_over()
        return

    draw_elements()
    win.after(100, move_snake)

def change_direction(new_dir):
    global direction
    opposites = {"Up":"Down", "Down":"Up", "Left":"Right", "Right":"Left"}
    if opposites.get(direction) != new_dir:
        direction = new_dir

def draw_elements():
    canvas.delete("all")

    canvas.create_rectangle(food_pos[0], food_pos[1], food_pos[0]+10, food_pos[1]+10, fill="red")

    for segment in snake_pos:
        canvas.create_rectangle(segment[0], segment[1], segment[0]+10, segment[1]+10, fill="green")

    canvas.create_text(50, 10, fill="white", text="Score: " + str(score), font=('Arial', 12))

def game_over():
    canvas.delete("all")
    canvas.create_text(300, 300, fill="white", text="Game Over!", font=('Arial', 30))


win.bind("<Up>", lambda e: change_direction("Up"))
win.bind("<Down>", lambda e: change_direction("Down"))
win.bind("<Left>", lambda e: change_direction("Left"))
win.bind("<Right>", lambda e: change_direction("Right"))

move_snake()
win.mainloop()
