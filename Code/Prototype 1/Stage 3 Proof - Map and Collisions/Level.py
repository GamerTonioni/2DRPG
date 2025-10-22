import pygame#import pygame library
from Settings import *#import everything from Settings module
from Player import Player#import Player class from Player module
from Wall import Wall#import Wall class from Wall module
from Background import Background#import Background class from Background module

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
                if column != 'x':#if the current column value is not 'x'
                    Background((x,y),self.visible_sprites)#create a background sprite
                if column == 'x':#if the current column value is 'x'
                    Wall((x,y),[self.visible_sprites,self.obstacle_sprites])#create a Wall sprite
                if column == 'p':#if the current column value is 'p'
                    self.player = Player((x,y),[self.visible_sprites],self.obstacle_sprites)#create a Player sprite
                #player is in visible_sprites but not in obstacles, player is given the obstacle_sprites

    def run(self):
        self.visible_sprites.draw(self.player)#draw the visible sprites
        self.visible_sprites.update()#update the visibile_sprites group

class SortedSpriteGroup(pygame.sprite.Group):#sorts sprites
    def __init__(self):
        super().__init__()#calls the constructor method of the parent class
        self.surface = pygame.display.get_surface()#get the display surface
        self.half_width = self.surface.get_size()[0] // 2#calculate half of the display width
        self.half_height = self.surface.get_size()[1] // 2#calculate half of the display height
        self.offset = pygame.math.Vector2()#create a new vector to store the offset

    def draw(self,player):#method defining draw
        self.offset.x = player.rect.centerx - self.half_width#calculate the x offset of the player's center x position
        self.offset.y = player.rect.centery - self.half_height#calculate the  y offset of the player's center y position
        #drawing the background
        for sprite in sorted(self.sprites(), key=lambda sprite: sprite.rect.centery):#for loop iterating through all
            #sprites in self.sprite sorted by their centre y position using a lambda function
            if isinstance(sprite, Background):#checks if current sprite being drawn is an 
                #instance of the Background class
                offset_position = sprite.rect.topleft - self.offset#calculate the offset position of the sprite
                self.surface.blit(sprite.image, offset_position)#draw the sprite onto the screen
        #drawing the other sprites
        for sprite in sorted(self.sprites(), key=lambda sprite: sprite.rect.centery):#for loop iterating through all
            #sprites in self.sprite sorted by their centre y position using a lambda function
            if not isinstance(sprite, Background):#checks if current sprite being drawn is not 
                #an instance of the Background class
                offset_position = sprite.rect.topleft - self.offset#calculate the offset position of the sprite
                self.surface.blit(sprite.image, offset_position)#draw the sprite onto the screen