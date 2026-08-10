import pygame as pg
import sys

pg.init()

class Game:
    def __init__(self):
        self.width = 374
        self.height = 665
        self.window = pg.display.set_mode((self.width,self.height))
        self.bg_image = pg.transform.scale(pg.image.load("assets/bg.png").convert(),(400,800)) #scaling bg image
        self.ground_image = pg.transform.scale(pg.image.load("assets/ground.png").convert(),(374,140)) #scaling gorund image
        self.bird = pg.transform.scale(pg.image.load("assets/birdup.png").convert(),(34,24)) #adding bird

        #====inisialising x cordinates to make changes of ground
        self.ground_image_1_x = 0 
        self.ground_image_2_x = 374

        self.bird_x = 60
        self.bird_y = 140

        self.bird_velocity = 0
        self.bird_gravity = 0.4
        self.shooting_speed = -5

        #====running gameloop code====
        self.gameloop()

    def gameloop(self):

        while True:
            for event in pg.event.get():
                # print(event)
                if event.type == pg.QUIT:
                    pg.quit()
                    sys.exit()

            #adjusting speed of the ground of both pictures
            self.ground_image_1_x -= 0.125 
            self.ground_image_2_x -= 0.125 

            # # gravity force bird is facing
            self.bird_y += self.bird_gravity
            

            # reseting ground pics when finnaly gets out of the screen
            if self.ground_image_1_x <= -374: 
                self.ground_image_1_x = 374

            # reseting ground pics when finnaly gets out of the screen
            if self.ground_image_2_x <= -374: 
                self.ground_image_2_x = 374

            # mouse click of shooting bird upward
            # if event.type == pg.MOUSEBUTTONDOWN:
            #     self.bird_y -= 0.8

            # Inside your event loop:
            if event.type == pg.KEYDOWN:
                if event.key == pg.K_SPACE:
                # Overwrite the speed instantly!
                    self.velocity = self.shooting_speed

            self.window.blit(self.bg_image,(0,-130)) # using y cordinate as a variable so changes may work.
            self.window.blit(self.ground_image,(self.ground_image_1_x,530)) # using x cordinate as a variable so changes may work.
            self.window.blit(self.ground_image,(self.ground_image_2_x,530)) # using x cordinate as a variable so changes may work.
            self.window.blit(self.bird,(self.bird_x,self.bird_y))
            pg.display.update()


game = Game()