from pico2d import *
import random


# Game object class here

class Grass:
    def __init__(self):
        self.image=load_image('grass.png')

    def draw(self):
        self.image.draw(400,30)

    def update (self):
        pass

class Boy:
    def __init__(self):
        self.x=random.randint(0, 400)
        self.frame=0
        self.image=load_image('run_animation.png')

    def draw(self):
        self.image.clip_draw(self.frame*100,0,100,100,self.x,90)

    def update (self):
        self.x +=5
        if self.x >800:
            self.x=0
        self.frame=(self.frame+1)%8





def handle_events():
    global running
    events = get_events()
    for event in events:
        if event.type == SDL_QUIT:
            running = False
        elif event.type == SDL_KEYDOWN and event.key == SDLK_ESCAPE:
            running = False




open_canvas()

running =True
reset_world()

while running:
    handle_events()
    update_world()
    render_world()
    delay(0.05)



close_canvas()
