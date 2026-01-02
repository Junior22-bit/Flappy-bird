import random
import pygame

pygame.init()
# creation de la fenetre
height = 720
width = 1080
screen = pygame.display.set_mode((width, height))
pygame.display.set_caption("FlappyHelicopter")

# importation des images
bg = pygame.image.load("Sprites/bg.png")
bg = pygame.transform.scale(bg, (width, height))


# definition des classes a utiliser
class Helico(pygame.sprite.Sprite):
    def __init__(self, x, y):
        super().__init__()
        self.images = []
        self.index = 0
        self.counter = 0
        for num in range(3):
            image = pygame.image.load(f"Sprites/plane/{num}.png")
            self.images.append(image)
        self.image = self.images[self.index]
        self.rect = self.image.get_rect()
        self.rect.center = [x, y]
        self.speed_helico = [0, 0]
        self.score = 0

    def update(self):
        self.counter += 1
        flap = 4
        if self.counter >= flap:
            self.counter = 0
            self.index += 1
            if self.index >= len(self.images):
                self.index = 0
        self.image = self.images[self.index]


class Rocks(pygame.sprite.Sprite):
    def __init__(self, x, y, pos):
        super().__init__()
        self.image = pygame.image.load("Sprites/rock.png")
        self.image = pygame.transform.scale(self.image, (100, 400))
        self.rect = self.image.get_rect()
        self.rect.center = [x, y]
        self.speed_rocks = -5
        if pos == 1:
            self.image = pygame.transform.flip(self.image, False, True)
            self.rect.bottomleft = [x, y-75]
        if pos == -1:
            self.rect.topleft = [x, y+75]

    def update(self):
        self.rect.centerx += self.speed_rocks
        if self.rect.right <= 0:
            self.kill()


class Ground(pygame.sprite.Sprite):  # pour gerer l'affichade du sol
    def __init__(self, x, y, post):
        super().__init__()
        self.image = pygame.image.load("Sprites/spr_chao.png")
        self.image = pygame.transform.scale(self.image, (width/2, 100))
        self.rect = self.image.get_rect()
        self.speed_ground = -5
        self.rect.center = [x, y-50]
        if post == 1:
            self.image = pygame.transform.flip(self.image, True, True)
            self.rect.center = [x, y+50]
            self.rect.left = x
        if post == -1:
            self.rect.left = y

    def update(self):
        self.rect.x += self.speed_ground
        if self.rect.right <= 0:
            self.kill()
        pass

# pour relancer une nouvelle partie
def restart():
    pygame.time.delay(3000)
    helico_group.empty()
    helico.rect.x = 300
    helico.rect.y = int(height/2)
    helico.score = 0


# intenciation des classes
helico = Helico(width/5, 4*height/5)
helico_group = pygame.sprite.Group()
helico_group.add(helico)
rocks_group = pygame.sprite.Group()
ground_group = pygame.sprite.Group()


# parametres
gravity = 5
fly_speed = -50
flying = True
game_over = False
rocks_frequency = 2500  # milliseconde
last_rocks = pygame.time.get_ticks()
ground_frequency = 2700
last_ground = pygame.time.get_ticks()

# boucle principale
running = True
while running:
    # pour les collisions
    #if pygame.sprite.groupcollide(helico_group, rocks_group, False, False) or helico.rect.bottom <= 0:
    #    game_over = True
     #   restart()

    if game_over == False:
        time_now = pygame.time.get_ticks()
        if time_now-last_rocks >= rocks_frequency:
            ran = random.randint(-100, 100)
            rock = Rocks(width, (height / 2)+ran, 1)
            flipped_rock = Rocks(width, (height / 2)+ran, -1)
            rocks_group.add(rock)
            rocks_group.add(flipped_rock)
            last_rocks = time_now
        if time_now-last_ground >= ground_frequency:
            flipped_ground = Ground(width, 0, 1)
            ground = Ground(width, height, -1)
            ground_group.add(flipped_ground)
            ground_group.add(ground)
            last_ground = time_now
            #if rock.rect.left <= helico.rect.right:



    screen.fill("white")
    screen.blit(bg, (0, 0))
    helico_group.draw(screen)
    helico_group.update()
    rocks_group.draw(screen)
    rocks_group.update()
    ground_group.draw(screen)
    ground_group.update()

    # mise a jour des positions
    helico.speed_helico[1] += gravity
    helico.rect.centery = helico.speed_helico[1]
    # gestion des evenements
    for event in pygame.event.get():
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_UP and flying:
                helico.speed_helico[1] += fly_speed
                flying = False
        if event.type == pygame.KEYUP:
            if event.key == pygame.K_UP:
                flying = True
        if event.type == pygame.QUIT:
            running = False
    pygame.time.Clock().tick(120)
    pygame.display.flip()
pygame.quit()
