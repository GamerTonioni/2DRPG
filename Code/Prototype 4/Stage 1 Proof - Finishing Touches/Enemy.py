import pygame, sys
from Settings import *
from Character import Character

class Enemy(Character):
    def __init__(self,position,groups,obstacle_sprites,damage_player,enemy_defeated,enemy_type):
        super().__init__(groups)
        self.sprite_type = 'enemy'
        self.enemy_type = enemy_type
        #graphics
        self.import_enemy_assets()#load enemy images for animation
        self.status = 'right_idle'#initial status
        self.image = self.animations[self.status][self.frame_index]#sets the enemy image
        #movement
        self.rect = self.image.get_rect(topleft = position)#set the enemy's position
        self.hitbox = self.rect.inflate(0,-10)#needed so we can move the hitbox
        self.obstacle_sprites = obstacle_sprites#sprite group for obstacles
        #stats
        self.stats = {'health': 200, 'exp': 50, 'attack': 5, 'speed': 2,
                      'attack_distance': 50, 'notice_distance' : 300}#stats dictionary
        self.health = self.stats['health']#health
        self.exp = self.stats['exp']#exp
        self.speed = self.stats['speed']#speed
        self.attack_damage = self.stats['attack']#attack damage
        self.attack_distance = self.stats['attack_distance']#distance when enemy starts to attack
        self.notice_distance = self.stats['notice_distance']#distance when enemy starts to move towards player
        self.attack = 30
        self.resistance = 5
        #player interaction
        self.can_attack = True#whether enemy can attack
        self.attack_time = None#time since enemy last attacked player
        self.attack_cooldown = 400#cooldown between attacks
        self.damage_player = damage_player#whether enemy can damage player
        #self.add_exp = add_exp
        self.enemy_defeated = enemy_defeated
        #damage controls
        self.vulnerable = True#whether enemy is able to be attacked
        self.hit_time = None#time when enemy is last hit
        self.invincibility_duration = 500#duration when enemy cannot take damage
        self.end = False

    def check_player(self,player):#calculates distance and direction between enemy and player
        enemy_vec = pygame.math.Vector2(self.rect.center)#centre coordinate for enemy
        player_vec = pygame.math.Vector2(player.rect.center)#centre coordinate for player
        distance = (player_vec - enemy_vec).magnitude()#calculates the distance between the enemy and player
        if distance > 0:#checks if distance is greater than 0
            direction = (player_vec - enemy_vec).normalize()#calculate direction
        else:
            direction = pygame.math.Vector2()#creates zero vector when distance is 0
        return (distance,direction)#returns distance and direction values
    
    def get_status(self, player):#check if the enemy is to the left or right of the player 
        #and update status accordingly
        if self.hitbox.x < player.hitbox.x:
            if 'left' in self.status:
                self.status = self.status.replace('left','right')
        elif self.hitbox.x > player.hitbox.x:
            if 'right' in self.status:
                self.status = self.status.replace('right','left')

        distance = self.check_player(player)[0]#get the distance to the player
        if not 'dead' in self.status: #check if the enemy is dead and if not, update status 
            #based on the distance to the player
            if distance <= self.attack_distance and self.can_attack:#attack if in range and 
                #able to attack and update status accordingly
                if not 'attack' in self.status:
                    self.frame_index = 0
                    if 'idle' in self.status:
                        self.status = self.status.replace('_idle','_attack')
                    elif 'walk' in self.status:
                        self.status = self.status.replace('_walk','_attack')
                    else:
                        self.status = self.status + '_attack'

            elif distance <= self.notice_distance:#walk towards the player if in range but not able to 
                #attack and change status accorindly
                if not 'walk' in self.status:
                    if 'idle' in self.status:
                        self.status = self.status.replace('_idle','_walk')
                    elif 'attack' in self.status:
                        self.status = self.status.replace('_attack','_walk')
                    else:
                        self.status = self.status + '_walk'

            else:#idle if the player is out of range and change status accordingly
                if not 'idle' in self.status:
                    if 'attack' in self.status:
                        self.status = self.status.replace('_attack','_idle')
                    elif 'walk' in self.status:
                        self.status = self.status.replace('_walk','_idle')
                    else:
                        self.status = self.status + '_idle'

    def actions(self,player):
        if 'attack' in self.status:#checks if the enemy is attacking
            self.attack_time = pygame.time.get_ticks()#get the current game tick to track the attack time
            self.damage_player(self.attack_damage)#pass in attack_damage and damage the player
        elif 'walk' in self.status:#checks if the enemy is walking
            self.direction = self.check_player(player)[1]#get the direction of the player and set it
            #as the direction for the enemy to walk towards
        else:#otherwise when the enemy is not attacking or walking
            self.direction = pygame.math.Vector2()#direction becomes 0 so stops moving

    def animate(self):
            animation = self.animations[self.status]#get the animation for the current status
            self.frame_index += self.animation_speed#increment the frame index based on the animation speed
            if self.frame_index >= len(animation):#checks if the frame index goes beyond the number of frames in the animation, reset it to 0
                if 'dead' in self.status:
                    if self.frame_index >= len(animation):#checks if frame_index has exceeded length of animation
                        self.kill()
                        self.enemy_defeated(self.exp)
                if 'attack' in self.status:#checks if the status is "attack", and if so, set "can_attack" to False
                    self.can_attack = False
                self.frame_index = 0
            #set the image
            self.image = animation[int(self.frame_index)]#sets the sprite image to the current frame of the animation
            self.rect = self.image.get_rect(center = self.hitbox.center)#sets the sprite's hitbox to the center of the new image

            if not self.vulnerable and not 'dead' in self.status:#if the sprite is not vulnerable and not dead then the sprite can flicker
                #flicker
                alpha = self.wave_value()#retrieves alpha value for flicker
                self.image.set_alpha(alpha)
            else:
                self.image.set_alpha(255)#sets alpha value to 255 if sprite is vulnerable or dead

    def cooldown(self):#checks if enemy can attack again and if it can be hit
        current_time = pygame.time.get_ticks()
        if not self.can_attack:#checks if enemy can attack again
            if current_time - self.attack_time >= self.attack_cooldown:#checks if cooldown is greater 
                #than the time from the enemy's last hit to current time
                self.can_attack = True#enemy can attack again
        if not self.vulnerable:#checks if enemy can be attacked again
            if current_time - self.hit_time >= self.invincibility_duration:#checks if cooldown is greater 
                #than the time from when enemy was last attacked to current time
                self.vulnerable = True#enemy can be attacked again

    def take_damage(self,player):#reduce enemy health when hit by player
        if self.vulnerable:#checks if enemy can be hit
            self.direction = self.check_player(player)[1]
            self.health -= player.get_damage()#health is reduced
            self.hit_time = pygame.time.get_ticks()#saves time that enemy is hit
            self.vulnerable = False#enemy cannot take damage again until this is set back to True

    def check_death(self):#checks if enemy health is below 0
        if self.health <= 0:
            if 'right' in self.status:
                self.status = 'right_dead'#changes status
            elif 'left' in self.status:
                self.status = 'left_dead'#changes status
            
            if self.enemy_type == 'Vampire':
                self.end = True
                #self.screen = pygame.display.set_mode((WIDTH, HEIGHT))
                DEATH_TEXT1 = pygame.font.Font("Programming Project/Assets/BackgroundAssets/Font/font.ttf", 20).render(
                    "You have won.", 1, BLACK)
                DEATH_TEXT2 = pygame.font.Font("Programming Project/Assets/BackgroundAssets/Font/font.ttf", 20).render(
                    "Congratulations.", 1, BLACK)
                
                self.screen = pygame.display.get_surface()
                self.screen.blit(DEATH_TEXT1, (WIDTH / 2 - DEATH_TEXT1.get_width() / 2, HEIGHT / 3))#displays text onscreen
                self.screen.blit(DEATH_TEXT2, (WIDTH / 2 - DEATH_TEXT2.get_width() / 2, HEIGHT / 2))
                pygame.display.update()
                pygame.time.delay(3000) # wait for 3 seconds
                pygame.quit()#quits pygame library
                sys.exit()#exits program

    def hit_reaction(self):#handles what happens when enemy is hit
        if not self.vulnerable:#when enemy is not vulnerable
            self.direction *= -self.resistance#enemy is pushed back in the direction they are oppositely facing

    def update(self):#update enemy actions, movement, animation, cooldown and death status
        self.hit_reaction()
        self.move(self.speed)
        self.animate()
        self.cooldown()
        self.check_death()

    def enemy_update(self,player):#update enemy status, actions and animations based on player location
        self.get_status(player)
        self.actions(player)