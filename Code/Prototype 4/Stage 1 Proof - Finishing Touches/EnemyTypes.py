#More enemy types
import pygame
from Enemy import Enemy
from Settings import *


class Skeleton(Enemy):
    def __init__(self,position,groups,obstacle_sprites,damage_player,enemy_defeated,):
        super().__init__(position,groups,obstacle_sprites,damage_player,enemy_defeated,'Skeleton')
        self.stats = {'health': 20, 'exp': 50, 'attack': 1, 'speed': 1, 'attack_distance': 50, 'notice_distance' : 100}
        #Reassign individual stats based on the updated stats dictionary
        self.health = self.stats['health']
        self.exp = self.stats['exp']
        self.speed = self.stats['speed']
        self.attack_damage = self.stats['attack']
        self.attack_distance = self.stats['attack_distance']
        self.notice_distance = self.stats['notice_distance']

    def import_enemy_assets(self):
        #Walk Spritesheet
        self.right_walk_spritesheet = pygame.image.load(#loading spritesheet
			'Programming Project/Assets/CharacterAssets/Enemy/Skeleton/Skeleton_Warrior/Walk.png')
        self.right_walk1 = self.right_walk_spritesheet.subsurface(pygame.Rect(46,63,36,65))
        #self.right_walk1_scaled = pygame.transform.scale(self.right_walk1,(32,32))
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

class  Zombie(Enemy):
    def __init__(self,position,groups,obstacle_sprites,damage_player,enemy_defeated):
        super().__init__(position,groups,obstacle_sprites,damage_player,enemy_defeated,'Zombie')
        self.stats = {'health': 50, 'exp': 250, 'attack': 20, 'speed': 2, 'attack_distance': 50, 'notice_distance' : 150}
        #Reassign individual stats based on the updated stats dictionary
        self.health = self.stats['health']
        self.exp = self.stats['exp']
        self.speed = self.stats['speed']
        self.attack_damage = self.stats['attack']
        self.attack_distance = self.stats['attack_distance']
        self.notice_distance = self.stats['notice_distance']

    def import_enemy_assets(self):
        #Walk Spritesheet
        self.right_walk_spritesheet = pygame.image.load(#loading spritesheet
			'Programming Project/Assets/CharacterAssets/Enemy/Zombie/Wild Zombie/Walk.png')
        self.right_walk1 = self.right_walk_spritesheet.subsurface(pygame.Rect(18,60,51,36))
        #self.right_walk1_scaled = pygame.transform.scale(self.right_walk1,(32,32))
        self.right_walk2 = self.right_walk_spritesheet.subsurface(pygame.Rect(116,66,54,30))
        self.right_walk3 = self.right_walk_spritesheet.subsurface(pygame.Rect(212,70,63,26))
        self.right_walk4 = self.right_walk_spritesheet.subsurface(pygame.Rect(312,71,55,25))
        self.right_walk5 = self.right_walk_spritesheet.subsurface(pygame.Rect(409,64,58,32))
        self.right_walk6 = self.right_walk_spritesheet.subsurface(pygame.Rect(505,62,51,34))
        self.right_walk7 = self.right_walk_spritesheet.subsurface(pygame.Rect(601,65,54,31))
        self.right_walk8 = self.right_walk_spritesheet.subsurface(pygame.Rect(692,71,63,25))
        self.right_walk9 = self.right_walk_spritesheet.subsurface(pygame.Rect(789,70,55,26))
        self.right_walk10 = self.right_walk_spritesheet.subsurface(pygame.Rect(885,64,57,32))

        self.left_walk1 = pygame.transform.flip(self.right_walk1,True,False)
        self.left_walk2 = pygame.transform.flip(self.right_walk2,True,False)
        self.left_walk3 = pygame.transform.flip(self.right_walk3,True,False)
        self.left_walk4 = pygame.transform.flip(self.right_walk4,True,False)
        self.left_walk5 = pygame.transform.flip(self.right_walk5,True,False)
        self.left_walk6 = pygame.transform.flip(self.right_walk6,True,False)
        self.left_walk7 = pygame.transform.flip(self.right_walk7,True,False)
        self.left_walk8 = pygame.transform.flip(self.right_walk8,True,False)
        self.left_walk9 = pygame.transform.flip(self.right_walk9,True,False)
        self.left_walk10 = pygame.transform.flip(self.right_walk10,True,False)

        #Idle spritesheet
        self.right_idle_spritesheet = pygame.image.load(#loading spritesheet
            'Programming Project/Assets/CharacterAssets/Enemy/Zombie/Wild Zombie/Idle.png')
        self.right_idle1 = self.right_idle_spritesheet.subsurface(pygame.Rect(33,63,30,33))
        self.right_idle2 = self.right_idle_spritesheet.subsurface(pygame.Rect(129,63,30,33))
        self.right_idle3 = self.right_idle_spritesheet.subsurface(pygame.Rect(225,63,30,33))
        self.right_idle4 = self.right_idle_spritesheet.subsurface(pygame.Rect(321,63,30,33))
        self.right_idle5 = self.right_idle_spritesheet.subsurface(pygame.Rect(417,63,30,33))
        self.right_idle6 = self.right_idle_spritesheet.subsurface(pygame.Rect(513,63,30,33))
        self.right_idle7 = self.right_idle_spritesheet.subsurface(pygame.Rect(609,63,30,33))
        self.right_idle8 = self.right_idle_spritesheet.subsurface(pygame.Rect(705,63,30,33))
        self.right_idle9 = self.right_idle_spritesheet.subsurface(pygame.Rect(801,63,30,33))

        self.left_idle1 = pygame.transform.flip(self.right_idle1,True,False)
        self.left_idle2 = pygame.transform.flip(self.right_idle2,True,False)
        self.left_idle3 = pygame.transform.flip(self.right_idle3,True,False)
        self.left_idle4 = pygame.transform.flip(self.right_idle4,True,False)
        self.left_idle5 = pygame.transform.flip(self.right_idle5,True,False)
        self.left_idle6 = pygame.transform.flip(self.right_idle6,True,False)
        self.left_idle7 = pygame.transform.flip(self.right_idle7,True,False)
        self.left_idle8 = pygame.transform.flip(self.right_idle8,True,False)
        self.left_idle9 = pygame.transform.flip(self.right_idle9,True,False)

        #Attack spritesheet
        self.right_attack_spritesheet = pygame.image.load(#loading spritesheet
            'Programming Project/Assets/CharacterAssets/Enemy/Zombie/Wild Zombie/Attack_1.png')
        self.right_attack1 = self.right_attack_spritesheet.subsurface(pygame.Rect(32,54,37,42))
        self.right_attack2 = self.right_attack_spritesheet.subsurface(pygame.Rect(128,52,36,44))
        self.right_attack3 = self.right_attack_spritesheet.subsurface(pygame.Rect(224,49,54,47))
        self.right_attack4 = self.right_attack_spritesheet.subsurface(pygame.Rect(320,44,33,52))

        self.left_attack1 = pygame.transform.flip(self.right_attack1,True,False)
        self.left_attack2 = pygame.transform.flip(self.right_attack2,True,False)
        self.left_attack3 = pygame.transform.flip(self.right_attack3,True,False)
        self.left_attack4 = pygame.transform.flip(self.right_attack4,True,False)

        #Death spritesheet
        self.right_dead_spritesheet = pygame.image.load(#loading spritesheet
            'Programming Project/Assets/CharacterAssets/Enemy/Zombie/Wild Zombie/Dead.png')
        self.right_dead1 = self.right_dead_spritesheet.subsurface(pygame.Rect(18,51,45,45))
        self.right_dead2 = self.right_dead_spritesheet.subsurface(pygame.Rect(114,50,45,46))
        self.right_dead3 = self.right_dead_spritesheet.subsurface(pygame.Rect(210,53,63,43))
        self.right_dead4 = self.right_dead_spritesheet.subsurface(pygame.Rect(310,70,70,26))
        self.right_dead5 = self.right_dead_spritesheet.subsurface(pygame.Rect(406,86,74,10))


        self.left_dead1 = pygame.transform.flip(self.right_dead1,True,False)
        self.left_dead2 = pygame.transform.flip(self.right_dead2,True,False)
        self.left_dead3 = pygame.transform.flip(self.right_dead3,True,False)
        self.left_dead4 = pygame.transform.flip(self.right_dead4,True,False)
        self.left_dead5 = pygame.transform.flip(self.right_dead5,True,False)

        self.animations ={#animation dictionary
			'left_walk':[self.left_walk1,self.left_walk2,self.left_walk3,self.left_walk4,self.left_walk5,
                self.left_walk6,self.left_walk7,self.left_walk8,self.left_walk9,self.left_walk10],
			'right_walk':[self.right_walk1,self.right_walk2,self.right_walk3,self.right_walk4,self.right_walk5, 
                self.right_walk6, self.right_walk7,self.right_walk8,self.right_walk9,self.right_walk10],
			'left_idle':[self.left_idle1,self.left_idle2,self.left_idle3,self.left_idle4,
                self.left_idle5, self.left_idle6,self.left_idle7,self.left_idle8,self.left_idle9],
			'right_idle':[self.right_idle1,self.right_idle2,self.right_idle3,self.right_idle4,
                self.right_idle5,self.right_idle6,self.right_idle7,self.right_idle8,self.right_idle9],
		    'left_attack':[self.left_attack1,self.left_attack2,self.left_attack3,self.left_attack4],
			'right_attack':[self.right_attack1,self.right_attack2,self.right_attack3,self.right_attack4],
            'right_dead':[self.right_dead1,self.right_dead2,self.right_dead3,self.right_dead4,self.right_dead5],
            'left_dead':[self.left_dead1,self.left_dead2,self.left_dead3,self.left_dead4,self.left_dead5]}

class  Werewolf(Enemy):
    def __init__(self,position,groups,obstacle_sprites,damage_player,enemy_defeated):
        super().__init__(position,groups,obstacle_sprites,damage_player,enemy_defeated,'Werewolf')
        self.stats = {'health': 150, 'exp': 1500, 'attack': 50, 'speed': 4, 'attack_distance': 50, 'notice_distance' : 200}
        #Reassign individual stats based on the updated stats dictionary
        self.health = self.stats['health']
        self.exp = self.stats['exp']
        self.speed = self.stats['speed']
        self.attack_damage = self.stats['attack']
        self.attack_distance = self.stats['attack_distance']
        self.notice_distance = self.stats['notice_distance']

    def import_enemy_assets(self):
        #Walk Spritesheet
        self.right_walk_spritesheet = pygame.image.load(#loading spritesheet
			'Programming Project/Assets/CharacterAssets/Enemy/Werewolf/Black_Werewolf/walk.png')
        self.right_walk1 = self.right_walk_spritesheet.subsurface(pygame.Rect(19,53,86,75))
        #self.right_walk1_scaled = pygame.transform.scale(self.right_walk1,(32,32))
        self.right_walk2 = self.right_walk_spritesheet.subsurface(pygame.Rect(148,52,84,76))
        self.right_walk3 = self.right_walk_spritesheet.subsurface(pygame.Rect(277,51,83,77))
        self.right_walk4 = self.right_walk_spritesheet.subsurface(pygame.Rect(406,50,81,78))
        self.right_walk5 = self.right_walk_spritesheet.subsurface(pygame.Rect(535,51,80,77))
        self.right_walk6 = self.right_walk_spritesheet.subsurface(pygame.Rect(664,52,80,76))
        self.right_walk7 = self.right_walk_spritesheet.subsurface(pygame.Rect(792,53,81,75))
        self.right_walk8 = self.right_walk_spritesheet.subsurface(pygame.Rect(919,52,81,76))
        self.right_walk9 = self.right_walk_spritesheet.subsurface(pygame.Rect(1046,51,82,77))
        self.right_walk10 = self.right_walk_spritesheet.subsurface(pygame.Rect(1174,50,82,78))
        self.right_walk11 = self.right_walk_spritesheet.subsurface(pygame.Rect(1298,51,87,77))

        self.left_walk1 = pygame.transform.flip(self.right_walk1,True,False)
        self.left_walk2 = pygame.transform.flip(self.right_walk2,True,False)
        self.left_walk3 = pygame.transform.flip(self.right_walk3,True,False)
        self.left_walk4 = pygame.transform.flip(self.right_walk4,True,False)
        self.left_walk5 = pygame.transform.flip(self.right_walk5,True,False)
        self.left_walk6 = pygame.transform.flip(self.right_walk6,True,False)
        self.left_walk7 = pygame.transform.flip(self.right_walk7,True,False)
        self.left_walk8 = pygame.transform.flip(self.right_walk8,True,False)
        self.left_walk9 = pygame.transform.flip(self.right_walk9,True,False)
        self.left_walk10 = pygame.transform.flip(self.right_walk10,True,False)
        self.left_walk11 = pygame.transform.flip(self.right_walk11,True,False)

        #Idle spritesheet
        self.right_idle_spritesheet = pygame.image.load(#loading spritesheet
            'Programming Project/Assets/CharacterAssets/Enemy/Werewolf/Black_Werewolf/Idle.png')
        self.right_idle1 = self.right_idle_spritesheet.subsurface(pygame.Rect(36,71,76,57))
        self.right_idle2 = self.right_idle_spritesheet.subsurface(pygame.Rect(163,71,77,57))
        self.right_idle3 = self.right_idle_spritesheet.subsurface(pygame.Rect(291,70,77,58))
        self.right_idle4 = self.right_idle_spritesheet.subsurface(pygame.Rect(419,70,77,58))
        self.right_idle5 = self.right_idle_spritesheet.subsurface(pygame.Rect(546,70,78,58))
        self.right_idle6 = self.right_idle_spritesheet.subsurface(pygame.Rect(675,70,77,58))
        self.right_idle7 = self.right_idle_spritesheet.subsurface(pygame.Rect(803,70,77,58))
        self.right_idle8 = self.right_idle_spritesheet.subsurface(pygame.Rect(931,71,77,57))

        self.left_idle1 = pygame.transform.flip(self.right_idle1,True,False)
        self.left_idle2 = pygame.transform.flip(self.right_idle2,True,False)
        self.left_idle3 = pygame.transform.flip(self.right_idle3,True,False)
        self.left_idle4 = pygame.transform.flip(self.right_idle4,True,False)
        self.left_idle5 = pygame.transform.flip(self.right_idle5,True,False)
        self.left_idle6 = pygame.transform.flip(self.right_idle6,True,False)
        self.left_idle7 = pygame.transform.flip(self.right_idle7,True,False)
        self.left_idle8 = pygame.transform.flip(self.right_idle8,True,False)
        
        #Attack spritesheet
        self.right_attack_spritesheet = pygame.image.load(#loading spritesheet
            'Programming Project/Assets/CharacterAssets/Enemy/Werewolf/Black_Werewolf/Attack_1.png')
        self.right_attack1 = self.right_attack_spritesheet.subsurface(pygame.Rect(23,53,86,75))
        self.right_attack2 = self.right_attack_spritesheet.subsurface(pygame.Rect(152,44,80,84))
        self.right_attack3 = self.right_attack_spritesheet.subsurface(pygame.Rect(283,42,77,86))
        self.right_attack4 = self.right_attack_spritesheet.subsurface(pygame.Rect(409,39,68,89))
        self.right_attack5 = self.right_attack_spritesheet.subsurface(pygame.Rect(542,41,91,87))
        self.right_attack6 = self.right_attack_spritesheet.subsurface(pygame.Rect(675,44,70,84))

        self.left_attack1 = pygame.transform.flip(self.right_attack1,True,False)
        self.left_attack2 = pygame.transform.flip(self.right_attack2,True,False)
        self.left_attack3 = pygame.transform.flip(self.right_attack3,True,False)
        self.left_attack4 = pygame.transform.flip(self.right_attack4,True,False)
        self.left_attack5 = pygame.transform.flip(self.right_attack5,True,False)
        self.left_attack6 = pygame.transform.flip(self.right_attack6,True,False)

        #Death spritesheet
        self.right_dead_spritesheet = pygame.image.load(#loading spritesheet
            'Programming Project/Assets/CharacterAssets/Enemy/Werewolf/Black_Werewolf/Dead.png')
        self.right_dead1 = self.right_dead_spritesheet.subsurface(pygame.Rect(19,78,83,50))
        self.right_dead2 = self.right_dead_spritesheet.subsurface(pygame.Rect(147,106,89,22))

        self.left_dead1 = pygame.transform.flip(self.right_dead1,True,False)
        self.left_dead2 = pygame.transform.flip(self.right_dead2,True,False)

        self.animations ={#animation dictionary
			'left_walk':[self.left_walk1,self.left_walk2,self.left_walk3,self.left_walk4,self.left_walk5,
                self.left_walk6,self.left_walk7,self.left_walk8,self.left_walk9,self.left_walk10,self.left_walk11],
			'right_walk':[self.right_walk1,self.right_walk2,self.right_walk3,self.right_walk4,self.right_walk5, 
                self.right_walk6, self.right_walk7,self.right_walk8,self.right_walk9,self.right_walk10,self.right_walk11],
			'left_idle':[self.left_idle1,self.left_idle2,self.left_idle3,self.left_idle4,
                self.left_idle5, self.left_idle6,self.left_idle7,self.left_idle8],
			'right_idle':[self.right_idle1,self.right_idle2,self.right_idle3,self.right_idle4,
                self.right_idle5,self.right_idle6,self.right_idle7,self.right_idle8],
		    'left_attack':[self.left_attack1,self.left_attack2,self.left_attack3,self.left_attack4,self.left_attack5,
                self.left_attack6],
			'right_attack':[self.right_attack1,self.right_attack2,self.right_attack3,self.right_attack4,self.right_attack5,
                self.right_attack6],
            'right_dead':[self.right_dead1,self.right_dead2],
            'left_dead':[self.left_dead1,self.left_dead2]}

class  Vampire(Enemy):
    def __init__(self,position,groups,obstacle_sprites,damage_player,enemy_defeated):
        super().__init__(position,groups,obstacle_sprites,damage_player,enemy_defeated,'Vampire')
        self.stats = {'health': 500, 'exp': 5000, 'attack': 80, 'speed': 6, 'attack_distance': 50, 'notice_distance' : 300}
        #Reassign individual stats based on the updated stats dictionary
        self.health = self.stats['health']
        self.exp = self.stats['exp']
        self.speed = self.stats['speed']
        self.attack_damage = self.stats['attack']
        self.attack_distance = self.stats['attack_distance']
        self.notice_distance = self.stats['notice_distance']

    def import_enemy_assets(self):
        #Walk Spritesheet
        self.right_walk_spritesheet = pygame.image.load(#loading spritesheet
			'Programming Project/Assets/CharacterAssets/Enemy/Vampire/Converted_Vampire/Walk.png')
        self.right_walk1 = self.right_walk_spritesheet.subsurface(pygame.Rect(27,52,42,76))
        #self.right_walk1_scaled = pygame.transform.scale(self.right_walk1,(32,32))
        self.right_walk2 = self.right_walk_spritesheet.subsurface(pygame.Rect(155,51,48,77))
        self.right_walk3 = self.right_walk_spritesheet.subsurface(pygame.Rect(283,50,40,78))
        self.right_walk4 = self.right_walk_spritesheet.subsurface(pygame.Rect(411,49,38,79))
        self.right_walk5 = self.right_walk_spritesheet.subsurface(pygame.Rect(539,50,43,78))
        self.right_walk6 = self.right_walk_spritesheet.subsurface(pygame.Rect(667,51,48,77))
        self.right_walk7 = self.right_walk_spritesheet.subsurface(pygame.Rect(795,52,40,76))
        self.right_walk8 = self.right_walk_spritesheet.subsurface(pygame.Rect(923,52,37,76))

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
            'Programming Project/Assets/CharacterAssets/Enemy/Vampire/Converted_Vampire/Idle.png')
        self.right_idle1 = self.right_idle_spritesheet.subsurface(pygame.Rect(30,52,49,76))
        self.right_idle2 = self.right_idle_spritesheet.subsurface(pygame.Rect(158,51,49,77))
        self.right_idle3 = self.right_idle_spritesheet.subsurface(pygame.Rect(286,51,49,77))
        self.right_idle4 = self.right_idle_spritesheet.subsurface(pygame.Rect(414,50,49,78))
        self.right_idle5 = self.right_idle_spritesheet.subsurface(pygame.Rect(542,51,49,77))

        self.left_idle1 = pygame.transform.flip(self.right_idle1,True,False)
        self.left_idle2 = pygame.transform.flip(self.right_idle2,True,False)
        self.left_idle3 = pygame.transform.flip(self.right_idle3,True,False)
        self.left_idle4 = pygame.transform.flip(self.right_idle4,True,False)
        self.left_idle5 = pygame.transform.flip(self.right_idle5,True,False)
        
        #Attack spritesheet
        self.right_attack_spritesheet = pygame.image.load(#loading spritesheet
            'Programming Project/Assets/CharacterAssets/Enemy/Vampire/Converted_Vampire/Attack_1.png')
        self.right_attack1 = self.right_attack_spritesheet.subsurface(pygame.Rect(15,50,59,78))
        self.right_attack2 = self.right_attack_spritesheet.subsurface(pygame.Rect(149,49,55,79))
        self.right_attack3 = self.right_attack_spritesheet.subsurface(pygame.Rect(311,53,32,75))
        self.right_attack4 = self.right_attack_spritesheet.subsurface(pygame.Rect(429,58,79,70))
        self.right_attack5 = self.right_attack_spritesheet.subsurface(pygame.Rect(557,58,79,70))

        self.left_attack1 = pygame.transform.flip(self.right_attack1,True,False)
        self.left_attack2 = pygame.transform.flip(self.right_attack2,True,False)
        self.left_attack3 = pygame.transform.flip(self.right_attack3,True,False)
        self.left_attack4 = pygame.transform.flip(self.right_attack4,True,False)
        self.left_attack5 = pygame.transform.flip(self.right_attack5,True,False)

        #Death spritesheet
        self.right_dead_spritesheet = pygame.image.load(#loading spritesheet
            'Programming Project/Assets/CharacterAssets/Enemy/Vampire/Converted_Vampire/Dead.png')
        self.right_dead1 = self.right_dead_spritesheet.subsurface(pygame.Rect(33,57,65,71))
        self.right_dead2 = self.right_dead_spritesheet.subsurface(pygame.Rect(161,57,65,71))
        self.right_dead3 = self.right_dead_spritesheet.subsurface(pygame.Rect(283,57,71,71))
        self.right_dead4 = self.right_dead_spritesheet.subsurface(pygame.Rect(405,57,77,71))
        self.right_dead5 = self.right_dead_spritesheet.subsurface(pygame.Rect(533,57,77,71))
        self.right_dead6 = self.right_dead_spritesheet.subsurface(pygame.Rect(661,57,79,71))
        self.right_dead7 = self.right_dead_spritesheet.subsurface(pygame.Rect(789,57,51,71))
        self.right_dead8 = self.right_dead_spritesheet.subsurface(pygame.Rect(917,123,52,5))

        self.left_dead1 = pygame.transform.flip(self.right_dead1,True,False)
        self.left_dead2 = pygame.transform.flip(self.right_dead2,True,False)
        self.left_dead3 = pygame.transform.flip(self.right_dead3,True,False)
        self.left_dead4 = pygame.transform.flip(self.right_dead4,True,False)
        self.left_dead5 = pygame.transform.flip(self.right_dead5,True,False)
        self.left_dead6 = pygame.transform.flip(self.right_dead6,True,False)
        self.left_dead7 = pygame.transform.flip(self.right_dead7,True,False)
        self.left_dead8 = pygame.transform.flip(self.right_dead8,True,False)

        self.animations ={#animation dictionary
			'left_walk':[self.left_walk1,self.left_walk2,self.left_walk3,self.left_walk4,self.left_walk5,
                self.left_walk6,self.left_walk7,self.left_walk8],
			'right_walk':[self.right_walk1,self.right_walk2,self.right_walk3,self.right_walk4,self.right_walk5, 
                self.right_walk6, self.right_walk7,self.right_walk8],
			'left_idle':[self.left_idle1,self.left_idle2,self.left_idle3,self.left_idle4,
                self.left_idle5],
			'right_idle':[self.right_idle1,self.right_idle2,self.right_idle3,self.right_idle4,
                self.right_idle5],
		    'left_attack':[self.left_attack1,self.left_attack2,self.left_attack3,self.left_attack4,self.left_attack5],
			'right_attack':[self.right_attack1,self.right_attack2,self.right_attack3,self.right_attack4,self.right_attack5],
            'right_dead':[self.right_dead1,self.right_dead2,self.right_dead3,self.right_dead4,self.right_dead5,
                self.right_dead6,self.right_dead7,self.right_dead8],
            'left_dead':[self.left_dead1,self.left_dead2,self.left_dead3,self.left_dead4,self.left_dead5,self.left_dead6,
                self.left_dead7,self.left_dead8]}
    
    def check_boss_death(self):
        if self.health <=0:
            return True
        
    def boss_death(self):
        if self.check_death():
            self.end = True
            self.screen = pygame.display.set_mode((WIDTH, HEIGHT))
            DEATH_TEXT1 = pygame.font.Font("Programming Project/Assets/BackgroundAssets/Font/font.ttf", 20).render(
                "You have won.", 1, BLACK)
            DEATH_TEXT2 = pygame.font.Font("Programming Project/Assets/BackgroundAssets/Font/font.ttf", 20).render(
				"Congrats", 1, BLACK)
			
            self.screen.blit(DEATH_TEXT1, (WIDTH / 2 - DEATH_TEXT1.get_width() / 2, HEIGHT / 3))#displays text onscreen
            self.screen.blit(DEATH_TEXT2, (WIDTH / 2 - DEATH_TEXT2.get_width() / 2, HEIGHT / 2))
            pygame.display.update()
            pygame.time.delay(3000) # wait for 3 seconds