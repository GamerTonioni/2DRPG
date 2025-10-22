import pygame#import pygame library

class Character(pygame.sprite.Sprite):#Character class inherits from Sprite superclass
    def __init__(self,groups):#constructor method takes in groups as argument
        super().__init__(groups)#calls the parent contructor with the group argument
        self.frame_index = 0#sets frame index to 0
        self.animation_speed = 0.15#sets animation speed to 0.15
        self.direction = pygame.math.Vector2()#creates a vector2 object called direction
    
    def move(self,speed):#move method takes in speed as argument
        if self.direction.magnitude() != 0:#checks if the magnitude of direction is not zero
            self.direction = self.direction.normalize()#normalises direction vector
        self.hitbox.x += self.direction.x * speed#moves the hitbox horizontally based on direction and speed
        self.hitbox.y += self.direction.y * speed#moves the hitbox vertically based on direction and speed
        self.rect.center = self.hitbox.center#updates the position of the sprite

