import pygame,sys#import pygame and sys libraries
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
		self.status = 'right'#sets original status
		self.speed  = 5#sets speed equal to 5
		self.attacking = False#variable to store whether player is currently attacking
		self.attack_cooldown = 500#cooldown for player to attack
		self.attack_time = None # duration of attack
		self.obstacle_sprites = obstacle_sprites#initialises and allows player to interact with obstacles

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
				self.direction.y = 0

			if keys[pygame.K_d]:#checks if w key is pressed
				self.direction.x = 1#change direction so the player moves right
				self.status = 'right'#change status to right
			elif keys[pygame.K_a]:#checks if a key is pressed
				self.direction.x = -1#change direction so the player moves left
				self.status = 'left'#change status to left
			else:
				self.direction.x = 0
			if keys[pygame.K_ESCAPE]:#checks if player wants to quit using escape key
				pygame.quit()
				sys.exit()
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

	def animate(self):#method for animations
		animation = self.animations[self.status]#gets the animation for the current status
		#loop over frame index
		self.frame_index += self.animation_speed#increment the frame index based on animation speed
		if self.frame_index >= len(animation):#if frame index exceeds animation length
			self.frame_index = 0#reset the frame index to 0
		#set the image
		self.image = animation[int(self.frame_index)]#set the image to the current frame in the animation
		self.rect = self.image.get_rect(center = self.hitbox.center)#set the rect to be on the centre of the hitbox

	def update(self):
		self.input()#process input from user
		self.cooldowns()#handles the attack and movement cooldowns for the player
		self.get_status()#determine the current status of the player - moving, attacking or idle
		self.animate()#updates the player image based on its current state
		self.move(self.speed)#moves the player based on the player's speed