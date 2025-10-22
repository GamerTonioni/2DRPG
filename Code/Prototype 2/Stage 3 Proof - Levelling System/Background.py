import pygame#imports pygame library
from Settings import *#imports everything form Settings module

class Background(pygame.sprite.Sprite):#defines a new class which inherits from the Sprite parent class
    def __init__(self,position,groups):#constructor method that takes in a tuple for position and a list
        #of sprite groups that the background should be added to
        super().__init__(groups)#calls the constructir method of the parent class - 'Sprite'
        self.spritesheet = pygame.image.load(#load background spritesheet image and convert image format
            'Programming Project/Assets/BackgroundAssets/rpg tileset/tileset regular.png').convert_alpha()
        self.original_image = self.spritesheet.subsurface(pygame.Rect(64,32,16,16))#takes a part of the spritesheet
        self.image = pygame.transform.scale(self.original_image,(64,64))#scales the previous image
        self.rect = self.image.get_rect(topleft = position)#position and size of image