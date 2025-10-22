import pygame#import pygame library
from math import sin#imports sin function from math library

class Character(pygame.sprite.Sprite):#Character class inherits from Sprite superclass
    def __init__(self,groups):#constructor method takes in groups as argument
        super().__init__(groups)#calls the parent contructor with the group argument
        self.frame_index = 0#sets frame index to 0
        self.animation_speed = 0.15#sets animation speed to 0.15
        self.dead_animation_speed = 0.15#sets dead animation speed to 0.15
        self.direction = pygame.math.Vector2()#creates a vector2 object called direction
    
    def move(self,speed):#move method takes in speed as argument
        if self.direction.magnitude() != 0:#checks if the magnitude of direction is not zero
            self.direction = self.direction.normalize()#normalises direction vector
        self.hitbox.x += self.direction.x * speed#moves the hitbox horizontally based on direction and speed
        self.collision('horizontal')#checks for collisions horizontally
        self.hitbox.y += self.direction.y * speed#moves the hitbox vertically based on direction and speed
        self.collision('vertical')#checks for collisions vertically
        self.rect.center = self.hitbox.center#updates the position of the sprite

    def collision(self,direction):#collision method takes in direction as argument
        if direction == 'horizontal':#checks if the direction is horizontal
            for sprite in self.obstacle_sprites:#loops through all obstacle sprites
                if sprite.hitbox.colliderect(self.hitbox):#checks for collision between the sprite and obstacle sprite
                    if self.direction.x > 0: #checks if sprite is moving right
                        self.hitbox.right = sprite.hitbox.left#adjusts the hitbox position to the left of the obstacle
                    if self.direction.x < 0: #checks if sprite is moving left
                        self.hitbox.left = sprite.hitbox.right#adjusts the hitbox position to the right of the obstacle
                        
        if direction == 'vertical':#checks if the direction is vertical
            for sprite in self.obstacle_sprites:#loops through all obstacle sprites
                if sprite.hitbox.colliderect(self.hitbox):#checks for collision between the sprite and obstalce sprite
                    if self.direction.y > 0:#checks if the sprite is moving down
                        self.hitbox.bottom = sprite.hitbox.top#adjusts the hitbox position to the top of the obstacle
                    if self.direction.y < 0:#checks if the sprite is moving up
                        self.hitbox.top = sprite.hitbox.bottom#adjusts the hitbox position to the bottom of the obstacle


    def wave_value(self):#used to create a flickering effect
        value = sin(pygame.time.get_ticks())#get the number of milliseconds since pygame.init() was called
        if value >= 0:#if value is larger or equal to 0
            return 255#returns 255
        else:
            return 0#otherwise return 0