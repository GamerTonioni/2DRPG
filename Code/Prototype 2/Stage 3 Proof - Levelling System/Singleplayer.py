import pygame, sys#imports the pygame and sys libraries
from Settings import *#imports everything from settings module
from Level import level#imports level class from Level module


class Singleplayer:
    def __init__(self):#constructor method
        pygame.init()#initialises pygame library
        self.screen = pygame.display.set_mode((WIDTH, HEIGHT))#creates window with dimensions given
        pygame.display.set_caption("Singleplayer")#sets the title
        self.clock = pygame.time.Clock()#creates clock to manage the framerate assigned to clock
        self.level = level()#creating an instance of level class assigned to level

    def run(self):#runs game loop
        while True:#infinite loop
            for event in pygame.event.get():#loops through all events
                if event.type == pygame.QUIT:#checks if user wants to close the program
                    pygame.quit()#quits pygame library
                    sys.exit()#exits program
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_m:
                        self.level.toggle()#toggle method called from level
            self.screen.fill(BLACK)#fills screen with colour Black
            self.level.run()#calls the run method of the level object
            pygame.display.update()#updates the screen with new frame
            self.clock.tick(FPS)#limits the framerate to specified FPS in settings module

if __name__ == '__main__':
    game = Singleplayer()
    game.run()
