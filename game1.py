import pygame as pg
import sys, time
from bird import Bird
from pipe import Pipe
from os.path import join
pg.init()

class Game:
    def __init__(self):
        self.width = 374
        self.height = 665
        self.window = pg.display.set_mode((self.width,self.height))

        self.clock = pg.time.Clock()
        self.moveable_speed = 250 # ground moving speed
        self.is_enter_pressed = False # cheking is enter pressed so game should start
        self.is_game_started = True
        self.pipes = []
        self.pipe_generate_counter = 71 # distance between first and second pipe
        self.start_monitoring = False
        
        self.score = 0
        self.font = pg.font.Font(join("assets","font.ttf"), 18)
        self.score_text = self.font.render("Score: 0",True,(0,0,0))
        self.score_text_rect = self.score_text.get_rect(center=(70,22))
        self.restart_text = self.font.render("Restart",True,(0,0,0))
        self.restart_text_rect = self.restart_text.get_rect(center=(187,300))

        self.bg_image = pg.transform.scale(pg.image.load(join("assets","bg.png")).convert(),(400,800))

        self.ground1_img = pg.transform.scale(pg.image.load(join("assets","ground.png")).convert_alpha(),(374,140)) #scaling gorund image
        self.ground2_img = pg.transform.scale(pg.image.load(join("assets","ground.png")).convert_alpha(),(374,140)) #scaling gorund image
        
        self.ground1_rect = self.ground1_img.get_rect() # getting imaginary rectangle of ground 1
        self.ground2_rect = self.ground2_img.get_rect() # getting imaginary rectangle of ground 2

        self.ground1_rect.x = 0   # postitioning ground axis or cordinates
        self.ground2_rect.x = self.ground1_rect.right
        self.ground1_rect.y = 525
        self.ground2_rect.y = 525

        self.ground1_x = float(self.ground1_rect.x)
        self.ground2_x = float(self.ground2_rect.x)
        
        self.bird = Bird()  # running bird class form bird.py file 
        self.gameloop()

    def gameloop(self):
        last_time = time.time()
        while True:
            # calculating delta time
            new_time = time.time()
            dt = new_time - last_time
            last_time = new_time

            for event in pg.event.get():
                if event.type == pg.QUIT:
                    pg.quit()
                    sys.exit()
                if event.type == pg.KEYDOWN and self.is_game_started: # cheking if any key is pressed
                    if event.key == pg.K_RETURN: # cheking is enter key is pressed
                        self.is_enter_pressed = True
                    if event.key == pg.K_SPACE: # cheking is space presed. pg.K_SPACE refers to space
                        self.bird.flap(dt)
                if event.type == pg.MOUSEBUTTONDOWN:
                    if self.restart_text_rect.collidepoint(pg.mouse.get_pos()):
                        self.restart_game()

            
            self.window.blit(self.bg_image,(0,-130))
            for pipe in self.pipes:
                pipe.blit_pipe(self.window)
            self.window.blit(self.ground1_img,self.ground1_rect)
            self.window.blit(self.ground2_img,self.ground2_rect)
            self.window.blit(self.bird.image,self.bird.rect)
            self.window.blit(self.score_text,self.score_text_rect)
            if not self.is_game_started:
                self.window.blit(self.restart_text,self.restart_text_rect)

            self.update_everything(dt)
            self.check_collision()
            self.check_score()
            pg.display.update()

            self.clock.tick(60) # forcing loop to run only 60 times. it also will give only 60 fps only.

    def check_score(self):
        if len(self.pipes) > 0:
            if (self.bird.rect.left > self.pipes[0].rect_down.left and 
            self.bird.rect.right < self.pipes[0].rect_down.right and not self.start_monitoring):
                self.start_monitoring = True
            if self.bird.rect.left > self.pipes[0].rect_down.right and self.start_monitoring:
                self.start_monitoring = False
                self.score += 1
                self.score_text = self.font.render(f"Score: {self.score}",True,(0,0,0))


    def restart_game(self):
        self.score = 0
        self.score_text = self.font.render("Score: 0",True,(0,0,0))
        self.is_enter_pressed = False
        self.is_game_started = True
        self.bird.reset_position()
        self.pipes.clear()
        self.pipe_generate_counter = 70
        self.bird.update_on = True



    def check_collision(self):
        if len(self.pipes): #for collision pipes should be in the list.

            if (self.bird.rect.bottom > 520 or # cheking wheter bird touches the gorund or not
            self.bird.rect.colliderect(self.pipes[0].rect_up) or # cheking whether bird collided with upper pipe
            self.bird.rect.colliderect(self.pipes[0].rect_down)): # cheking whether bird collided with lower pipe

                self.bird.update_on = False # if bird collide code under update in bird file will stop working
                self.is_enter_pressed = False # if bird collide update_everything will stop working. 
                self.is_game_started = False
            

    def update_everything(self,dt):
        if self.is_enter_pressed: #conforming that when enter pressed then game should start
                
            self.ground1_rect.x -= self.moveable_speed * (dt)
            self.ground2_rect.x -= self.moveable_speed * (dt)

            self.ground1_x = int(self.ground1_rect.x)
            self.ground2_x = int(self.ground2_rect.x)

            if self.ground1_rect.right <= 0: #moving ground back to right side of screen when get our form frame on left side screen.
                self.ground1_rect.x = self.ground2_rect.right

            if self.ground2_rect. right<= 0: #moving ground back to right side of screen when get our form frame on left side screen.
                self.ground2_rect.x = self.ground1_rect.right

            # generateing pipe
            if self.pipe_generate_counter > 70:
                self.pipes.append(Pipe(self.moveable_speed))
                self.pipe_generate_counter = 0
            self.pipe_generate_counter += 1

            for pipe in self.pipes: # adding loop so every gorund can move to left.
                pipe.update(dt) # making ground move on the left side.

            # removing pipe
            if len(self.pipes) != 0:
                if self.pipes[0].rect_up.right < 0:
                    self.pipes.pop(0)

            self.bird.update(dt)


game = Game()



