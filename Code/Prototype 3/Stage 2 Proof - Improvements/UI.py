import pygame#import pygame library
from Settings import *#import everything from Settings module

class UI:#define UI class
    def __init__(self):
        self.display_surface = pygame.display.get_surface()#get surface object of display screen
        self.font = pygame.font.Font(pygame.font.get_default_font(), UI_FONT_SIZE)
        #create a font object using default pygame font with a specific font size
        self.health_bar_rect = pygame.Rect(10,10,HEALTH_BAR_WIDTH,BAR_HEIGHT)#set up bar with 
        #position, width and height

    def show_bar(self,current,max_amount,bg_rect,colour):
        pygame.draw.rect(self.display_surface,UI_BG_COLOUR, bg_rect)#draw a rectangle on the 
        #surface with a specified color and dimensions
        #converting stat to pixel
        ratio = current / max_amount#current health/exp over max_amount of health/exp
        current_width = bg_rect.width * ratio#bg_rect is number of pixels in width
        current_rect = bg_rect.copy()#create a copy of bg_rect
        current_rect.width = current_width#set the width of the current_rect to the current_width
        #drawing the bar
        pygame.draw.rect(self.display_surface, colour, current_rect)#draw a rectangle on 
        #the surface with a specified color and dimensions
        pygame.draw.rect(self.display_surface, UI_BORDER_COLOUR, bg_rect, 3)#draw a 
        #rectangle on the surface with a specified color, dimensions, and thickness

    def show_exp(self,exp):
        text_surface = self.font.render(str(int(exp)),False,TEXT_COLOUR)#create a text surface
        #object with specified text, anti-aliasing, and color
        x = self.display_surface.get_size()[0] - 20#calculate the x coordinate of the bottom-right point of the text_rect
        y = self.display_surface.get_size()[1] - 20#calculate the y coordinate of the bottom-right point of the text_rect
        text_rect = text_surface.get_rect(bottomright = (x,y))#create a rectangle object that encompasses the 
        #text_surface with its bottom-right point at (x, y)
        pygame.draw.rect(self.display_surface, UI_BG_COLOUR, text_rect.inflate(20,20))#draw a rectangle around the
        #text with a specified color and dimensions
        self.display_surface.blit(text_surface, text_rect)#copy the text onto the surface at the specified position
        pygame.draw.rect(self.display_surface, UI_BORDER_COLOUR, text_rect.inflate(20,20), 3)#draw a rectangle around
        #the text with a specified color, dimensions, and thickness

    def display(self,player):
        self.show_bar(player.health, player.stats['health'],self.health_bar_rect, HEALTH_COLOUR)#display the health bar of the player
        self.show_exp(player.exp)#display the experience of the player