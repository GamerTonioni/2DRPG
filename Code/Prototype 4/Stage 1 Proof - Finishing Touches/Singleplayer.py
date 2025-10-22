import pygame, sys#imports the pygame and sys libraries
import tkinter as tk
# import sqlite3
from Settings import *#imports everything from settings module
from Level import level#imports level class from Level module
from LoginSystem import LoginWindow#imports LoginWindow class from LoginSystem module

class Singleplayer:
    def __init__(self):#constructor method
        pygame.init()#initialises pygame library
        self.screen = pygame.display.set_mode((WIDTH, HEIGHT))#creates window with dimensions given
        pygame.display.set_caption("Singleplayer")#sets the title
        self.clock = pygame.time.Clock()#creates clock to manage the framerate assigned to clock
        self.level = level()#creating an instance of level class assigned to level
        self.root = tk.Tk()
        self.logwindow = LoginWindow(self.root)
        self.player = self.level.get_player()
    
    def pause(self):#pause menus
        paused = True
        while paused:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    quit()
                
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_p:#when p key is pressed again - game is resumed
                        paused = False

                    if event.key == pygame.K_q:#when q key is pressed - quits out of game
                        self.logwindow.update_stats_in_database(self.player)#saves stats
                        self.logwindow.game_quit()
                        self.running = False
                        pygame.quit()
                        quit()
            PAUSE_TEXT1 = pygame.font.Font("Programming Project/Assets/BackgroundAssets/Font/font.ttf", 20).render(
                "PAUSED", 1, WHITE)

            PAUSE_TEXT2 = pygame.font.Font("Programming Project/Assets/BackgroundAssets/Font/font.ttf", 20).render(
                "Press P to resume or Q to quit.", 1, WHITE)
            
            self.screen.blit(PAUSE_TEXT1, (WIDTH / 2 - PAUSE_TEXT1.get_width() / 2, HEIGHT / 3))#displays text onscreen
            self.screen.blit(PAUSE_TEXT2, (WIDTH / 2 - PAUSE_TEXT2.get_width() / 2, HEIGHT / 2))
            
            pygame.display.update()
            self.clock.tick(5)

    def run(self):#runs game loop
        while True:#infinite loop
            for event in pygame.event.get():#loops through all events
                if event.type == pygame.QUIT:#checks if user wants to close the program
                    self.logwindow.update_stats_in_database(self.player)
                    self.logwindow.game_quit()
                    self.running = False
                    pygame.quit()#quits pygame library
                    sys.exit()#exits program
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_m:
                        self.level.toggle_upgrade()#toggle_upgrade method called from level
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_ESCAPE:
                        self.pause()
                if self.player.end == True:
                    self.logwindow.handle_player_death(self.player)
                    self.running = False
                    pygame.quit()#quits pygame library
                    sys.exit()#exits program
                # if self.enemy.end == True:
                #     self.running = False
                #     pygame.quit()#quits pygame library
                #     sys.exit()#exits program
                # self.logwindow.handle_player_death(self.player)
            self.screen.fill(BLACK)#fills screen with colour Black
            self.level.run()#calls the run method of the level object
            pygame.display.update()#updates the screen with new frame
            self.clock.tick(FPS)#limits the framerate to specified FPS in settings module

#if __name__ == '__main__':
    # # Connect to the database (creates the database if it doesn't exist)
    # conn = sqlite3.connect('Programming Project/Code/Prototype 3/Stage 2 Proof - Improvements/users.db')

    # # Create a cursor object to execute SQL commands
    # c = conn.cursor()
    
    # # Create the "users" table with columns "username" and "password"
    # c.execute('''CREATE TABLE IF NOT EXISTS users
    #             (username TEXT PRIMARY KEY NOT NULL,
    #             password TEXT NOT NULL)''')
    
    # # Create the "stats" table with columns "username", "enemy_defeated", "health", "attack", "speed", and "exp"
    # c.execute('''CREATE TABLE IF NOT EXISTS stats
    #             (username TEXT PRIMARY KEY NOT NULL,
    #             enemy_defeated INTEGER DEFAULT 0,
    #             health INTEGER DEFAULT 0,
    #             attack INTEGER DEFAULT 0,
    #             speed INTEGER DEFAULT 0,
    #             exp INTEGER DEFAULT 0)''')

    # # Save (commit) the changes
    # conn.commit()
    # game = Singleplayer()
    # if game.logwindow.logged_in == False:
    #     game.root.mainloop()
    #     print(game.player.stats)
    # if game.logwindow.logged_in == True:
    #     if game.logwindow.new == False:
    #         game.logwindow.get_user_stats(game.logwindow.current_username,game.player)
    #         print('Retrieved stats:',game.player.stats)
    #     if game.logwindow.running:
    #         game.run()
    #         game.logwindow.update_stats_in_database(game.logwindow.username,game.player)
    #         #if quit, save player stats
    #         game.logwindow.game_quit()
    #         game.running = False
    #         pygame.quit()#quits pygame library
    #         sys.exit()#exits program
