import pygame as pg
from random import randint
from os.path import join

class Pipe:
    def __init__(self,moveable_speed):
        self.img_up = pg.transform.scale(pg.image.load(join("assets","pipeup.png")).convert_alpha(),(52,420))
        self.img_down = pg.transform.scale(pg.image.load(join("assets","pipedown.png")).convert_alpha(),(52,420))
        
        self.rect_up = self.img_up.get_rect()
        self.rect_down = self.img_down.get_rect()

        self.pipe_distance = randint(110,200)

        self.rect_up.y = randint(240,500)
        self.rect_up.x = 600

        self.rect_down.y = self.rect_down.y = self.rect_up.y - self.pipe_distance - self.rect_down.height
        self.rect_down.x = 600

        self.moveable_speed = moveable_speed

    def blit_pipe(self,window):
            window.blit(self.img_up,self.rect_up)
            window.blit(self.img_down,self.rect_down)

    def update(self,dt):
            self.rect_up.x -= self.moveable_speed * dt
            self.rect_down.x -= self.moveable_speed * dt
