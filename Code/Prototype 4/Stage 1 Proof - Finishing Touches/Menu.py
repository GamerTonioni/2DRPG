import pygame, sys#imports the pygame and sys libraries
from button import Button#from the button library, it imports the Button class
from Settings import * # imports everything from settings module
from Singleplayer import *# imports everything from Singleplayer module
from Setup import setup_database
from Leaderboard import *

pygame.init()#pygame is initialized so pygame modules can be run

#WIDTH,HEIGHT = 1200,600#width and height of window screen set up
SCREEN = pygame.display.set_mode((WIDTH, HEIGHT))#sets up a surface with 
#dimensions 1200 by 600 using variables
pygame.display.set_caption("Main Menu")#sets the caption as 'Main Menu'

BG = pygame.image.load("Programming Project/Assets/BackgroundAssets/MenuBackground.png")
#assigns the MenuBackground image as BG

def get_font(size):#defines a function and takes in size
    return pygame.font.Font("Programming Project/Assets/BackgroundAssets/Font/font.ttf", size)
#creates a new font object with size parameter specifying the font size

def tutorial():#Define a function to show the tutorial screen
    while True:#Start an infinite loop for the tutorial screen
        TUTORIAL_MOUSE_POS = pygame.mouse.get_pos()#Get the current position of the mouse

        SCREEN.fill(WHITE)# Fill the screen with white colour

        #Create text objects for the tutorial screen
        TUTORIAL_TEXT = get_font(30).render("Tutorial", 1, BLACK)
        TUTORIAL_RECT = TUTORIAL_TEXT.get_rect(center =(WIDTH//2, 100))
        TEXT1_TEXT = get_font(10).render("Space Bar = Attack", 1, BLACK)
        TEXT1_RECT = TEXT1_TEXT.get_rect(topleft =(40, 200))
        TEXT2_TEXT = get_font(10).render("Use WASD keys to move your character", 1, BLACK)
        TEXT2_RECT = TEXT2_TEXT.get_rect(topleft =(40,250))
        TEXT3_TEXT = get_font(10).render("Defeat monsters and earn experience points.", 1, BLACK)
        TEXT3_RECT = TEXT3_TEXT.get_rect(topleft = (40, 300))
        TEXT4_TEXT = get_font(10).render("To upgrade your character, press m and use your experience points.", 1, BLACK)
        TEXT4_RECT = TEXT4_TEXT.get_rect(topleft = (40, 350))
        TEXT5_TEXT = get_font(10).render("Use arrow keys to move around the upgrade menu and use the spacebar to select.", 1, BLACK)
        TEXT5_RECT = TEXT5_TEXT.get_rect(topleft = (40, 400))
        TEXT6_TEXT = get_font(10).render("To pause the game, press the escape key.", 1, BLACK)
        TEXT6_RECT = TEXT6_TEXT.get_rect(topleft = (40, 450))
        TEXT7_TEXT = get_font(10).render("Objective: To defeat the vampire.", 1, BLACK)
        TEXT7_RECT = TEXT6_TEXT.get_rect(topleft = (40, 500))
        #Blit the tutorial text objects onto the screen
        SCREEN.blit(TUTORIAL_TEXT, TUTORIAL_RECT)
        SCREEN.blit(TEXT1_TEXT, TEXT1_RECT)
        SCREEN.blit(TEXT2_TEXT, TEXT2_RECT)
        SCREEN.blit(TEXT3_TEXT, TEXT3_RECT)
        SCREEN.blit(TEXT4_TEXT, TEXT4_RECT)
        SCREEN.blit(TEXT5_TEXT, TEXT5_RECT)
        SCREEN.blit(TEXT6_TEXT, TEXT6_RECT)
        SCREEN.blit(TEXT7_TEXT, TEXT7_RECT)
        #Create a back button for the tutorial screen
        TUTORIAL_BACK = Button(image=None, pos=(40,10),
                               text_input="BACK", font=get_font(15), base_colour=BLACK, hovering_colour=GREEN)
        #Change the color of the back button when hovered over by the mouse
        TUTORIAL_BACK.changeColour(TUTORIAL_MOUSE_POS)
        TUTORIAL_BACK.update(SCREEN)#Update the back button on the screen

        for event in pygame.event.get():#Check for any events in pygame
            if event.type == pygame.QUIT:#If the event is quitting the game, exit the game
                pygame.quit()
                sys.exit()
            if event.type == pygame.MOUSEBUTTONDOWN:#If the event is a mouse button press
                if TUTORIAL_BACK.checkForInput(TUTORIAL_MOUSE_POS):
                    #If the mouse click was on the back button, go back to the main menu
                    main_menu()

        pygame.display.update()#Update the display to show the changes

def leaderboard1():
    while True:
        LEADERBOARD_MOUSE_POS = pygame.mouse.get_pos()
        leaderboard = Leaderboard()
        leaderboard.run()
        LEADERBOARD_BACK = Button(image=None, pos=(40,10),
                               text_input="BACK", font=get_font(15), base_colour=BLACK, hovering_colour=GREEN)
        #Change the color of the back button when hovered over by the mouse
        LEADERBOARD_BACK.changeColour(LEADERBOARD_MOUSE_POS)
        LEADERBOARD_BACK.update(SCREEN)#Update the back button on the screen


def main_menu():#Define the main menu function
    while True:#Start an infinite loop for the main menu
        SCREEN.blit(BG, (0, 0))#Blit the background image onto the screen

        MENU_MOUSE_POS = pygame.mouse.get_pos()#Get the current position of the mouse

        MENU_TEXT = get_font(60).render("2D RPG Game", 1, BLACK)#Create text objects for the main menu
        MENU_RECT = MENU_TEXT.get_rect(center=(WIDTH//2, 100))

        # Create buttons for the main menu
        PLAY_BUTTON = Button(image=pygame.image.load("Programming Project/Assets/BackgroundAssets/Button/Play Rect2.png"), pos=(WIDTH//2, 200), 
                            text_input="PLAY", font=get_font(40), base_colour=WHITE, hovering_colour=GREEN)
        TUTORIAL_BUTTON = Button(image=pygame.image.load("Programming Project/Assets/BackgroundAssets/Button/Settings Rect2.png"), pos=(WIDTH//2, 300),
                            text_input="TUTORIAL", font= get_font(40), base_colour=WHITE, hovering_colour=GREEN)
        LEADERBOARD_BUTTON = Button(image=pygame.image.load("Programming Project/Assets/BackgroundAssets/Button/Settings Rect2.png"), pos=(WIDTH//2, 400), 
                            text_input="LEADERBOARD", font=get_font(40), base_colour=WHITE, hovering_colour=GREEN)
        QUIT_BUTTON = Button(image=pygame.image.load("Programming Project/Assets/BackgroundAssets/Button/Quit Rect2.png"), pos=(WIDTH//2, 500),
                            text_input="QUIT", font=get_font(40), base_colour=WHITE, hovering_colour=GREEN)

        SCREEN.blit(MENU_TEXT, MENU_RECT)#Blit the menu text onto the screen

        # for button in [PLAY_BUTTON, SETTINGS_BUTTON, TUTORIAL_BUTTON, QUIT_BUTTON]:
        for button in [PLAY_BUTTON, TUTORIAL_BUTTON, LEADERBOARD_BUTTON, QUIT_BUTTON]:
            #Iterate over the buttons and update their color based on mouse position
            button.changeColour(MENU_MOUSE_POS)
            button.update(SCREEN)
        
        for event in pygame.event.get():#iterate over all the events in the event queue
            if event.type == pygame.QUIT:#If the event is quitting the game, exit the game
                pygame.quit()
                sys.exit()
            if event.type == pygame.MOUSEBUTTONDOWN:#If mouse button is pressed, 
                #check which button was pressed and act accordingly
                if PLAY_BUTTON.checkForInput(MENU_MOUSE_POS):#check if the play button is pressed
                    setup_database()
                    #Singleplayer()#Call the play function
                if LEADERBOARD_BUTTON.checkForInput(MENU_MOUSE_POS):#check if the settings button is pressed
                    leaderboard1()#Call the settings function
                if TUTORIAL_BUTTON.checkForInput(MENU_MOUSE_POS):#check if the tutorial button is pressed
                    tutorial()#Call the tutorial function
                if QUIT_BUTTON.checkForInput(MENU_MOUSE_POS):#If the event is quitting the game, exit the game
                    pygame.quit()
                    sys.exit()

        pygame.display.update()#Update the display to show the changes
if __name__ == '__main__':
    main_menu()