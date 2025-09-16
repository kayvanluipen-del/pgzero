import pgzrun
from random import randint

SCwidth=400
SCheight=400

def draw():
    r=randint(110,255)
    g=0
    b=255
    width=SCwidth-100
    height=SCheight-100

    for i in range(15):
        rect=Rect((0,0), (width,height))
        rect.center=200,200
        screen.draw.rect(rect, (r,g,b))
        g+=10
        b-=10
        width-=10
        height+=10

pgzrun.go()


    
