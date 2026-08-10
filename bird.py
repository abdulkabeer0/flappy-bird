import pygame as pg 
from os.path import join
 
class Bird(pg.sprite.Sprite):
    def __init__(self):
        super(Bird,self).__init__()
        self.img_list = [pg.transform.scale(pg.image.load(join("assets","birdup.png")).convert_alpha(),(34,24)), 
                         pg.transform.scale(pg.image.load(join("assets","birddown.png")).convert_alpha(),(34,24))] # this is the list of birds pictures

        self.img_index = 0 # using indexing for switching birds pic after every 5 frames
        self.image = self.img_list[self.img_index] # this is actully the bird picture. self.image has bird current bird pic.
        self.rect = self.image.get_rect(center=(80,100)) # self.rect holds the invisble rectange of bird. it also have cordnates to place.

        self.gravity = 1100
        self.y_velocity = 0
        self.flap_speed = 400
        self.anim_counter = 0 #using this to cheking is 5 frame completed or not for swithing bird pic after evry 5 frames.
        self.update_on = True 

    def update(self,dt): # when bird will colide with ground or pipe it will stop working.
        if self.update_on: # the code should only work when update on true.
            self.play_animation()

            self.y_velocity += self.gravity * dt # adding gravity in y velocity
            self.rect.y += self.y_velocity * dt # adding velocity in bird y cordinate

            #bird collision with upper wall logic
            if self.rect.y < 0 and self.flap_speed >= 1:
                self.rect.y = 0
                self.y_velocity = 0
                self.flap_speed = 0
            elif self.rect.y > 0 and self.flap_speed == 0:
                self.flap_speed = 400
                

    def flap(self,dt):
        self.y_velocity = -self.flap_speed  # subtracting value from y cordinate so birs can go up.

    def play_animation(self):
        # switcing bird pic after every 5 frames
        if self.anim_counter == 5:
            if self.img_index == 1:
                self.img_index = 0
            else:
                self.img_index = 1
            self.image = self.img_list[self.img_index]
            self.anim_counter = 0
        self.anim_counter += 1

    def reset_position(self):
        self.rect.center = (80,100)
        self.y_velocity = 0
        self.anim_counter = 0
