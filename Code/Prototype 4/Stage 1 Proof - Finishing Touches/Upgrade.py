import pygame#import pygame library
from Settings import *#import everything from Settings

class upgrade:#upgrade class
    def __init__ (self,player):#initialise and set initial values
        self.display_surface = pygame.display.get_surface()
        self.player = player
        self.attribute_number = len(player.stats)
        self.attribute_names = list(player.stats.keys())
        self.max_values = list(player.max_stats.values())
        self.font = pygame.font.Font(FONT, UI_FONT_SIZE)
        
        #defining item dimensions and creation of items
        self.height = self.display_surface.get_size()[1]* 0.7
        self.width = self.display_surface.get_size()[0] // 6
        self.create_items()#call method create_items

        #selection system
        self.selection_index = 0
        self.selection_time = 0
        self.can_move = True

    def input(self):#input required to move through selections
        keys = pygame.key.get_pressed()
        if self.can_move:
            if keys[pygame.K_RIGHT] and self.selection_index < self.attribute_number - 1:
                self.selection_index +=1
                self.can_move = False
                self.selection_time = pygame.time.get_ticks()

            elif keys[pygame.K_LEFT] and self.selection_index >= 1:
                self.selection_index -=1
                self.can_move = False
                self.selection_time = pygame.time.get_ticks()

            if keys[pygame.K_SPACE]:#triggers upgrade menu when space bar is pressed
                self.can_move = False
                self.selection_time = pygame.time.get_ticks()
                self.item_list[self.selection_index].trigger(self.player)

    def selection_cooldown(self):#cooldown between each selection
        if not self.can_move:
            current_time = pygame.time.get_ticks()
            if current_time - self.selection_time >= 200:
                self.can_move = True

    def create_items(self):#create items for menu
        self.item_list = []
        for item,index in enumerate(range(self.attribute_number)):
            #defining horizontal position
            full_width = self.display_surface.get_size()[0]
            increment = full_width // self.attribute_number
            left =(item * increment) + (increment - self.width) // 2

            #defining vertical position
            top = self.display_surface.get_size()[1] * 0.1

            #create item objects
            item = Item(self.player,left,top,self.width,self.height,index,self.font)
            self.item_list.append(item)

    def display(self):#used to show menu items
        self.input()
        self.selection_cooldown()
        for index, item in enumerate(self.item_list):
            #get attribute names and values for player
            name = self.attribute_names[index].upper()
            value = self.player.get_value_by_index(index)
            max_value = self.max_values[index]
            add_value = self.player.get_add_value_by_index(index)
            cost = self.player.get_cost_by_index(index)
            item.display(self.display_surface,self.selection_index,name,value,max_value,cost,add_value)#display item

class Item:
    def __init__(self,player,l,t,w,h,index,font):#initialise item class and set initial values
        self.player = player
        self.rect = pygame.Rect(l,t,w,h)
        self.index = index
        self.font = font

    def display_names(self,surface,name,cost,selected,add_value):#display names of items
        upgrade_attribute = list(self.player.stats.keys())[self.index]#gets upgradeable attributes
        #colour = TEXT_COLOUR_SELECTED if selected else TEXT_COLOUR
        colour = RED if selected else GREEN#set colour based on selection
        #title text
        title_surf = self.font.render(name,False,colour)
        title_rect = title_surf.get_rect(midtop = self.rect.midtop + pygame.math.Vector2(0,20))

        #cost text
        cost_surf = self.font.render(f'Next upgrade cost:{int(cost)}',False,colour)
        cost_rect = cost_surf.get_rect(midbottom = self.rect.midbottom - pygame.math.Vector2(0,-20))

        #draw corresponding stats info
        current_stats_surf = self.font.render(f'Current:{self.player.stats[upgrade_attribute]}',False,colour)
        current_stats_rect = current_stats_surf.get_rect(midbottom = self.rect.midbottom + pygame.math.Vector2(0,60))

        new_value_surf = self.font.render(f'New Value:{int(self.player.stats[upgrade_attribute] + add_value)}',False,colour) \
            if self.player.stats[upgrade_attribute] + add_value <= self.player.max_stats[upgrade_attribute] \
                else self.font.render('Max',False,colour)
        new_value_rect = new_value_surf.get_rect(midbottom = self.rect.midbottom + pygame.math.Vector2(0,80))
        
        #draw everything
        surface.blit(title_surf,title_rect)
        surface.blit(cost_surf,cost_rect)
        surface.blit(current_stats_surf,current_stats_rect)
        surface.blit(new_value_surf,new_value_rect)

    def display_bar(self,surface,value,max_value,selected):#display upgrade bar
        #drawing setup
        top = self.rect.midtop + pygame.math.Vector2(0,60)
        bottom = self.rect.midbottom - pygame.math.Vector2(0,60)
        colour = BAR_COLOUR_SELECTED if selected else BAR_COLOUR#set colour based on selection
        #bar setup
        full_height = bottom[1] - top[1]
        relative_number = (value/max_value) * full_height
        value_rect = pygame.Rect(top[0] - 15 ,bottom[1] - relative_number,30,10)
        pygame.draw.rect(surface,colour,value_rect)
        #draw elements
        pygame.draw.line(surface,colour,top,bottom,5)

    def trigger(self,player):#apply upgrade to player's stats
        upgrade_attribute = list(player.stats.keys())[self.index]#get attribute to be upgraded
        if player.exp >= player.upgrade_cost[upgrade_attribute] and player.stats[upgrade_attribute] < player.max_stats[upgrade_attribute]:
            #checks if player has enough experience and stat is not already at maximum
            if upgrade_attribute == 'attack':#upgrade attack
                player.exp -= player.upgrade_cost[upgrade_attribute]
                player.stats[upgrade_attribute] += 10
                player.upgrade_cost[upgrade_attribute] += 50
            elif upgrade_attribute == 'speed':#upgrade speed
                player.exp -= player.upgrade_cost[upgrade_attribute]
                player.stats[upgrade_attribute] += 1
                player.upgrade_cost[upgrade_attribute] += 50
            elif upgrade_attribute == 'health':#upgrade health
                player.exp -= player.upgrade_cost[upgrade_attribute]
                player.stats[upgrade_attribute] += 10
                player.upgrade_cost[upgrade_attribute] += 50
        if player.stats[upgrade_attribute] > player.max_stats[upgrade_attribute]:#if upgraded stat exceeds max limit,
            #set it back to the max limit
            player.stats[upgrade_attribute] = player.max_stats[upgrade_attribute]

    def display(self,surface,selection_num,name,value,max_value,cost,add_value):#displays item on UI
        if self.index == selection_num:#if this item is selected, draw selected background colour and border
            pygame.draw.rect(surface,UPGRADE_BG_COLOUR_SELECTED,self.rect)#,2)
            pygame.draw.rect(surface,UI_BORDER_COLOUR,self.rect,4)#,2)
        else:#otherwise,draw regular bg colour
            pygame.draw.rect(surface,UI_BG_COLOUR,self.rect)#,2)
            pygame.draw.rect(surface,UI_BORDER_COLOUR,self.rect,4)#,2)
        self.display_names(surface,name,cost,self.index == selection_num,add_value)#call the display_names method to display info of stats
        self.display_bar(surface,value,max_value,self.index == selection_num)#call the display_bar method to display
        #the current value of the corresponding stat as a bar