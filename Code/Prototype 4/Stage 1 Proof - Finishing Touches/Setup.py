import sqlite3
import pygame, sys
from Singleplayer import Singleplayer

def setup_database():
    pygame.init()
    # Connect to the database (creates the database if it doesn't exist)
    conn = sqlite3.connect('Programming Project/Code/Prototype 4/Stage 1 Proof - Finishing Touches/users.db')

    # Create a cursor object to execute SQL commands
    c = conn.cursor()
    
    # Create the "users" table with columns "username" and "password"
    c.execute('''CREATE TABLE IF NOT EXISTS users
                (username TEXT PRIMARY KEY NOT NULL,
                password TEXT NOT NULL)''')
    
    # Create the "stats" table with columns "username", "enemy_defeated", "health", "attack", "speed", and "exp"
    c.execute('''CREATE TABLE IF NOT EXISTS stats
                (username TEXT PRIMARY KEY NOT NULL,
                enemy_defeated INTEGER DEFAULT 0,
                health INTEGER DEFAULT 0,
                attack INTEGER DEFAULT 0,
                speed INTEGER DEFAULT 0,
                exp INTEGER DEFAULT 0)''')

    # Save (commit) the changes
    conn.commit()
    game = Singleplayer()
    if game.logwindow.logged_in == False:
        game.root.mainloop()
        print(game.player.stats)
    if game.logwindow.logged_in == True:
        if game.logwindow.new == False:
            game.logwindow.get_user_stats(game.logwindow.current_username,game.player)
            print('Retrieved stats:',game.player.stats)
        if game.logwindow.running:
            game.run()
            game.logwindow.update_stats_in_database(game.logwindow.username,game.player)
            #if quit, save player stats
            game.logwindow.game_quit()
            game.running = False
            pygame.quit()#quits pygame library
            sys.exit()
