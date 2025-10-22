import pygame#import pygame library
from Settings import *#import everything from Settings module
from Player import Player#import Player class from Player module

class level:
    def __init__(self):
        self.surface = pygame.display.get_surface()#get the display surface
        self.visible_sprites = SortedSpriteGroup()#create a sprite group to hold visible sprites
        self.obstacle_sprites = pygame.sprite.Group()#another group created to hold all obstacles within the game
        self.create_map()#calls the method and generates game map

    def create_map(self):
        # code for rocks in singleplayer map
        for row_index,row in enumerate(SINGLEPLAYER_MAP):#loops through each row in the SINGLEPLAYER_MAP list
            for column_index,column in enumerate(row):#within each row, it iterates through each element
                x = TILESIZE*column_index#calculate the x position based on column index
                y = TILESIZE*row_index#calauclate y position based on the row index
                if column == 'p':#if the current column value is 'p'
                    self.player = Player((x,y),[self.visible_sprites],self.obstacle_sprites)#create a Player sprite
    def run(self):
        self.visible_sprites.draw()#draw the visible sprites and the player sprites
        self.visible_sprites.update()#update the visibile_sprites group

class SortedSpriteGroup(pygame.sprite.Group):#sorts sprites
    def __init__(self):
        super().__init__()#calls the constructor method of the parent class
        self.surface = pygame.display.get_surface()#get the display surface
        self.half_width = self.surface.get_size()[0] // 2#calculate half of the display width
        self.half_height = self.surface.get_size()[1] // 2#calculate half of the display height

    def draw(self):#method defining draw and takes in player as argument
        for sprite in sorted(self.sprites(), key=lambda sprite: sprite.rect.centery):#for loop iterating through all
            #sprites in self.sprite sorted by their centre y position using a lambda function
            self.surface.blit(sprite.image, sprite.rect)#draw the sprite onto the screen
