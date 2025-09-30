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
        self.x, self.y = random.randint(100, 700), 90
        self.frame = random.randint(0, 7)
        self.image=load_image('run_animation.png')

    def draw(self):
        self.image.clip_draw(self.frame*100,0,100,100,self.x,90)

    def update (self):
        self.x +=5
        self.frame=(self.frame+1)%8


class Zombie:
    def __init__(self):
        self.x,self.y=100,170
        self.frame=0
        self.image=load_image('zombie_run_animation.png')

    def update(self):
        self.frame=(self.frame+1)%10
        self.x +=5

    def draw(self):
        frame_width = self.image.w // 10
        frame_height = self.image.h
        self.image.clip_draw(self.frame * frame_width, 0, frame_width, frame_height,
                                self.x, self.y,frame_width//2,frame_height//2)


class SmallBall:
    def __init__(self,ground_top):      # ground+top은 바닥에 멈춰야 하는 공의 y조표
        self.image=load_image('ball21x21.png')
        self.x,self.y=random.randint(0,800),599
        self.speed=random.randint(5,20)  # 속도 랜덤
        self.ground_top=ground_top
        self.stop=False

    def update(self):
        if not self.stop:
            self.y -=self.speed
            if self.y <=self.ground_top +10:
                self.y=self.ground_top +10
                self.stop=True

    def draw(self):
        self.image.draw(self.x,self.y)


class BigBall:
    def __init__(self,ground_top):
        self.image=load_image('ball41x41.png')
        self.x,self.y=random.randint(0,800),599
        self.speed=random.randint(5,20)
        self.ground_top=ground_top
        self.stop=False

    def update(self):
        if not self.stop:
            self.y -=self.speed
            if self.y <=self.ground_top +20:
                self.y=self.ground_top +20
                self.stop=True

    def draw(self):
        self.image.draw(self.x,self.y)






def handle_events():
    global running
    events = get_events()
    for event in events:
        if event.type == SDL_QUIT:
            running = False
        elif event.type == SDL_KEYDOWN and event.key == SDLK_ESCAPE:
            running = False



def reset_world():
    global running, world
    running = True
    world=[]

    grass=Grass()
    world.append(grass)

    ground_top=30+grass.image.h//2

    team=[Boy()for _ in range(11)]
    world +=team

    zombie=Zombie()
    world.append(zombie)

    for _ in range(20):
        if random.randint(0, 1) == 0:
            world.append(SmallBall(ground_top))
        else:
            world.append(BigBall(ground_top))
    pass



def update_world():
    for o in world:
        o.update()

    pass


def render_world():
    clear_canvas()
    for o in world:
        o.draw()
    update_canvas()
    pass



open_canvas()

running =True
reset_world()



while running:
    handle_events()
    update_world()
    render_world()
    delay(0.05)


close_canvas()
