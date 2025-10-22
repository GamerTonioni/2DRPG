import pygame
from Settings import *
from Character import Character

class Enemy(Character):
    def __init__(self,position,groups,obstacle_sprites,damage_player,enemy_defeated):#add_exp,enemy_defeated):
        super().__init__(groups)
        self.sprite_type = 'enemy'
        #graphics
        self.import_enemy_assets()#load enemy images for animation
        self.status = 'right_idle'#initial status
        self.image = self.animations[self.status][self.frame_index]#sets the enemy image
        #movement
        self.rect = self.image.get_rect(topleft = position)#set the enemy's position
        self.hitbox = self.rect.inflate(0,-10)#needed so we can move the hitbox
        self.obstacle_sprites = obstacle_sprites#sprite group for obstacles
        #stats
        self.stats = {'health': 100, 'exp': 1, 'attack': 50, 'speed': 2,
                     'attack_distance': 30, 'notice_distance' : 300}#stats dictionary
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

    def import_enemy_assets(self):
        #Walk Spritesheet
        self.right_walk_spritesheet = pygame.image.load(#loading spritesheet
			'Programming Project/Assets/CharacterAssets/Enemy/Skeleton/Skeleton_Warrior/Walk.png')
        self.right_walk1 = self.right_walk_spritesheet.subsurface(pygame.Rect(46,63,36,65))
        self.right_walk1_scaled = pygame.transform.scale(self.right_walk1,(32,32))
        self.right_walk2 = self.right_walk_spritesheet.subsurface(pygame.Rect(178,63,36,65))
        self.right_walk3 = self.right_walk_spritesheet.subsurface(pygame.Rect(300,63,52,65))
        self.right_walk4 = self.right_walk_spritesheet.subsurface(pygame.Rect(425,63,59,65))
        self.right_walk5 = self.right_walk_spritesheet.subsurface(pygame.Rect(555,63,52,65))
        self.right_walk6 = self.right_walk_spritesheet.subsurface(pygame.Rect(689,63,36,65))
        self.right_walk7 = self.right_walk_spritesheet.subsurface(pygame.Rect(814,63,36,65))

        self.left_walk1 = pygame.transform.flip(self.right_walk1,True,False)
        self.left_walk2 = pygame.transform.flip(self.right_walk2,True,False)
        self.left_walk3 = pygame.transform.flip(self.right_walk3,True,False)
        self.left_walk4 = pygame.transform.flip(self.right_walk4,True,False)
        self.left_walk5 = pygame.transform.flip(self.right_walk5,True,False)
        self.left_walk6 = pygame.transform.flip(self.right_walk6,True,False)
        self.left_walk7 = pygame.transform.flip(self.right_walk7,True,False)
        #Idle spritesheet
        self.right_idle_spritesheet = pygame.image.load(#loading spritesheet
            'Programming Project/Assets/CharacterAssets/Enemy/Skeleton/Skeleton_Warrior/Idle.png')
        self.right_idle1 = self.right_idle_spritesheet.subsurface(pygame.Rect(38,70,53,58))
        self.right_idle2 = self.right_idle_spritesheet.subsurface(pygame.Rect(166,70,51,58))
        self.right_idle3 = self.right_idle_spritesheet.subsurface(pygame.Rect(294,70,49,58))
        self.right_idle4 = self.right_idle_spritesheet.subsurface(pygame.Rect(422,71,47,57))
        self.right_idle5 = self.right_idle_spritesheet.subsurface(pygame.Rect(550,70,49,58))
        self.right_idle6 = self.right_idle_spritesheet.subsurface(pygame.Rect(678,70,51,58))
        self.right_idle7 = self.right_idle_spritesheet.subsurface(pygame.Rect(806,70,53,58))

        self.left_idle1 = pygame.transform.flip(self.right_idle1,True,False)
        self.left_idle2 = pygame.transform.flip(self.right_idle2,True,False)
        self.left_idle3 = pygame.transform.flip(self.right_idle3,True,False)
        self.left_idle4 = pygame.transform.flip(self.right_idle4,True,False)
        self.left_idle5 = pygame.transform.flip(self.right_idle5,True,False)
        self.left_idle6 = pygame.transform.flip(self.right_idle6,True,False)
        self.left_idle7 = pygame.transform.flip(self.right_idle7,True,False)

        #Attack spritesheet
        self.right_attack_spritesheet = pygame.image.load(#loading spritesheet
            'Programming Project/Assets/CharacterAssets/Enemy/Skeleton/Skeleton_Warrior/Attack_1.png')
        self.right_attack1 = self.right_attack_spritesheet.subsurface(pygame.Rect(22,66,47,62))
        self.right_attack2 = self.right_attack_spritesheet.subsurface(pygame.Rect(146,66,53,62))
        self.right_attack3 = self.right_attack_spritesheet.subsurface(pygame.Rect(291,69,42,59))
        self.right_attack4 = self.right_attack_spritesheet.subsurface(pygame.Rect(419,51,86,77))
        self.right_attack5 = self.right_attack_spritesheet.subsurface(pygame.Rect(548,74,48,54))

        self.left_attack1 = pygame.transform.flip(self.right_attack1,True,False)
        self.left_attack2 = pygame.transform.flip(self.right_attack2,True,False)
        self.left_attack3 = pygame.transform.flip(self.right_attack3,True,False)
        self.left_attack4 = pygame.transform.flip(self.right_attack4,True,False)
        self.left_attack5 = pygame.transform.flip(self.right_attack5,True,False)

        #Death spritesheet
        self.right_dead_spritesheet = pygame.image.load(#loading spritesheet
            'Programming Project/Assets/CharacterAssets/Enemy/Skeleton/Skeleton_Warrior/Dead.png')
        self.right_dead1 = self.right_dead_spritesheet.subsurface(pygame.Rect(43,70,39,58))
        self.right_dead2 = self.right_dead_spritesheet.subsurface(pygame.Rect(172,73,39,55))
        self.right_dead3 = self.right_dead_spritesheet.subsurface(pygame.Rect(287,91,51,37))
        self.right_dead4 = self.right_dead_spritesheet.subsurface(pygame.Rect(404,111,64,17))

        self.left_dead1 = pygame.transform.flip(self.right_dead1,True,False)
        self.left_dead2 = pygame.transform.flip(self.right_dead2,True,False)
        self.left_dead3 = pygame.transform.flip(self.right_dead3,True,False)
        self.left_dead4 = pygame.transform.flip(self.right_dead4,True,False)

        self.animations ={#animation dictionary
			'left_walk':[self.left_walk1,self.left_walk2,self.left_walk3,self.left_walk4
			    ,self.left_walk5, self.left_walk6, self.left_walk7 ],
			'right_walk':[self.right_walk1,self.right_walk2,self.right_walk3,self.right_walk4
			    ,self.right_walk5, self.right_walk6, self.right_walk7],
			'left_idle':[self.left_idle1,self.left_idle2,self.left_idle3,self.left_idle4,
                self.left_idle5, self.left_idle6, self.left_idle7],
			'right_idle':[self.right_idle1,self.right_idle2,self.right_idle3,self.right_idle4,
                self.right_idle5,self.right_idle6, self.right_idle7],
		    'left_attack':[self.left_attack1,self.left_attack2,self.left_attack3,self.left_attack4
			    ,self.left_attack5],
			'right_attack':[self.right_attack1,self.right_attack2,self.right_attack3,self.right_attack4
			    ,self.right_attack5],
            'right_dead':[self.right_dead1,self.right_dead2,self.right_dead3,self.right_dead4],
            'left_dead':[self.left_dead1,self.left_dead2,self.left_dead3,self.left_dead4]}
    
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

'''
class Skeleton_Warrior(Enemy):
    def __init__(self):
        super().__init__()
        self.import_enemy_assets()
        self.image = self.animations[self.status][self.frame_index]#sets the enemy image
        self.stats = {'health': 50, 'exp': 100, 'attack': 10, 'speed': 1,
                      'attack_distance': 30, 'notice_distance' : 300}#stats dictionary
        self.health = self.stats['health']#health
        self.exp = self.stats['exp']#exp
        self.speed = self.stats['speed']#speed
        self.attack_damage = self.stats['attack']#attack damage
        self.attack_distance = self.stats['attack_distance']#distance when enemy starts to attack
        self.notice_distance = self.stats['notice_distance']#distance when enemy starts to move towards player
    
    def import_enemy_assets(self):
        #Walk Spritesheet
        self.right_walk_spritesheet = pygame.image.load(#loading spritesheet
			'Programming Project/Assets/CharacterAssets/Enemy/Skeleton/Skeleton_Warrior/Walk.png')
        self.right_walk1 = self.right_walk_spritesheet.subsurface(pygame.Rect(46,63,36,65))
        self.right_walk1_scaled = pygame.transform.scale(self.right_walk1,(32,32))
        self.right_walk2 = self.right_walk_spritesheet.subsurface(pygame.Rect(178,63,36,65))
        self.right_walk3 = self.right_walk_spritesheet.subsurface(pygame.Rect(300,63,52,65))
        self.right_walk4 = self.right_walk_spritesheet.subsurface(pygame.Rect(425,63,59,65))
        self.right_walk5 = self.right_walk_spritesheet.subsurface(pygame.Rect(555,63,52,65))
        self.right_walk6 = self.right_walk_spritesheet.subsurface(pygame.Rect(689,63,36,65))
        self.right_walk7 = self.right_walk_spritesheet.subsurface(pygame.Rect(814,63,36,65))

        self.left_walk1 = pygame.transform.flip(self.right_walk1,True,False)
        self.left_walk2 = pygame.transform.flip(self.right_walk2,True,False)
        self.left_walk3 = pygame.transform.flip(self.right_walk3,True,False)
        self.left_walk4 = pygame.transform.flip(self.right_walk4,True,False)
        self.left_walk5 = pygame.transform.flip(self.right_walk5,True,False)
        self.left_walk6 = pygame.transform.flip(self.right_walk6,True,False)
        self.left_walk7 = pygame.transform.flip(self.right_walk7,True,False)
        #Idle spritesheet
        self.right_idle_spritesheet = pygame.image.load(#loading spritesheet
            'Programming Project/Assets/CharacterAssets/Enemy/Skeleton/Skeleton_Warrior/Idle.png')
        self.right_idle1 = self.right_idle_spritesheet.subsurface(pygame.Rect(38,70,53,58))
        self.right_idle2 = self.right_idle_spritesheet.subsurface(pygame.Rect(166,70,51,58))
        self.right_idle3 = self.right_idle_spritesheet.subsurface(pygame.Rect(294,70,49,58))
        self.right_idle4 = self.right_idle_spritesheet.subsurface(pygame.Rect(422,71,47,57))
        self.right_idle5 = self.right_idle_spritesheet.subsurface(pygame.Rect(550,70,49,58))
        self.right_idle6 = self.right_idle_spritesheet.subsurface(pygame.Rect(678,70,51,58))
        self.right_idle7 = self.right_idle_spritesheet.subsurface(pygame.Rect(806,70,53,58))

        self.left_idle1 = pygame.transform.flip(self.right_idle1,True,False)
        self.left_idle2 = pygame.transform.flip(self.right_idle2,True,False)
        self.left_idle3 = pygame.transform.flip(self.right_idle3,True,False)
        self.left_idle4 = pygame.transform.flip(self.right_idle4,True,False)
        self.left_idle5 = pygame.transform.flip(self.right_idle5,True,False)
        self.left_idle6 = pygame.transform.flip(self.right_idle6,True,False)
        self.left_idle7 = pygame.transform.flip(self.right_idle7,True,False)

        #Attack spritesheet
        self.right_attack_spritesheet = pygame.image.load(#loading spritesheet
            'Programming Project/Assets/CharacterAssets/Enemy/Skeleton/Skeleton_Warrior/Attack_1.png')
        self.right_attack1 = self.right_attack_spritesheet.subsurface(pygame.Rect(22,66,47,62))
        self.right_attack2 = self.right_attack_spritesheet.subsurface(pygame.Rect(146,66,53,62))
        self.right_attack3 = self.right_attack_spritesheet.subsurface(pygame.Rect(291,69,42,59))
        self.right_attack4 = self.right_attack_spritesheet.subsurface(pygame.Rect(419,51,86,77))
        self.right_attack5 = self.right_attack_spritesheet.subsurface(pygame.Rect(548,74,48,54))

        self.left_attack1 = pygame.transform.flip(self.right_attack1,True,False)
        self.left_attack2 = pygame.transform.flip(self.right_attack2,True,False)
        self.left_attack3 = pygame.transform.flip(self.right_attack3,True,False)
        self.left_attack4 = pygame.transform.flip(self.right_attack4,True,False)
        self.left_attack5 = pygame.transform.flip(self.right_attack5,True,False)

        #Death spritesheet
        self.right_dead_spritesheet = pygame.image.load(#loading spritesheet
            'Programming Project/Assets/CharacterAssets/Enemy/Skeleton/Skeleton_Warrior/Dead.png')
        self.right_dead1 = self.right_dead_spritesheet.subsurface(pygame.Rect(43,70,39,58))
        self.right_dead2 = self.right_dead_spritesheet.subsurface(pygame.Rect(172,73,39,55))
        self.right_dead3 = self.right_dead_spritesheet.subsurface(pygame.Rect(287,91,51,37))
        self.right_dead4 = self.right_dead_spritesheet.subsurface(pygame.Rect(404,111,64,17))

        self.left_dead1 = pygame.transform.flip(self.right_dead1,True,False)
        self.left_dead2 = pygame.transform.flip(self.right_dead2,True,False)
        self.left_dead3 = pygame.transform.flip(self.right_dead3,True,False)
        self.left_dead4 = pygame.transform.flip(self.right_dead4,True,False)

        self.animations ={#animation dictionary
			'left_walk':[self.left_walk1,self.left_walk2,self.left_walk3,self.left_walk4
			    ,self.left_walk5, self.left_walk6, self.left_walk7 ],
			'right_walk':[self.right_walk1,self.right_walk2,self.right_walk3,self.right_walk4
			    ,self.right_walk5, self.right_walk6, self.right_walk7],
			'left_idle':[self.left_idle1,self.left_idle2,self.left_idle3,self.left_idle4,
                self.left_idle5, self.left_idle6, self.left_idle7],
			'right_idle':[self.right_idle1,self.right_idle2,self.right_idle3,self.right_idle4,
                self.right_idle5,self.right_idle6, self.right_idle7],
		    'left_attack':[self.left_attack1,self.left_attack2,self.left_attack3,self.left_attack4
			    ,self.left_attack5],
			'right_attack':[self.right_attack1,self.right_attack2,self.right_attack3,self.right_attack4
			    ,self.right_attack5],
            'right_dead':[self.right_dead1,self.right_dead2,self.right_dead3,self.right_dead4],
            'left_dead':[self.left_dead1,self.left_dead2,self.left_dead3,self.left_dead4]}

class Knight_1(Enemy):


    def __init__(self):
        super().__init__()
        self.import_enemy_assets()
        self.image = self.animations[self.status][self.frame_index]#sets the enemy image
        self.stats = {'health': 100, 'exp': 300, 'attack': 50, 'speed': 3,
                      'attack_distance': 30, 'notice_distance' : 300}#stats dictionary
        self.health = self.stats['health']#health
        self.exp = self.stats['exp']#exp
        self.speed = self.stats['speed']#speed
        self.attack_damage = self.stats['attack']#attack damage
        self.attack_distance = self.stats['attack_distance']#distance when enemy starts to attack
        self.notice_distance = self.stats['notice_distance']#distance when enemy starts to move towards player
    
    def import_enemy_assets(self):

        #Walk Spritesheet
        self.right_walk_spritesheet = pygame.image.load(#loading spritesheet
			'Programming Project/Assets/CharacterAssets/Enemy/Knight/Knight_1/Walk.png')
        self.right_walk1 = self.right_walk_spritesheet.subsurface(pygame.Rect(35,22,40,64))
        self.right_walk1_scaled = pygame.transform.scale(self.right_walk1,(32,32))
        self.right_walk2 = self.right_walk_spritesheet.subsurface(pygame.Rect(101,23,43,63))
        self.right_walk3 = self.right_walk_spritesheet.subsurface(pygame.Rect(170,23,48,63))
        self.right_walk4 = self.right_walk_spritesheet.subsurface(pygame.Rect(244,22,47,64))
        self.right_walk5 = self.right_walk_spritesheet.subsurface(pygame.Rect(317,22,46,64))
        self.right_walk6 = self.right_walk_spritesheet.subsurface(pygame.Rect(369,23,43,63))
        self.right_walk7 = self.right_walk_spritesheet.subsurface(pygame.Rect(438,22,43,64))
        self.right_walk8 = self.right_walk_spritesheet.subsurface(pygame.Rect(507,22,44,64))

        self.left_walk1 = pygame.transform.flip(self.right_walk1,True,False)
        self.left_walk2 = pygame.transform.flip(self.right_walk2,True,False)
        self.left_walk3 = pygame.transform.flip(self.right_walk3,True,False)
        self.left_walk4 = pygame.transform.flip(self.right_walk4,True,False)
        self.left_walk5 = pygame.transform.flip(self.right_walk5,True,False)
        self.left_walk6 = pygame.transform.flip(self.right_walk6,True,False)
        self.left_walk7 = pygame.transform.flip(self.right_walk7,True,False)
        self.left_walk8 = pygame.transform.flip(self.right_walk8,True,False)

        #Idle spritesheet
        self.right_idle_spritesheet = pygame.image.load(#loading spritesheet
            'Programming Project/Assets/CharacterAssets/Enemy/Knight/Knight_1/Idle.png')
        self.right_idle1 = self.right_idle_spritesheet.subsurface(pygame.Rect(24,22,43,64))
        self.right_idle2 = self.right_idle_spritesheet.subsurface(pygame.Rect(91,22,43,64))
        self.right_idle3 = self.right_idle_spritesheet.subsurface(pygame.Rect(158,22,43,64))
        self.right_idle4 = self.right_idle_spritesheet.subsurface(pygame.Rect(225,22,43,64))

        self.left_idle1 = pygame.transform.flip(self.right_idle1,True,False)
        self.left_idle2 = pygame.transform.flip(self.right_idle2,True,False)
        self.left_idle3 = pygame.transform.flip(self.right_idle3,True,False)
        self.left_idle4 = pygame.transform.flip(self.right_idle4,True,False)

        #Attack spritesheet
        self.right_attack_spritesheet = pygame.image.load(#loading spritesheet
            'Programming Project/Assets/CharacterAssets/Enemy/Knight/Knight_1/Attack_1.png')
        self.right_attack1 = self.right_attack_spritesheet.subsurface(pygame.Rect(26,22,43,64))
        self.right_attack2 = self.right_attack_spritesheet.subsurface(pygame.Rect(92,22,59,64))
        self.right_attack3 = self.right_attack_spritesheet.subsurface(pygame.Rect(174,22,64,64))
        self.right_attack4 = self.right_attack_spritesheet.subsurface(pygame.Rect(273,22,33,64))
        self.right_attack5 = self.right_attack_spritesheet.subsurface(pygame.Rect(341,12,45,74))

        self.left_attack1 = pygame.transform.flip(self.right_attack1,True,False)
        self.left_attack2 = pygame.transform.flip(self.right_attack2,True,False)
        self.left_attack3 = pygame.transform.flip(self.right_attack3,True,False)
        self.left_attack4 = pygame.transform.flip(self.right_attack4,True,False)
        self.left_attack5 = pygame.transform.flip(self.right_attack5,True,False)

        #Death spritesheet
        self.right_dead_spritesheet = pygame.image.load(#loading spritesheet
            'Programming Project/Assets/CharacterAssets/Enemy/Knight/Knight_1/Dead.png')
        self.right_dead1 = self.right_dead_spritesheet.subsurface(pygame.Rect(25,28,43,58))
        self.right_dead2 = self.right_dead_spritesheet.subsurface(pygame.Rect(98,41,47,45))
        self.right_dead3 = self.right_dead_spritesheet.subsurface(pygame.Rect(180,52,45,34))
        self.right_dead4 = self.right_dead_spritesheet.subsurface(pygame.Rect(259,53,50,33))
        self.right_dead5 = self.right_dead_spritesheet.subsurface(pygame.Rect(336,53,54,33))
        self.right_dead6 = self.right_dead_spritesheet.subsurface(pygame.Rect(412,53,54,33))

        self.left_dead1 = pygame.transform.flip(self.right_dead1,True,False)
        self.left_dead2 = pygame.transform.flip(self.right_dead2,True,False)
        self.left_dead3 = pygame.transform.flip(self.right_dead3,True,False)
        self.left_dead4 = pygame.transform.flip(self.right_dead4,True,False)
        self.left_dead5 = pygame.transform.flip(self.right_dead5,True,False)
        self.left_dead6 = pygame.transform.flip(self.right_dead6,True,False)

        self.animations ={#animation dictionary
			'left_walk':[self.left_walk1,self.left_walk2,self.left_walk3,self.left_walk4
			    ,self.left_walk5, self.left_walk6, self.left_walk7, self.left_walk8],
			'right_walk':[self.right_walk1,self.right_walk2,self.right_walk3,self.right_walk4
			    ,self.right_walk5, self.right_walk6, self.right_walk7, self.right_walk8],
			'left_idle':[self.left_idle1,self.left_idle2,self.left_idle3,self.left_idle4,
                ],
			'right_idle':[self.right_idle1,self.right_idle2,self.right_idle3,self.right_idle4,
                ],
		    'left_attack':[self.left_attack1,self.left_attack2,self.left_attack3,self.left_attack4
			    ,self.left_attack5],
			'right_attack':[self.right_attack1,self.right_attack2,self.right_attack3,self.right_attack4
			    ,self.right_attack5],
            'right_dead':[self.right_dead1,self.right_dead2,self.right_dead3,self.right_dead4,
                          self.right_dead5,self.right_dead6],
            'left_dead':[self.left_dead1,self.left_dead2,self.left_dead3,self.left_dead4,
                          self.left_dead5,self.left_dead6]}
        


'''