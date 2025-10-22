import pygame#import pygame library
from Settings import *#import everything from Settings module
from Wall import Wall#import Wall class from Wall module
from Player import Player#import Player class from Player module
#from Enemy import Enemy
from Background import Background#import Background class from Background module
from UI import UI
from Upgrade import upgrade
from EnemyTypes import *

class level:
    def __init__(self):
        self.surface = pygame.display.get_surface()#get the display surface
        self.game_paused_for_upgrade = False
        self.game_paused = False
        self.visible_sprites = SortedSpriteGroup()#create a sprite group to hold visible sprites
        self.obstacle_sprites = pygame.sprite.Group()#another group created to hold all obstacles within the game
        self.attack_sprites = pygame.sprite.Group()#sprite group containing sprites that attack enemies
        self.attackable_sprites = pygame.sprite.Group()#sprite group for sprites that can be attacked by player
        self.enemy_groups = [self.visible_sprites,self.attackable_sprites]
        self.player_groups = [self.visible_sprites]
        self.create_map()#calls the method and generates game map
        self.ui = UI()
        self.upgrade = upgrade(self.player)

    def create_map(self):
        # code for rocks in singleplayer map
        for row_index,row in enumerate(SINGLEPLAYER_MAP):#loops through each row in the SINGLEPLAYER_MAP list
            for column_index,column in enumerate(row):#within each row, it iterates through each element
                x = TILESIZE*column_index#calculate the x position based on column index
                y = TILESIZE*row_index#calculate y position based on the row index
                if column != 'x':#if the current column value is not 'x'
                    Background((x,y),self.visible_sprites)#create a background sprite
                if column == 'x':#if the current column value is 'x'
                    Wall((x,y),[self.visible_sprites,self.obstacle_sprites])#create a Wall sprite
                if column == 'p':#if the current column value is 'p'
                    self.player = Player((x,y),
                                         self.player_groups,
                                         self.obstacle_sprites)#create a Player sprite
                if column == 's':
                    self.enemy = Skeleton((x,y),self.enemy_groups,
                                       self.obstacle_sprites,
                                       self.damage_player,self.enemy_defeated)#self.add_exp,self.enemy_defeated)#create enemy sprites
                if column == 'w':
                    self.enemy = Werewolf((x,y),self.enemy_groups,
                                       self.obstacle_sprites,
                                       self.damage_player,self.enemy_defeated)#self.add_exp,self.enemy_defeated)#create enemy sprites
                    
                if column == 'v':
                    self.enemy = Vampire((x,y),self.enemy_groups,
                                       self.obstacle_sprites,
                                       self.damage_player,self.enemy_defeated)#self.add_exp,self.enemy_defeated)#create enemy sprites
                    
                if column == 'z':
                    self.enemy = Zombie((x,y),self.enemy_groups,
                                       self.obstacle_sprites,
                                       self.damage_player,self.enemy_defeated)#self.add_exp,self.enemy_defeated)#create enemy sprites

    def player_attack_logic(self):
        if 'attack' in self.player.status and self.attack_sprites not in self.player_groups:#check if the player
            #is currently attacking and the attack sprites have not been added to the player groups
            self.player_groups.append(self.attack_sprites)#add attack sprites group to player group
            if self.attack_sprites in self.player_groups:# Add the player to the attack sprites 
                #group and check for collisions
                self.attack_sprites.add(self.player)#populate the attack_sprites group with the player
                for attack_sprite in self.attack_sprites:
                    collision_sprites = pygame.sprite.spritecollide(attack_sprite,self.attackable_sprites,False)
                    #Check for collision with attackable sprites and deal damage to enemies
                    if collision_sprites:#check if there are any sprites in the collision_sprites list
                        for target_sprite in collision_sprites:#loop through each sprite
                            if target_sprite.sprite_type == 'enemy':#check if sprite_type is 'enemy'
                                if 'left' in target_sprite.status and 'right' in  self.player.status:#check if 
                                    #target_sprite is facing left and player is facing right
                                    target_sprite.take_damage(self.player)#call take_damage method on target_sprite
                                    #and passing in player object
                                elif 'right' in target_sprite.status and 'left' in  self.player.status:#check if 
                                    #target_sprite is facing right and player is facing left
                                    target_sprite.take_damage(self.player)#call take_damage method on target_sprite
                                    #and passing in player object
                                    
        elif 'attack' not in self.player.status and self.attack_sprites in self.player_groups:
            #check if the player is not attacking and the attack sprites have been added to the player groups
            self.player_groups.remove(self.attack_sprites)#remove the attack sprites from the player groups
        else:
           if self.attack_sprites in self.player_groups:#check if the attack sprites have been added to the player groups
               self.player_groups.remove(self.attack_sprites)#remove attack sprites

    def damage_player(self,amount):
        if self.player.vulnerable:#check if player is vulnerable
            self.player.health -= amount#reduce player's health and make player invulnerable
            self.player.vulnerable = False
            self.player.hurt_time = pygame.time.get_ticks()#stores time since player last hurt

    def enemy_defeated(self,amount):#adds to enemy_defeated counter each time enemy is killed
        self.player.enemy_defeated += 1
        self.player.exp += amount#add exp

    def toggle_upgrade(self):
        self.game_paused_for_upgrade = not self.game_paused_for_upgrade
    
    def get_player(self):
        return self.player

    def run(self):
        self.visible_sprites.draw(self.player)#draw the visible sprites and the player sprites
        self.ui.display(self.player)
        if self.game_paused_for_upgrade:
            self.upgrade.display()
            #display upgrade menu
        else:
            self.visible_sprites.update()#update the visible_sprites group
            self.player_attack_logic()#calls the player_attack_logic function
            self.visible_sprites.enemy_update(self.player)#calls the enemy_update method and pass in player object

class SortedSpriteGroup(pygame.sprite.Group):#sorts sprites
    def __init__(self):
        super().__init__()#calls the constructor method of the parent class
        self.surface = pygame.display.get_surface()#get the display surface
        self.half_width = self.surface.get_size()[0] // 2#calculate half of the display width
        self.half_height = self.surface.get_size()[1] // 2#calculate half of the display height
        self.offset = pygame.math.Vector2()#create a new vector to store the offset

    def draw(self,player):#method defining draw and takes in player as argument
        self.offset.x = player.rect.centerx - self.half_width#calculate the x offset of the player's center x position
        self.offset.y = player.rect.centery - self.half_height#calculate the  y offset of the player's center y position
        #drawing the background
        for sprite in sorted(self.sprites(), key=lambda sprite: sprite.rect.centery):#for loop iterating through all
            #sprites in self.sprite sorted by their centre y position using a lambda function
            if isinstance(sprite, Background):#checks if current sprite being drawn is an instance of the Background class
                offset_position = sprite.rect.topleft - self.offset#calculate the offset position of the sprite
                self.surface.blit(sprite.image, offset_position)#draw the sprite onto the screen
        #drawing the other sprites
        for sprite in sorted(self.sprites(), key=lambda sprite: sprite.rect.centery):#for loop iterating through all
            #sprites in self.sprite sorted by their centre y position using a lambda function
            if not isinstance(sprite, Background):#checks if current sprite being drawn is not an instance of the Background class
                offset_position = sprite.rect.topleft - self.offset#calculate the offset position of the sprite
                self.surface.blit(sprite.image, offset_position)#draw the sprite onto the screen

    def enemy_update(self,player):#enemy_update function and takes in player
        enemy_sprites = [#create a list of all sprites in the sprite group that have a sprite_type = 'enemy'
            sprite for sprite in self.sprites() if hasattr(sprite,'sprite_type') and sprite.sprite_type == 'enemy']
        for enemy in enemy_sprites:#for each enemy sprite
            enemy.enemy_update(player)#call the enemy_update method on that sprite with the player object as an argument