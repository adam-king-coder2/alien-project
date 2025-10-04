import pgzrun
from random import randint

TITLE = "catch the alien"
WIDTH = 800
HEIGHT = 600

message = ""
alien = Actor("alien")
alien.pos = 50,50

def draw():
    screen.clear()
    screen.fill(color=(255,0,0))
    alien.draw()

    screen.draw.text(message,center=(400,50))


def place_alien():
    alien.x = randint(50, WIDTH - 50)
    alien.y = randint(50, HEIGHT - 50)

def on_mouse_down(pos):
    global message

    if alien.collidepoint(pos):
        message = "well done"


        place_alien()
    
    else:
        message = "try again"

place_alien()
pgzrun.go()
