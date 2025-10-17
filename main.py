import pygame
import random
pygame.init()
SPRITE_COLOUR_CHANGE_EVENT=pygame.USEREVENT+1
BACKGROUND_COLOUR_CHANGE_EVENT=pygame.USEREVENT+2
LIGHTBLUE=pygame.color("lightblue")
PURPLE=pygame.color("purple")
PINK=pygame.color("pink")
RED=pygame.color("red")
ORANGE=pygame.color("orange")
YELLOW=pygame.color("yellow")
GREEN=pygame.color("green")
class sprite(pygame.sprite.Sprite):
    def __init__(self,colour,width,height):
        super().__init__()
        self.image=pygame.surface((height,width))
        self.image.fill(colour)
        self.rect=self.image.get_rect()
        self.velocity=[random.choice([-1,1]),random.choice([-1,1]) ]
    def update(self):
        self.rect.move_ip(self,velocity)
        boundary_hit= False
        if self.rect.left<0 or self.rect.right >=500:
            self.velocity[0]=-self.velocity[0]
            boundary_hit= True
        if self.rect.top<0 or self.rect.bottom>=500:
            self.velocity[1]=-self.velocity[1]
            boundary_hit= True
        if boundary_hit:
            pygame.event.post(pygame.event.Event(SPRITE_COLOUR_CHANGE_EVENT))
            pygame.event.post(pygame.event.Event(BACKGROUND_COLOUR_CHANGE_EVENT))
    def change_color(self):
        self.image.fill(random.choice([LIGHTBLUE,PINK,PURPLE]))
    def






