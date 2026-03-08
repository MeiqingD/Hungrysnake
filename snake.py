from turtle import *
from gamebase import square
from random import randrange

snake = [[0, 0], [10, 0], [20, 0], [30, 0], [40, 0], [50, 0]]
apple_x = randrange(-200, 180, 10)
apple_y = randrange(-190, 190, 10)
aim_x = 10
aim_y = 0
game_state = "start"

def show_start_screen():
    up()
    goto(0, 20)
    color("violet")
    write("CUTE SNAKE GAME", align="center", font=("Arial", 30, "bold"))
    color('green')
    goto(0, 0)
    write("Click to Start", align="center", font=("Arial", 18, "normal"))
    goto(0, -20)
    write("Click to Pause", align="center", font=("Arial", 18, "normal"))

def start_game():
    global game_state
    clear()
    game_state = "running"
    gameLoop()

def change(x, y):
    global aim_x, aim_y
    if x == -aim_x or y == -aim_y:
        pass
    else:
        aim_x, aim_y = x, y
 
def toggle_paused():
    global game_state
    if game_state == "running":
        game_state = "paused" 
        up()
        goto(0, 0)
        color("blue")
        write("PAUSED", align="center", font=("Arial", 28, "bold"))  

    elif game_state == "paused":
        game_state = "running"

def click_handler(x, y):
    global game_state
    
    if game_state == "start":
        start_game()
    elif game_state == "running":
        toggle_paused()       
    elif game_state == "paused":
        toggle_paused()
    elif game_state == "gameover":
        restart()

def inside():
    if -200 <= snake[-1][0] <= 180 and -190 <= snake[-1][1] <= 190:
        return True
    else:
        return False

def hit_self():
    for i in range(len(snake) - 1):
        return snake[-1] in snake[:-1]
        
def game_over():
    hideturtle()
    up()            
    color('red')
    goto(0,20)
    write("GAME OVER", align="center", font=("Arial", 24, "bold"))
    goto(0, -20)
    color('black')
    write("click to restart", align="center", font=("Arial", 16, "normal"))

def restart(x=None, y=None):
    global snake, apple_x, apple_y, aim_x, aim_y, game_state
    
    clear()
    game_state = 'running'
    snake = [[0, 0], [10, 0], [20, 0], [30, 0], [40, 0], [50, 0]]
    apple_x = randrange(-200, 180, 10)
    apple_y = randrange(-190, 190, 10)
    aim_x = 10
    aim_y = 0
    
    gameLoop()
    return

def gameLoop():
    global apple_x, apple_y, aim_x, aim_y, snake
    global game_state
    
    if game_state == "paused":
        ontimer(gameLoop, 150)
        return
        
    if game_state == "gameover":
        ontimer(gameLoop, 150)
        return

    snake.append([snake[-1][0] + aim_x, snake[-1][1] + aim_y])

    if (not inside()) or hit_self():
        game_over()
        game_state = "gameover"
        return
    
    if snake[-1][0] != apple_x or snake[-1][1] != apple_y:
        snake.pop(0)
    else:
        apple_x , apple_y = randrange(-200, 180, 10), randrange(-190, 190, 10)
    clear()
    square(-210, -200, 410, 'green')
    square(-200, -190, 390, 'white')
    square(apple_x, apple_y, 10, 'green')
    for i in range(len(snake)):
        square(snake[i][0], snake[i][1], 10, 'violet')
    ontimer(gameLoop, 150)
    update()

setup(420, 420, 0, 0)
hideturtle()
tracer(0)
listen()
onscreenclick(click_handler)
onkey(lambda: change(10, 0), 'd')
onkey(lambda: change(0, 10), 'w')
onkey(lambda: change(-10, 0), 'a')
onkey(lambda: change(0, -10), 's')
show_start_screen()
done()