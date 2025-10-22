class Button():#Button class
    def __init__(self, image, pos, text_input, font, base_colour, hovering_colour):
        #Initialize the Button object with the given image, position, text input, font, base colour, and hovering colour
        self.image = image
        self.x_pos = pos[0]#index 0 of the pos tuple
        self.y_pos = pos[1]#index 1 of the pos tuple
        self.text_input = text_input
        self.font = font
        self.base_colour = base_colour
        self.hovering_colour = hovering_colour

        #Render the text input using the font and base colour, then center it on the Button's position
        self.text = self.font.render(self.text_input, True, self.base_colour)
        if self.image is None:#If no image was given, set the Button's image to the rendered text
            self.image = self.text
        
        #Set the Button's rectangle to the dimensions of the image, centered on the Button's position
        self.rect = self.image.get_rect(center=(self.x_pos, self.y_pos))
        #Set the text's rectangle to the dimensions of the rendered text, centered on the Button's position
        self.text_rect = self.text.get_rect(center =(self.x_pos, self.y_pos))
    
    def update(self,screen):#update method
        if self.image is not None:#If an image was provided, blit it onto the screen at the Button's rectangle
            screen.blit(self.image, self.rect)
        screen.blit(self.text, self.text_rect)#Blit the rendered text onto the screen at the text's rectangle

    def checkForInput(self, position):#Method that checks position and area of rectangle
        #Check if the given position is within the Button's rectangle
        if position[0] in range(self.rect.left, self.rect.right) and position[1] in range(self.rect.top, self.rect.bottom):
            return True
        #Return False if the position is not within the Button's rectangle
        return False
    
    def changeColour(self, position):#Method that changes the colour of the text based on mouse position
        #If the given position is within the Button's rectangle, render the text with the hovering colour
        if position[0] in range(self.rect.left, self.rect.right) and position[1] in range(self.rect.top, self.rect.bottom):
            self.text = self.font.render(self.text_input, True, self.hovering_colour)
        else:#If not, render the text with the base colour
            self.text = self.font.render(self.text_input, True, self.base_colour)