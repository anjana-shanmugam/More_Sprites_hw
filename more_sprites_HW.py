import pygame
import random

pygame.init()

SCREEN_WIDTH = 800
SCREEN_HEIGHT = 500
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("Bird Game")

background = pygame.image.load("bg_more_sprites.png")

player_img = pygame.image.load("bird_player_new.jpg")
player_img = pygame.transform.scale(player_img, (64, 64))

enemy_img = pygame.image.load("monster_enemy.png")
enemy_img = pygame.transform.scale(enemy_img, (64, 64))

NUMBER_OF_ENEMIES = 7
enemy_positions = []

def randomize_enemies():
    enemy_positions.clear()
    for _ in range(NUMBER_OF_ENEMIES):
        x = random.randint(0, SCREEN_WIDTH - 64)
        y = random.randint(0, SCREEN_HEIGHT - 64)
        enemy_positions.append((x, y))

randomize_enemies()

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.MOUSEBUTTONDOWN:
            randomize_enemies()

    screen.blit(background, (0, 0))

    screen.blit(player_img, (50, 50))

    for pos in enemy_positions:
        screen.blit(enemy_img, pos)

    pygame.display.update()

pygame.quit()
