import pygame
import random
import sys

pygame.init()

WIDTH, HEIGHT = 600, 700
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Falling Blocks Dodge Game")

WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
RED   = (255, 0, 0)
BLUE  = (0, 0, 255)


clock = pygame.time.Clock()


player_size = 50
player_x = WIDTH // 2 - player_size // 2
player_y = HEIGHT - player_size - 20
player_speed = 7


enemy_size = 50
enemy_x = random.randint(0, WIDTH - enemy_size)
enemy_y = 0 - enemy_size
enemy_speed = 7

score = 0
font = pygame.font.SysFont("Arial", 30)

def draw_player(x, y):
    pygame.draw.rect(screen, BLUE, (x, y, player_size, player_size))

def draw_enemy(x, y):
    pygame.draw.rect(screen, RED, (x, y, enemy_size, enemy_size))

def show_score(score):
    score_text = font.render("Score: " + str(score), True, BLACK)
    screen.blit(score_text, (10, 10))

running = True
while running:
    screen.fill(WHITE)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

    # Get keys
    keys = pygame.key.get_pressed()
    if keys[pygame.K_LEFT] and player_x > 0:
        player_x -= player_speed
    if keys[pygame.K_RIGHT] and player_x < WIDTH - player_size:
        player_x += player_speed

    
    enemy_y += enemy_speed
    if enemy_y > HEIGHT:
        enemy_y = 0 - enemy_size
        enemy_x = random.randint(0, WIDTH - enemy_size)
        score += 1

    
    if (player_x < enemy_x + enemy_size and
        player_x + player_size > enemy_x and
        player_y < enemy_y + enemy_size and
        player_y + player_size > enemy_y):
        print("Game Over! Final Score:", score)
        running = False

    
    draw_player(player_x, player_y)
    draw_enemy(enemy_x, enemy_y)
    show_score(score)

    pygame.display.update()
    clock.tick(30)
