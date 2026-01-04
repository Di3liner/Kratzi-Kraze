import pygame
ksb = "C:\\Users\\shane\\Documents\\ksb.jpg"
#Initialize pygame
pygame.init()
global BG
BG = pygame.image.load(ksb)
# Screen dimensions
WIDTH, HEIGHT = (1280, 720)
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Pygame Collision Example")
clock = pygame.time.Clock()
# Colors
WHITE = (255, 255, 255)
RED = (255, 0, 0)
GREEN = (0, 255, 0)
CLEAR = pygame.Color(0, 0, 0, 0)

dt = clock.tick(60) / 1000

speech = pygame.rect.Rect(0, HEIGHT * 0.8, WIDTH, HEIGHT * 0.2)


class player(pygame.sprite.Sprite):
    Giant = "C:\\Users\\shane\Documents\\VS CODE PROJECTS\\Kratzi Kraze\\Kratzi Giant.png"
    def __init__(self):
        self.width = 50
        self.height = 50
        self.pos = pygame.Vector2(50, HEIGHT // 2 - self.height // 2)
        self.speed = 300
        self.image = pygame.image.load(self.Giant)
        self.rect = self.image.get_rect()#needs to stay updated with the image for now, see movement
        self.plane = pygame.Surface([50,50])
        pygame.sprite.Sprite.__init__(self)
        
    def movement(self):
        screen.fill("white")
        keys = pygame.key.get_pressed()
        if keys[pygame.K_UP]:
            self.pos.y -= self.speed * dt
        if keys[pygame.K_DOWN]:
            self.pos.y += self.speed * dt
        if keys[pygame.K_LEFT]:
            self.pos.x -= self.speed * dt
        if keys[pygame.K_RIGHT]:
            self.pos.x += self.speed * dt
        self.rect.topleft = self.pos

        pygame.draw.rect(screen, "black", self.rect)#create rectangles after math, other rectangles drawn sepeartely then call collision function
        #screen.blit(BG, (0,0))                      #paint over wiht bg blit
        screen.blit(self.image, self.pos)           #blit sprite image

class friendly(pygame.sprite.Sprite):
    meteor = "C:\\Users\\shane\\Documents\\VS CODE PROJECTS\\Kratzi Kraze\\Meteor.png"
    pineapple = "C:\\Users\\shane\\Documents\\VS CODE PROJECTS\\Kratzi Kraze\\Pineapple.jpg"
    def __init__(self):
        pygame.sprite.Sprite.__init__(self)
        self.width = 80
        self.height = 80
        self.color = RED
        self.pos = pygame.Vector2(WIDTH - 150, HEIGHT // 2 - self.height // 2)
        self.image = pygame.image.load(self.meteor)
        self.rect = self.image.get_rect() #pygame.Rect(self.x, self.y, self.width, self.height)
        self.rect.topleft = self.pos
        self.plane = pygame.Surface([50,50])

    def draw(self, surface):
        pygame.draw.rect(surface, self.color, self.rect)
        surface.blit(self.image, self.pos)

class enemy():
    sprite = ""
    def __init__(self, x, y):
        pygame.sprite.Sprite.__init__(self)
        self.pos = pygame.Vector2(x, y)
        self. image = self.sprite
        self.rect = self.image.get_rect()
        self.rec.center = self.pos
        self.plane = pygame.surface([50,50])

Meteor = friendly()
NPC_sprites = pygame.sprite.Group()
pc = player()
NPC_sprites.add(Meteor)

def collision(surface, char): #Now change Meteor image and test
    # Collision detection
    if pc.rect.colliderect(char.rect):
        char.color = RED
        char.image = pygame.image.load(char.pineapple)

        pygame.draw.rect(surface, "black", speech)
    else:
        char.color = GREEN
        char.image = pygame.image.load(char.meteor)
    
def draw(surface, Char):
    pc.movement()
    Char.draw(surface)
    collision(surface, Char)

def main():
    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        draw(screen, Meteor)
        pygame.display.flip()

main()

# Quit pygame
pygame.quit()
