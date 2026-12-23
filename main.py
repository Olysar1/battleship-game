import pygame
from sys import exit
from grid import Grid

MAX_FPS = 60
SCREEN_WIDTH = 1000
SCREEN_HEIGHT = 700

pygame.init()
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("Battleship")
clock = pygame.time.Clock()
font = pygame.font.Font("./assets/font/Felipa-regular.ttf", 50)

grid_surface = pygame.Surface((600, 600))
grid_surface.fill("navy")
text_surface = font.render("Battleship", True, "ghostwhite")

while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            exit()

        screen.blit(grid_surface, ((SCREEN_WIDTH - grid_surface.get_width()) / 2, (SCREEN_HEIGHT - grid_surface.get_height()) / 2))
        screen.blit(text_surface, ((SCREEN_WIDTH - text_surface.get_width()) / 2, 50))

        pygame.display.update()
        clock.tick(MAX_FPS)
