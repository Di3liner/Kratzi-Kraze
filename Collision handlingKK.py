import pygame
# pygame setup
pygame.init()
screen = pygame.display.set_mode((1280, 720))
clock = pygame.time.Clock()

dt = 0
player_pos = pygame.Vector2(screen.get_width() / 2, screen.get_height() / 2)
BG = pygame.image.load("ksb.jpg")
speech = pygame.rect.Rect((0, screen.get_height() * .8),(screen.get_width(), screen.get_height() * .2))

class player(pygame.sprite.Sprite):
    #SPRITESET
    Giant = "C:\\Users\\shane\Documents\\VS CODE PROJECTS\\Kratzi Kraze\\Kratzi Giant.png"
    def __init__(self):
        self.player_pos = pygame.Vector2(screen.get_width() / 2, screen.get_height() / 2)
        pygame.sprite.Sprite.__init__(self)
        self.plane = pygame.Surface((50,50))
        self.image = pygame.image.load(self.Giant)
        self.rect = self.image.get_rect()
        self.rect.center = (self.player_pos)

    def collision(self):
        if pygame.sprite.spritecollide(self, NPC_sprites, False):
            pygame.draw.rect(screen, "white", speech)
            print("Collided")  

    def movement(self, surface):
        if keys[pygame.K_w]:
            self.player_pos.y -= 300 * dt
        if keys[pygame.K_s]:
            self.player_pos.y += 300 * dt
        if keys[pygame.K_a]:
            self.player_pos.x -= 300 * dt
        if keys[pygame.K_d]:
            self.player_pos.x += 300 * dt   
        surface.blit(self.image, self.player_pos)
        self.collision()

class NPC(pygame.sprite.Sprite):
    meteor = "C:\\Users\\shane\\Documents\\VS CODE PROJECTS\\Kratzi Kraze\\Meteor.png"
    def __init__(self):
        self.pos = pygame.Vector2(screen.get_width() / 4, screen.get_height() / 4)
        pygame.sprite.Sprite.__init__(self)
        self.plane = pygame.Surface((50,50))
        self.image = pygame.image.load(self.meteor)
        self.rect = self.image.get_rect()
        self.rect.center = (self.pos)

    def draw(self, surface):
        surface.blit(self.image, self.pos)

def draw():
    # fill the screen with a color to wipe away anything from last frame
        screen.blit(BG, (0,0))

        #pygame.draw.circle(screen, "red", Magus.player_pos, 40)
        global keys
        global dt
        keys = pygame.key.get_pressed()
        dt = clock.tick(60) / 1000
        Magus.movement(screen)
        NPC_sprites.update()
        NPC_sprites.draw(screen)
        # flip() the display to put your work on screen
        pygame.display.flip()

def main():
    global Magus #So many global statements, maybe we can move it outside loops???
    Magus = player() #Initialize outside while loop so it doesn't reset the center

    global NPC_sprites
    global Player
    NPC_sprites = pygame.sprite.Group()
    Player = pygame.sprite.Group(Magus) #SHOULD insert Magus into the group on start
    
    global meteor
    meteor = NPC()
    NPC_sprites.add(meteor)

    running = True
    while running:
    # poll for events
    # pygame.QUIT event means the user clicked X to close your window
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
        draw()

    
main()
pygame.quit()