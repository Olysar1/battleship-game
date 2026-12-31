import pygame
from sys import exit
from grid import Grid
from setup import MAX_FPS, SCREEN_WIDTH, SCREEN_HEIGHT, SCREEN_BG, TEXT_COLOR, BOARD_BORDER, SHIPYARD_BG, SHIPYARD_BORDER_RADIUS, SHIPYARD_BORDER_WIDTH, SHIPYARD_LINE_WIDTH, PANEL_BORDER
from ship import Ship
from orientation import Orientation

pygame.init()
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("Battleship")
clock = pygame.time.Clock()
title_font = pygame.font.Font("./assets/font/Caveat-Regular.ttf", 50)
label_font = pygame.font.Font("./assets/font/Caveat-Regular.ttf", 24)

title = title_font.render("BATTLESHIP", True, TEXT_COLOR)
player_label = label_font.render("YOUR FLEET", True, BOARD_BORDER)
enemy_label = label_font.render("OPPONENT FLEET", True, BOARD_BORDER)
shipyard_label = label_font.render("SHIPYARD", True, TEXT_COLOR)

player_area = pygame.Rect(30, 90, 450, 350)
enemy_area = pygame.Rect(520, 90, 450, 350)
shipyard_area = pygame.Rect(30, 470, 940, 180)

title_rect = title.get_rect(midtop = (SCREEN_WIDTH // 2, 5))
player_label_rect = player_label.get_rect(midbottom = player_area.midtop)
enemy_label_rect = enemy_label.get_rect(midbottom = enemy_area.midtop)
shipyard_label_rect = shipyard_label.get_rect(topleft = (shipyard_area.x + 10, shipyard_area.y + 10))

player_grid = Grid(7, 9, player_area)
enemy_grid = Grid(7, 9, enemy_area)

####TESTING SHIP PLACEMENT####
ship = Ship(3)
starting_cell = player_grid.get_cell(2, 3)
player_grid.place_ship(ship, starting_cell, Orientation.HORIZONTAL)
##############################

while True:
    mouse_pos = pygame.mouse.get_pos()
    hovered_cell = player_grid.get_cell_at_position(mouse_pos)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            exit()
        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            if player_grid.grid_rect.collidepoint(event.pos):
                cell = player_grid.get_cell_at_position(event.pos)
                print(cell)

    screen.fill(SCREEN_BG)

    player_grid.draw(screen, hovered_cell) 
    enemy_grid.draw(screen)

    #SHIPYARD - WILL BECOME CLASS
    pygame.draw.rect(screen, SHIPYARD_BG, shipyard_area, border_radius = SHIPYARD_BORDER_RADIUS)
    pygame.draw.rect(screen, PANEL_BORDER, shipyard_area, border_radius = SHIPYARD_BORDER_RADIUS, width = SHIPYARD_BORDER_WIDTH)
    pygame.draw.line(screen, PANEL_BORDER, (shipyard_area.midleft[0] + 10, shipyard_area.midleft[1]), (shipyard_area.midright[0] - 10, shipyard_area.midright[1]), SHIPYARD_LINE_WIDTH)

    screen.blit(title, title_rect)
    screen.blit(player_label, player_label_rect)
    screen.blit(enemy_label, enemy_label_rect)
    screen.blit(shipyard_label, shipyard_label_rect)

    pygame.display.update()
    clock.tick(MAX_FPS)
