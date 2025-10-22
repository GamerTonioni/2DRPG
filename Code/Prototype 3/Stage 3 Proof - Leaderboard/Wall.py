import pygame#imports pygame library
from Settings import *#imports everything from Settings module

class Wall(pygame.sprite.Sprite):#defines a new class 'Wall' and inherits from sprite 
    #parent class, represents a basic wall
    def __init__(self,position, groups):#constructor method that takes in a tuple for 
        #position of the wall and a list of sprite groups to which the wall should be added to
        super().__init__(groups)#calls the constructor method of the parent class, initialising the
        #sprite's properties and adding it to specified sprite groups
        self.spritesheet = pygame.image.load(#loads an image and assigns it to the spritesheet property
            #convert_alpha allows the image to be made into a format that is displayed more efficiently in pygame
            'Programming Project/Assets/BackgroundAssets/rpg tileset/tileset regular.png').convert_alpha()
        self.original_image = self.spritesheet.subsurface(pygame.Rect(16,0,16,16))#takes a part of the spritesheet image
        #and assigns the image to the original_image property - which is a single tile
        self.image = pygame.transform.scale(self.original_image,(64,64))#creates a new image with desired size
        self.rect = self.image.get_rect(topleft = position)#represents the position and size of wall object
        self.hitbox = self.rect.inflate(0,-10)#shrink by 5 pixels on each side