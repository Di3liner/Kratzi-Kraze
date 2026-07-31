import pygame
import math
import random

#Colors
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
RED = (255, 0, 0)
GREEN = (0, 255, 0)
CLEAR = pygame.Color(0, 0, 0, 0)
CRIMSON = (124, 41, 42)

#IMAGES
Giant = "C:\\Users\\shane\Documents\\VS CODE PROJECTS\\Kratzi Kraze\\Kratzi Giant.png"
shot = "C:\\Users\\shane\\Documents\\VS CODE PROJECTS\\Kratzi Kraze\\Meteor.png"
Ghost = "C:\\Users\\shane\\Documents\\VS CODE PROJECTS\\Kratzi Kraze\\Enemy.png"
FlameRune = "C:\\Users\\shane\\Documents\\VS CODE PROJECTS\\Kratzi Kraze\\FlameRune.png"
meteor = "C:\\Users\\shane\\Documents\\VS CODE PROJECTS\\Kratzi Kraze\\Meteor.png"
pineapple = "C:\\Users\\shane\\Documents\\VS CODE PROJECTS\\Kratzi Kraze\\Pineapple.jpg"
waterfall = "C:\\Users\\shane\\Documents\\VS CODE PROJECTS\\Kratzi Kraze\\Backgrounds\\stolen background.gif"
skull = "C:\\Users\\shane\\Documents\\VS CODE PROJECTS\\Kratzi Kraze\\skull.png"

pygame.init()
#Screen setup
WIDTH, HEIGHT = (1280, 720)
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Kratzi Kraze 1st Level")
clock = pygame.time.Clock()
dt = clock.tick(60) / 1000

global BG 
background = pygame.image.load(waterfall)
BG = pygame.transform.scale(background, (WIDTH, HEIGHT))

speech = pygame.rect.Rect(0, HEIGHT * 0.8, WIDTH, HEIGHT * 0.2)
text = pygame.font.Font(None, 30)

#Entity Management
global spriteList 
spriteList = []
friendly_proj = []

def spawn(entity, quantity, image, type): #Spawn wil be a function used by multiple different kinds of entities, 
    SPAWN = True                            #as long as we are using this for so many of them it is necessary 
    while SPAWN:                            #that we create a consistent system of inputs for each type of entity
        container = []
        collide = []
        offScreen = []
        for i in range(0, quantity):
            x_pos = WIDTH * (1 / random.randint(1,10))
            y_pos = HEIGHT * (1 / random.randint(1,10))
            container.append(entity(x_pos, y_pos, image, type)) #The most basic inputs would be position, image, container it goes into and desired image.
            print(f'container: {container}')  
        container = spriteList[:]    
        check = True
        while check:     
            for sprite in container:
                if sprite.rect.colliderect(pc.rect):
                    collide.append(sprite)
                if sprite.topleft.x <= 0 or sprite.topleft.y <= 0:
                    offScreen.append(sprite)
                if sprite.topright.x >= WIDTH or sprite.bottomright.y >= HEIGHT:
                    offScreen.append(sprite)
            if len(collide) == 0 and len(offScreen) == 0:
                SPAWN = False
                check = False
                container = spriteList[:]
                return container
            else:
                for sprite in collide:
                    sprite.pos = (WIDTH * (1 / random.randint(1,10)), HEIGHT * ( 1 / random.randint(1,10)))
                    collide.remove(sprite)
                    offScreen.remove(sprite)
                for sprite in offScreen:
                    sprite.pos = (WIDTH * (1 / random.randint(1,10)), HEIGHT * (1 / random.randint(1,10)))
                    collide.remove(sprite)
                    offScreen.remove(sprite)
                collide = []
                offScreen = []
            #if (collide == 0) and (len(container) != 0):
            #    SPAWN = False
            #    check = False
            #    container = spriteList[:]
            #    return container

def collide():
    collide = []
    for i in spriteList:
        if i.rect.colliderect():
            collide.append(i)
    for i in collide:
        i.collide()

class projectile(pygame.sprite.Sprite):
    def __init__(self, speed, image, friendly, tracking, damage):
        pygame.sprite.Sprite.__init__(self)
        self.speed = speed
        self.image = pygame.image.load(image)
        self.friendly = bool(friendly)
        self.tracking = bool(tracking)
        self.damage = damage
        if self.tracking: #Target setting, might work off of going through sprites and just finding the closest
            self.targettarget = None
            target_distance = 100000000000
            for i in spriteList:
                i.distance = abs(math.sqrt(((self.x - i.x) ** 2 ) + ((i.y - self.y) ** 2)))
                if i.distance <= target_distance():
                    self.target = i
   
    def tracking(self):
        pass
        #target_Vector = pygame.Vector2(self.target.x, self.target.y)
        #self.

    def collide(self):
        if pc.colliderect(self.rect) and self.friendly != True:
            pc.hp -= 10
            spriteList.remove(self)

class player(pygame.sprite.Sprite):         #Player works sepreateely from all spawn functions
    def __init__(self):
        pygame.sprite.Sprite.__init__(self)
        self.width = 50
        self.height = 50
        self.pos = pygame.Vector2(50, (HEIGHT // 2) - (self.height // 2))
        self.speed = 50
        self.image = pygame.image.load(Giant)
        self.rect = self.image.get_rect()
        self.hp = 100
        self.damage = 10
        self.projectile_speed = 80
        self.proj_damage = 20
        self.living = True
        self.type = player

    def controls(self):
        keys = pygame.key.get_pressed()
        if keys[pygame.K_UP]:
            self.pos.y -= self.speed * dt
        if keys[pygame.K_DOWN]:
            self.pos.y += self.speed * dt
        if keys[pygame.K_LEFT]:
            self.pos.x -= self.speed * dt
        if keys[pygame.K_RIGHT]:
            self.pos.x += self.speed * dt
        if keys[pygame.K_SPACE]:
            num_projectiles = len(friendly_proj)
            if num_projectiles != 0:
                orb = projectile(self.projectile_speed, self.shot, True, True, self.proj_damage)
                friendly_proj.append(orb)

    def update(self):
        self.controls()
        self.rect.topleft = self.pos
        screen.blit(BG, (0, 0))
        pygame.draw.rect(screen, GREEN, self.rect)
        screen.blit(self.image, self.pos)
        text.render(str(self.hp), True, (255, 0, 0), None)

        if self.hp <= 0:
            screen.blit(BLACK, (0,0))
            self.living = False

class Enemy(pygame.sprite.Sprite):
    def __init__(self, x, y, image, type):
        pygame.sprite.Sprite.__init__(self)
        self.pos = pygame.Vector2(x, y)
        self.image = image
        self.rect = self.image.get_rect()
        self.rect.center = self.pos
        self.speed = 60
        self.hp = 100
        #self.plane = pygame.surface([50,50])
        self.type = type
        self.topright = pygame.Vector2(self.rect.topright)
        self.topleft = pygame.Vector2(self.rect.topleft)
        self.bottomleft = pygame.Vector2(self.rect.bottomleft)
        self.bottomright = pygame.Vector2(self.rect.bottomright)
        spriteList.append(self)

    def update(self):
        if self.rect.colliderect(pc.rect):
            self.color = RED
            pc.hp -= 10
            self.hp -= pc.damage

        self.pos.move_towards_ip(pc.pos, self.speed)

class Friendly(pygame.sprite.Sprite):
    def __init__(self, x, y, picture, type):
        pygame.sprite.Sprite.__init__(self)
        self.width = 50
        self.height = 50
        self.color = GREEN
        self.pos = pygame.Vector2(x, y)
        self.image = picture
        self.image = pygame.transform.scale(self.image, (int(self.image.get_height()) * .25, int(self.image.get_width()) * .25))
        self.rect = self.image.get_rect() #pygame.Rect(self.x, self.y, self.width, self.height)
        self.rect.topleft = self.pos
        self.topright = pygame.Vector2(self.rect.topright)
        self.topleft = pygame.Vector2(self.rect.topleft)
        self.bottomleft = pygame.Vector2(self.rect.bottomleft)
        self.bottomright = pygame.Vector2(self.rect.bottomright)
        self.plane = pygame.Surface([50,50])
        self.type = type
        spriteList.append(self)

    def draw(self, surface):
        pygame.draw.rect(surface, self.color, self.rect)
        surface.blit(self.image, self.pos)
        #self.collision()
    
    def update(self):
        #self.collision()
        self.draw(screen)

class stage():
    deathscreen_skull = pygame.image.load(skull)
    deathscreen_BG = (16, 20, 31)
    def __init__(self):
        self.image = pygame.image.load(waterfall) 
        self.rect = self.image.get_rect()
        self.RUNNING = True

    def Stage1(self, background, player, spriteList):
        RUNESlist = spawn(Friendly, random.randint(1, 5), pygame.image.load(FlameRune), "rune")
        RUNES_collected = 0

        print("spawned flame runes")
        print(f"length of spriteList: {len(spriteList)}")
        print(f"Length of RUNESlist: {len(RUNESlist)}")
        while self.RUNNING == True:
            print("Entered main loop")
            for event in pygame.event.get():        #Necessary quit condition
                if event.type == pygame.QUIT:
                    self.RUNNING = False

            pc.update()
            for i in spriteList:
                i.update()
                if pc.rect.colliderect(i.rect):
                    if i.type == "rune":
                        spriteList.remove(i)
                        RUNESlist.remove(i)
                        RUNES_collected += 1
                        i.color = RED    

            runeCount = text.render(str(RUNES_collected), True, WHITE)      #num of runes collected
            screen.blit(runeCount, (WIDTH - 50, 50))

            for rune in RUNESlist:                                         #draw all RUNESlistlist, ceck how many are left
                rune.draw(screen)                                           
            if len(RUNESlist) == 0:
                self.RUNNING = False

            if player.hp <= 0:
                player.living = False
                while player.living == False:
                    self.deathscreen()

            pygame.display.flip()
        
    def Stage2(self, background, player, container):
        EnemiesList = spawn(Enemy, random.randint(1, 4), pygame.image.load(Ghost), pc)
        global spriteList

        self.RUNNING = True

        while self.RUNNING:
            for event in pygame.event.get():        #Necessary quit condition
                if event.type == pygame.QUIT:
                    self.RUNNING = False
            
            pc.update()
            for i in container:
                i.update()
            if len(EnemiesList) == 0:
                self.RUNNING = False

            pygame.display.flip()

#pit = {player(), Friendly(), Enemy(), projectile()}
pc = player()
print("starting game...")
Game = stage()
print("Starting stage 1...")
Game.Stage1(BG, pc, spriteList)  
spriteList = [] 
#print("Starting stage 2")
#Game.Stage2(BG, pc, spriteList)
print("End")
#spriteList = []

pygame.quit()