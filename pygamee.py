import tkinter as tk
import random


WIDTH = 400
HEIGHT = 400
SIZE = 20
SPEED = 120


dx, dy = SIZE, 0

score = 0

def change_direction(new_dx, new_dy):
    global dx, dy
    # Prevent reversing direction
    if (dx, dy) != (-new_dx, -new_dy):
        dx, dy = new_dx, new_dy

def move_snake():
    global snake, food, score

    head_x, head_y = snake[0]
    new_head = (head_x + dx, head_y + dy)

    
    if (new_head[0] < 0 or new_head[0] >= WIDTH or
        new_head[1] < 0 or new_head[1] >= HEIGHT or
        new_head in snake):
        game_over()
        return

    snake.insert(0, new_head)

    
    if new_head == food:
        score += 1
        score_label.config(text=f"Score: {score}")
        place_food()
    else:
        snake.pop()

    draw_snake()
    root.after(SPEED, move_snake)

def draw_snake():
    canvas.delete("snake")
    for (x, y) in snake:
        canvas.create_rectangle(x, y, x+SIZE, y+SIZE, fill="green", tags="snake")
    canvas.delete("food")
    canvas.create_rectangle(food[0], food[1], food[0]+SIZE, food[1]+SIZE, fill="red", tags="food")

def place_food():
    global food
    food = (random.randrange(0, WIDTH, SIZE), random.randrange(0, HEIGHT, SIZE))

def game_over():
    canvas.delete("all")
    canvas.create_text(WIDTH/2, HEIGHT/2, text="GAME OVER", font=("Arial", 24), fill="red")
    canvas.create_text(WIDTH/2, HEIGHT/2 + 40, text=f"Final Score: {score}", font=("Arial", 16), fill="white")


root = tk.Tk()
root.title("Snake Game")


score_label = tk.Label(root, text="Score: 0", font=("Arial", 14))
score_label.pack()

canvas = tk.Canvas(root, width=WIDTH, height=HEIGHT, bg="black")
canvas.pack()


snake = [(WIDTH//2, HEIGHT//2)]
place_food()
draw_snake()


root.bind("<Up>", lambda e: change_direction(0, -SIZE))
root.bind("<Down>", lambda e: change_direction(0, SIZE))
root.bind("<Left>", lambda e: change_direction(-SIZE, 0))
root.bind("<Right>", lambda e: change_direction(SIZE, 0))


move_snake()
root.mainloop()
 