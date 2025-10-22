import pygame#import pygame library
from Settings import *#import everything from Settings
from Character import Character#import Character class from Character module

class Player(Character):#player class containing animations,input, status, cooldowns
	def __init__(self,position,groups,obstacle_sprites):#initialise player object
		super().__init__(groups)
		self.image = pygame.image.load(#load player image
			'Programming Project/Assets/CharacterAssets/Player/Woodcutter/Woodcutter.png').convert_alpha()
		self.rect = self.image.get_rect(topleft = position)#set the position of the player object
		self.hitbox = self.rect.inflate(0,-10)#set the hitbox for the player object
		self.import_player_assets()#graphics set up for the player object
		self.sprite_type = 'player'
		#handling player actions
		self.status = 'right'#sets original status
		self.attacking = False#variable to store whether player is currently attacking
		self.attack_cooldown = 500#cooldown for player to attack
		self.attack_time = None # duration of attack
		self.obstacle_sprites = obstacle_sprites#initialises and allows player to interact with obstacles
		self.attack_sprites = pygame.sprite.Group()#attack_sprites group
		#stats of player
		self.stats = {'health': 100, 'attack': 50, 'speed': 2}
		self.upgrade_cost = {'health': 100, 'attack': 100, 'speed': 100}
		self.add_value ={'health': 10, 'attack': 10, 'speed': 1}
		self.max_stats = {'health': 200, 'attack': 200, 'speed': 15}
		self.health = self.stats['health']
		self.exp = 0
		self.attack = self.stats['attack']
		self.speed = self.stats['speed']
		self.enemy_defeated = 0
		#timer for damage and heals
		self.vulnerable = True#when True, player can be attacked
		self.hurt_time = 0#last time player got hurt
		self.invulnerability_duration = 1500#player cannot take damage for a limited time
		self.no_damage_time = 3000#1000 ticks before player heals by itself
		self.heal = self.stats['health'] * 0.1#heal by a value of 1
		self.last_heal_time = 0 #last time player healed
		self.end = False
		
	def import_player_assets(self):#method for importing player animations
		#Walking spritesheet with an image stored in a variable
		self.right_walk_spritesheet = pygame.image.load(
			'Programming Project/Assets/CharacterAssets/Player/Woodcutter/Woodcutter_walk.png')
		self.right_walk1 = self.right_walk_spritesheet.subsurface(pygame.Rect(7,16,17,32))
		self.right_walk2 = self.right_walk_spritesheet.subsurface(pygame.Rect(56,15,15,33))
		self.right_walk3 = self.right_walk_spritesheet.subsurface(pygame.Rect(107,14,14,34))
		self.right_walk4 = self.right_walk_spritesheet.subsurface(pygame.Rect(145,16,26,32))
		self.right_walk5 = self.right_walk_spritesheet.subsurface(pygame.Rect(200,15,16,33))
		self.right_walk6 = self.right_walk_spritesheet.subsurface(pygame.Rect(251,14,13,34))
		#Flip walking sprites for facing left
		self.left_walk1 = pygame.transform.flip(self.right_walk1,True,False)
		self.left_walk2 = pygame.transform.flip(self.right_walk2,True,False)
		self.left_walk3 = pygame.transform.flip(self.right_walk3,True,False)
		self.left_walk4 = pygame.transform.flip(self.right_walk4,True,False)
		self.left_walk5 = pygame.transform.flip(self.right_walk5,True,False)
		self.left_walk6 = pygame.transform.flip(self.right_walk6,True,False)
		##Idle spritesheet with an image stored in a variable
		self.right_idle_spritesheet = pygame.image.load(
			'Programming Project/Assets/CharacterAssets/Player/Woodcutter/Woodcutter_idle.png')
		self.right_idle1 = self.right_idle_spritesheet.subsurface(pygame.Rect(1,16,26,32))
		self.right_idle2 = self.right_idle_spritesheet.subsurface(pygame.Rect(49,16,26,32))
		self.right_idle3 = self.right_idle_spritesheet.subsurface(pygame.Rect(96,16,26,32))
		self.right_idle4 = self.right_idle_spritesheet.subsurface(pygame.Rect(144,16,26,32))
		#Flip idle sprites for facing left
		self.left_idle1 = pygame.transform.flip(self.right_idle1,True,False)
		self.left_idle2 = pygame.transform.flip(self.right_idle2,True,False)
		self.left_idle3 = pygame.transform.flip(self.right_idle3,True,False)
		self.left_idle4 = pygame.transform.flip(self.right_idle4,True,False)

		#Attack spritesheet with an image stored in a variable
		self.right_attack_spritesheet = pygame.image.load(
			'Programming Project/Assets/CharacterAssets/Player/Woodcutter/Woodcutter_attack1.png')
		self.right_attack1 = self.right_attack_spritesheet.subsurface(pygame.Rect(1,16,26,32))
		self.right_attack2 = self.right_attack_spritesheet.subsurface(pygame.Rect(49,15,26,33))
		self.right_attack3 = self.right_attack_spritesheet.subsurface(pygame.Rect(99,10,22,38))
		self.right_attack4 = self.right_attack_spritesheet.subsurface(pygame.Rect(151,12,32,36))
		self.right_attack5 = self.right_attack_spritesheet.subsurface(pygame.Rect(199,20,38,28))
		self.right_attack6 = self.right_attack_spritesheet.subsurface(pygame.Rect(247,18,24,30))
		#Flip attack sprites for facing left
		self.left_attack1 = pygame.transform.flip(self.right_attack1,True,False)
		self.left_attack2 = pygame.transform.flip(self.right_attack2,True,False)
		self.left_attack3 = pygame.transform.flip(self.right_attack3,True,False)
		self.left_attack4 = pygame.transform.flip(self.right_attack4,True,False)
		self.left_attack5 = pygame.transform.flip(self.right_attack5,True,False)
		self.left_attack6 = pygame.transform.flip(self.right_attack6,True,False)

		self.animations ={#dictionary to store animations for different statuses
			'left':[self.left_walk1,self.left_walk2,self.left_walk3,self.left_walk4
			    ,self.left_walk5, self.left_walk6 ],
			'right':[self.right_walk1,self.right_walk2,self.right_walk3,self.right_walk4
			    ,self.right_walk5, self.right_walk6],
			'left_idle':[self.left_idle1,self.left_idle2,self.left_idle3,self.left_idle4],
			'right_idle':[self.right_idle1,self.right_idle2,self.right_idle3,self.right_idle4],
		    'left_attack':[self.left_attack1,self.left_attack2,self.left_attack3,self.left_attack4
			    ,self.left_attack5, self.left_attack6],
			'right_attack':[self.right_attack1,self.right_attack2,self.right_attack3,self.right_attack4
			    ,self.right_attack5, self.right_attack6]}

	def input(self):#get input from the user and respond accordingly
		if not self.attacking:#only works when the player is not attacking
			keys = pygame.key.get_pressed()#stores key pressed in key variable
			if keys[pygame.K_w]:#checks if w key is pressed
				self.direction.y = -1#change direction so the player moves downwards
				self.status = self.status.replace('_idle','')#when player is moving, remove idle from status
			elif keys[pygame.K_s]:#checks if s key is pressed
				self.direction.y = 1#change direction so the player moves upwards
				self.status = self.status.replace('_idle','')#when player is moving, remove idle from status
			else:
				self.direction.y = 0#player isn't moving up or down

			if keys[pygame.K_d]:#checks if w key is pressed
				self.direction.x = 1#change direction so the player moves right
				self.status = 'right'#change status to right
			elif keys[pygame.K_a]:#checks if a key is pressed
				self.direction.x = -1#change direction so the player moves left
				self.status = 'left'#change status to left
			else:
				self.direction.x = 0#player isn't moving left or right
			#attack input
			if keys[pygame.K_SPACE]:#checks if space bar is pressed
				self.attacking = True#sets attacking to True since player is currently attacking
				self.attack_time = pygame.time.get_ticks()#record the current time as the attack time

	def get_status(self):
		#idle status
		if self.direction.x == 0 and self.direction.y == 0:#checks if the player is not moving
			if not 'idle' in self.status and not 'attack' in self.status:#checks if status contains idle and attack
				self.status = self.status + '_idle'#if not add_idle
		if self.attacking:#checks if the player is attacking
			self.direction.x = 0#player can't move horizontally
			self.direction.y = 0#player can't move vertically
			if not 'attack' in self.status:#checks if status contains attack
				if 'idle' in self.status:#if attack isn't in status, checks if status contains idle
					#overwrite idle
					self.status = self.status.replace('_idle','_attack')#replace idle in status with attack
				else:
					self.status = self.status + '_attack'#adds attack to status if idle isn't in status
		if self.attacking == False:#checks if player is not attacking
			if 'attack' in self.status:#checks if attack is still in status
				self.status = self.status.replace('_attack','_idle')#replaces attack with idle
	
	def cooldowns(self):#all cooldowns - timer
		current_time = pygame.time.get_ticks()#continously measures the time
		if self.attacking:#checks if attacking is True
			if current_time - self.attack_time >= self.attack_cooldown:#if the time taken to attack
				#has not reached cooldown time
				self.attacking = False#attack will not go ahead

		if not self.vulnerable:#checks if player is invulnerable
			if current_time - self.hurt_time >= self.invulnerability_duration:#calculate time since 
				#player was last hurt and checks if it is longer than the invulnerability duration
				self.vulnerable = True#sets the value back to True

	def animate(self):#method for animations
		animation = self.animations[self.status]#gets the animation for the current status
		#loop over frame index
		self.frame_index += self.animation_speed#increment the frame index based on animation speed
		if self.frame_index >= len(animation):#if frame index exceeds animation length
			self.frame_index = 0#reset the frame index to 0
		#set the image
		self.image = animation[int(self.frame_index)]#set the image to the current frame in the animation
		self.rect = self.image.get_rect(center = self.hitbox.center)#set the rect to be on the centre of the hitbox
		#flicker
		if not self.vulnerable:#checks if player is invulnerable
			alpha = self.wave_value()#Call the wave_value() method from Character module 
			#to get an alpha value between 0 and 255
			self.image.set_alpha(alpha)#sets the transparency value to alpha
		else:
			self.image.set_alpha(255)#sets the image to be fully opaque

	def get_value_by_index(self,index):#takes in index
		return list(self.stats.values())[index]#returns corresponding stat value

	def get_cost_by_index(self,index):#takes in index
		return list(self.upgrade_cost.values())[index]#returns corresponding stat upgrade cost
	
	def get_add_value_by_index(self,index):
		return list(self.add_value.values())[index]
	
	def heal_player(self):
		self.heal = self.stats['health'] * 0.1
		#print('Self:',self.stats['health'],'hea:',self.health,'heal:', self.heal)
		current_time = pygame.time.get_ticks()
		if self.vulnerable:
			if self.health < self.stats['health']:
				if current_time - self.last_heal_time >= self.no_damage_time and \
					current_time - self.hurt_time >= self.no_damage_time:
					self.health = min(self.health + self.heal,self.stats['health'])
					self.last_heal_time = current_time

	def get_damage(self):#returns the value of the 'attack' key from the stats dictionary
		return self.stats['attack']
	
	def check_death(self):
		if self.health <=0:
			return True
	
	def death(self):
		if self.check_death():
			self.end = True
			self.screen = pygame.display.set_mode((WIDTH, HEIGHT))
			DEATH_TEXT1 = pygame.font.Font("Programming Project/Assets/BackgroundAssets/Font/font.ttf", 20).render(
                "You have died.", 1, WHITE)
			DEATH_TEXT2 = pygame.font.Font("Programming Project/Assets/BackgroundAssets/Font/font.ttf", 20).render(
				"Game Over", 1, WHITE)
			
			self.screen.blit(DEATH_TEXT1, (WIDTH / 2 - DEATH_TEXT1.get_width() / 2, HEIGHT / 3))#displays text onscreen
			self.screen.blit(DEATH_TEXT2, (WIDTH / 2 - DEATH_TEXT2.get_width() / 2, HEIGHT / 2))
			pygame.display.update()
			pygame.time.delay(3000) # wait for 3 seconds

	def update(self):
		self.input()#process input from user
		self.cooldowns()#decrease the attack and movement cooldowns for the player
		self.get_status()#determine the current status of the player - moving, attacking or idle
		self.animate()#set the image of the player based on status
		self.move(self.stats['speed'])#moves the player based on the player's speed
		self.heal_player()
		self.death()