import pygame, sys#imports the pygame and sys libraries
from button import Button#from the button library, it imports the Button class
from Settings import * # imports everything from settings module
from Singleplayer import *# imports everything from Singleplayer module
from Setup import setup_database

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
'''
def play():#Define a function to show the play screen
    while True:#creates an infinite loop
        PLAY_MOUSE_POS = pygame.mouse.get_pos()#gets current position of 
        #the mouse and assigns it to the variable 'PLAY_MOUSE_POS'
        SCREEN.fill(BLACK)#fills entire display surface with black colour
        PLAY_TEXT = get_font(20).render("This is the PLAY screen.", 1, WHITE)
        #renders text using 'get_font' function and assigns to variable 
        # 'PLAY_TEXT'.'render' function creates a new 'Surface' object with 
        # the specified font and text in white colour
        PLAY_RECT = PLAY_TEXT.get_rect(center=(WIDTH//2, 20))
        #creates a rectangular object and is assigned to the variable 'PLAY_RECT'
        #'get_rect' returs a rectangle object that represents the dimensions 
        # of the text surface.The 'center' argument places text in center of screen #and height of 20
        SCREEN.blit(PLAY_TEXT, PLAY_RECT)
        #draws 'PLAY_TEXT' surface onto screen specified by 'PLAY_RECT'

        PLAY_BACK = Button(image=None, pos=(40,10), #top left back button
                            text_input="BACK", font=get_font(15), base_colour=WHITE, hovering_colour=GREEN)
        #button object is created representing a clickable button positioned at (40,10), with the function
        #'get_font' used for a font size of 15 for the text, and has a base colour of white, and a hovering
        #colour of green
        PLAY_BACK.changeColour(PLAY_MOUSE_POS)#update the colour of the 'PLAY_BACK' button based on position
        #of the mouse
        PLAY_BACK.update(SCREEN)#updates button on the screen

        # Create buttons for the play screen
        SINGLEPLAYER_BUTTON = Button(image=pygame.image.load("Programming Project/Assets/BackgroundAssets/Button/Play Rect2.png"), pos=(WIDTH//4, 200), 
                            text_input="SINGLEPLAYER", font=get_font(40), base_colour=WHITE, hovering_colour=GREEN)
        MULTIPLAYER_BUTTON = Button(image=pygame.image.load("Programming Project/Assets/BackgroundAssets/Button/Play Rect2.png"), pos=(WIDTH//4*3, 200), 
                            text_input="MULTIPLAYER", font=get_font(40), base_colour=WHITE, hovering_colour=GREEN)
        
        for button in [SINGLEPLAYER_BUTTON, MULTIPLAYER_BUTTON]:
            #Iterate over the buttons and update their color based on mouse position
            button.changeColour(PLAY_MOUSE_POS)
            button.update(SCREEN)

        for event in pygame.event.get():#checks list of events
            if event.type == pygame.QUIT:#checks for 'QUIT' event
                pygame.quit()#quits out of pygame
                sys.exit()#exits the program
            if event.type == pygame.MOUSEBUTTONDOWN:#detects for 'MOUSBUTTONDOWN' event
                if PLAY_BACK.checkForInput(PLAY_MOUSE_POS):#checks if 'PLAY_BACK' button has
                    #been clicked - will return True
                    main_menu()#'main_menu' function is called
                if SINGLEPLAYER_BUTTON.checkForInput(PLAY_MOUSE_POS):#check if the singleplayer button is pressed
                    singleplayer()#Call the singleplayer function
                if MULTIPLAYER_BUTTON.checkForInput(PLAY_MOUSE_POS):#check if the multiplayer button is pressed
                    multiplayer()#Call the multiplayer function
                    
        pygame.display.update()#updates the display with any changes made during the current 
        #iteration of the while loop

def singleplayer(): #Define a function to show the singleplayer screen
    while True:#creates an infinite loop
        SINGLEPLAYER_MOUSE_POS = pygame.mouse.get_pos()#gets current position of 
        #the mouse and assigns it to the variable 'SINGLEPLAYER_MOUSE_POS'
        SCREEN.fill(BLACK)#fills entire display surface with black colour
        SCREEN.blit(BG, (0, 0))#Blit the background image onto the screen
        SINGLEPLAYER_TEXT = get_font(20).render("This is the SINGLEPLAYER screen.", 1, WHITE)
        #renders text using 'get_font' function and assigns to variable 
        # 'PLAY_TEXT'.'render' function creates a new 'Surface' object with 
        # the specified font and text in white colour
        SINGLEPLAYER_RECT = SINGLEPLAYER_TEXT.get_rect(center=(WIDTH//2, HEIGHT//2))
        #creates a rectangular object and is assigned to the variable 'SINGLEPLAYER_RECT'
        #'get_rect' returs a rectangle object that represents the dimensions 
        # of the text surface.The 'center' argument places text in center of screen
        SCREEN.blit(SINGLEPLAYER_TEXT, SINGLEPLAYER_RECT)
        #draws 'SINGLEPLAYER_TEXT' surface onto screen specified by 'SINGLEPLAYER_RECT'
        SINGLEPLAYER_BACK = Button(image=None, pos=(40,10), #top left back button
                            text_input="BACK", font=get_font(15), base_colour=WHITE, hovering_colour=GREEN)
        #button object is created representing a clickable button positioned at (40,10), with the function
        #'get_font' used for a font size of 15 for the text, and has a base colour of white, and a hovering
        #colour of green
        SINGLEPLAYER_BACK.changeColour(SINGLEPLAYER_MOUSE_POS)#update the colour of the 'SINGLEPLAYER_BACK' button based on position
        #of the mouse
        SINGLEPLAYER_BACK.update(SCREEN)#updates button on the screen

        for event in pygame.event.get():#checks list of events
            if event.type == pygame.QUIT:#checks for 'QUIT' event
                pygame.quit()#quits out of pygame
                sys.exit()#exits the program
            if event.type == pygame.MOUSEBUTTONDOWN:#detects for 'MOUSBUTTONDOWN' event
                if SINGLEPLAYER_BACK.checkForInput(SINGLEPLAYER_MOUSE_POS):#checks if 'SINGLEPLAYER_BACK' button has
                    #been clicked - will return True
                    play()#'play' function is called
        pygame.display.update()#updates the display with any changes made during the current 
        #iteration of the while loop

def multiplayer(): #Define a function to show the multiplayer screen
    while True:#creates an infinite loop
        MULTIPLAYER_MOUSE_POS = pygame.mouse.get_pos()#gets current position of 
        #the mouse and assigns it to the variable 'MULTIPLAYER_MOUSE_POS'
        SCREEN.fill(BLACK)#fills entire display surface with black colour
        MULTIPLAYER_TEXT = get_font(20).render("This is the MULTIPLAYER screen.", 1, WHITE)
        #renders text using 'get_font' function and assigns to variable 
        # 'MULTIPLAYER_TEXT'.'render' function creates a new 'Surface' object with 
        # the specified font and text in white colour
        MULTIPLAYER_RECT = MULTIPLAYER_TEXT.get_rect(center=(WIDTH//2, HEIGHT//2))
        #creates a rectangular object and is assigned to the variable 'MULTIPLAYER_RECT'
        #'get_rect' returs a rectangle object that represents the dimensions 
        # of the text surface.The 'center' argument places text in center of screen
        SCREEN.blit(MULTIPLAYER_TEXT, MULTIPLAYER_RECT)
        #draws 'MULTIPLAYER_TEXT' surface onto screen specified by 'MULTIPLAYER_RECT'
        MULTIPLAYER_BACK = Button(image=None, pos=(40,10), #top left back button
                            text_input="BACK", font=get_font(15), base_colour=WHITE, hovering_colour=GREEN)
                #button object is created representing a clickable button positioned at (40,10), with the function
        #'get_font' used for a font size of 15 for the text, and has a base colour of white, and a hovering
        #colour of green
        MULTIPLAYER_BACK.changeColour(MULTIPLAYER_MOUSE_POS)#update the colour of the 'MULTIPLAYER_BACK' button based on position
        #of the mouse
        MULTIPLAYER_BACK.update(SCREEN)#updates button on the screen

        for event in pygame.event.get():#checks list of events
            if event.type == pygame.QUIT:#checks for 'QUIT' event
                pygame.quit()#quits out of pygame
                sys.exit()#exits the program
            if event.type == pygame.MOUSEBUTTONDOWN:#detects for 'MOUSBUTTONDOWN' event
                if MULTIPLAYER_BACK.checkForInput(MULTIPLAYER_MOUSE_POS):#checks if 'MULTIPLAYER_BACK' button has
                    #been clicked - will return True
                    play()#'play' function is called
        pygame.display.update()#updates the display with any changes made during the current 
        #iteration of the while loop
'''
def tutorial():#Define a function to show the tutorial screen
    while True:#Start an infinite loop for the tutorial screen
        TUTORIAL_MOUSE_POS = pygame.mouse.get_pos()#Get the current position of the mouse

        SCREEN.fill(WHITE)# Fill the screen with white colour

        #Create text objects for the tutorial screen
        TUTORIAL_TEXT = get_font(30).render("Tutorial", 1, BLACK)
        TUTORIAL_RECT = TUTORIAL_TEXT.get_rect(center =(WIDTH//2, 100))
        TEXT1_TEXT = get_font(10).render("Left Mouse Button = Attack", 1, BLACK)
        TEXT1_RECT = TEXT1_TEXT.get_rect(topleft =(40, 200))
        TEXT2_TEXT = get_font(10).render("Use WASD keys to move your character", 1, BLACK)
        TEXT2_RECT = TEXT2_TEXT.get_rect(topleft =(40,250))
        TEXT3_TEXT = get_font(10).render("Defeat monsters and earn exp.", 1, BLACK)
        TEXT3_RECT = TEXT3_TEXT.get_rect(topleft = (40, 300))
        TEXT4_TEXT = get_font(10).render("To upgrade your character, press m and use your exp.", 1, BLACK)
        TEXT4_RECT = TEXT4_TEXT.get_rect(topleft = (40, 350))
        TEXT5_TEXT = get_font(10).render("Use arrow keys to move around the upgrade menu and use the spacebar to select.", 1, BLACK)
        TEXT5_RECT = TEXT5_TEXT.get_rect(topleft = (40, 400))
        TEXT6_TEXT = get_font(10).render("To pause the game, press the escape key.", 1, BLACK)
        TEXT6_RECT = TEXT6_TEXT.get_rect(topleft = (40, 450))
        #Blit the tutorial text objects onto the screen
        SCREEN.blit(TUTORIAL_TEXT, TUTORIAL_RECT)
        SCREEN.blit(TEXT1_TEXT, TEXT1_RECT)
        SCREEN.blit(TEXT2_TEXT, TEXT2_RECT)
        SCREEN.blit(TEXT3_TEXT, TEXT3_RECT)
        SCREEN.blit(TEXT4_TEXT, TEXT4_RECT)
        SCREEN.blit(TEXT5_TEXT, TEXT5_RECT)
        SCREEN.blit(TEXT6_TEXT, TEXT6_RECT)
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
'''
def settings():#Define a function to show the settings screen
    while True:#creates an infinite loop
        SETTINGS_MOUSE_POS = pygame.mouse.get_pos()#get the current position of the mouse

        SCREEN.fill("white")#fill the screen with the white colour

        SETTINGS_TEXT = get_font(20).render("This is the SETTINGS screen.", 1, BLACK)
        #create a text object with a message to display on the screen
        SETTINGS_RECT = SETTINGS_TEXT.get_rect(center=(WIDTH//2, HEIGHT//2))
        #get the rectangular shape of the text object
        SCREEN.blit(SETTINGS_TEXT, SETTINGS_RECT)
        #display the text object on the screen at the given rectangular location

        SETTINGS_BACK = Button(image=None, pos=(40,10), 
                            text_input="BACK", font=get_font(15), base_colour=BLACK, hovering_colour=GREEN)
                            #create a button object with the given parameters
        SETTINGS_BACK.changeColour(SETTINGS_MOUSE_POS)#change the color of the button if the mouse hovers over it
        SETTINGS_BACK.update(SCREEN)#update the display with the button's current state

        for event in pygame.event.get():#iterate over all the events in the event queue
            if event.type == pygame.QUIT:#check if the 'QUIT' event is triggered
                pygame.quit()# quit the pygame module
                sys.exit()#exit the program
            if event.type == pygame.MOUSEBUTTONDOWN:#check if the 'MOUSEBUTTONDOWN' event is triggered
                if SETTINGS_BACK.checkForInput(SETTINGS_MOUSE_POS):#check if the BACK button is clicked
                    main_menu()#call the main_menu function';.hcl,d

        pygame.display.update()#update the display with any changes made during the current iteration of the while loop
'''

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
        # SETTINGS_BUTTON = Button(image=pygame.image.load("Programming Project/Assets/BackgroundAssets/Button/Settings Rect2.png"), pos=(WIDTH//2, 400), 
        #                     text_input="SETTINGS", font=get_font(40), base_colour=WHITE, hovering_colour=GREEN)
        QUIT_BUTTON = Button(image=pygame.image.load("Programming Project/Assets/BackgroundAssets/Button/Quit Rect2.png"), pos=(WIDTH//2, 400),
                            text_input="QUIT", font=get_font(40), base_colour=WHITE, hovering_colour=GREEN)

        SCREEN.blit(MENU_TEXT, MENU_RECT)#Blit the menu text onto the screen

        # for button in [PLAY_BUTTON, SETTINGS_BUTTON, TUTORIAL_BUTTON, QUIT_BUTTON]:
        for button in [PLAY_BUTTON, TUTORIAL_BUTTON, QUIT_BUTTON]:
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
                # if SETTINGS_BUTTON.checkForInput(MENU_MOUSE_POS):#check if the settings button is pressed
                #     settings()#Call the settings function
                if TUTORIAL_BUTTON.checkForInput(MENU_MOUSE_POS):#check if the tutorial button is pressed
                    tutorial()#Call the tutorial function
                if QUIT_BUTTON.checkForInput(MENU_MOUSE_POS):#If the event is quitting the game, exit the game
                    pygame.quit()
                    sys.exit()

        pygame.display.update()#Update the display to show the changes
if __name__ == '__main__':
    main_menu()