import pygame
import random

pygame.init()


# creation de l'ecran
width, height = 1080, 720
screen = pygame.display.set_mode((width, height))
pygame.display.set_caption("Flappybird")


class Plane(pygame.sprite.Sprite):
    def __init__(self, x, y):
        super().__init__()
        self.images = []
        self.index = 0
        self.counter = 0
        for num in range(3):
            img = pygame.image.load(f"Sprites/plane/{num}.png")
            self.images.append(img)
        self.image = self.images[self.index]
        self.rect = self.image.get_rect()
        self.rect.center = [x, y]

    def update(self):
        self.counter += 1
        flap_cooldown = 3
        if self.counter > flap_cooldown:
            self.counter = 0
            self.index += 1
            if self.index >= len(self.images):
                self.index = 0
        self.image = self.images[self.index]


class Rocks(pygame.sprite.Sprite):
    def __init__(self, x, y, position):
        super().__init__()
        self.image = pygame.image.load("Sprites/rock.png")
        self.image = pygame.transform.scale(self.image, (100, 400))
        self.rect = self.image.get_rect()
        self.rect.topleft = [x, y]
        if position == 1:
            self.image = pygame.transform.flip(self.image, False, True)
            self.rect.bottomleft = [x, y-75]
        if position == -1:
            self.rect.topleft = [x, y+75]

    def update(self):
        self.rect.x += speed_rock
        if self.rect.right < 0:
            self.kill()


# instanciation des classes Plane et Rocks
plane_group = pygame.sprite.Group()
flappy = Plane(400, 100)
plane_group.add(flappy)
rocks_groupe = pygame.sprite.Group()
ground_group = pygame.sprite.Group()

# importation des images
background = pygame.image.load("Sprites/bg.png")
background = pygame.transform.scale(background, (width, height))
plane = pygame.image.load("Sprites/plane/0.png")
rect_plane = plane.get_rect(center=(width/2, height/2))
ground = pygame.image.load("Sprites/spr_chao.png")
ground = pygame.transform.scale(ground, (width, 100))
rect_ground = ground.get_rect()
flipped_ground = pygame.transform.flip(ground, False, True)
rect_flipped_ground = flipped_ground.get_rect()

# parametre
speed_rock = -5
speed_plane = [0, 0]
speed_ground = 5
fly = True
gravity = 1
flying_speed = -10
frequence_rocks = 2500
last_rocks = pygame.time.get_ticks()
game_over = False

# boucle principale
running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_w and fly:
                speed_plane[1] += flying_speed
                fly = False
        if event.type == pygame.KEYUP:
            if event.key == pygame.K_w:
                fly = True
        if event.type == pygame.QUIT:
            running = False

    screen.fill("white")
    # mise a jour des position des objets
    speed_plane[1] += gravity
    flappy.rect.centery += speed_plane[1]
    speed_ground -= 5


    

    if rect_plane.bottom < height/2:
        game_over = False
        fly = True

    if game_over == False:
        # generer des rocks
        time_now = pygame.time.get_ticks()
        if time_now-last_rocks > frequence_rocks:
            ran_height = random.randint(-100, 100)
            rock = Rocks(width, height/2+ran_height, 1)
            flidded_rock = Rocks(width, height/2+ran_height, -1)
            rocks_groupe.add(rock)
            rocks_groupe.add(flidded_rock)
            last_rocks = time_now

    # affichage
    screen.blit(background, (0, 0))
    plane_group.draw(screen)
    plane_group.update()
    rocks_groupe.draw(screen)
    rocks_groupe.update()
    ground_group.draw(screen)
    ground_group.update()
    pygame.display.flip()
    pygame.time.Clock().tick(240)
pygame.quit()

