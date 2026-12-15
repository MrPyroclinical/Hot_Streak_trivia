import sys
import time
import random as rtd
import os
import pygame
import pygame.freetype

#defining the variables
screen_x = 800
screen_y = 800
font_style = "hot_streak_trivia\_fonts\_AARDC___.TTF"
font_size = 100
img_path = "hot_streak_trivia\_images\_buzzer.png"
current_version = "beta"
title = "Hot Streak Trivia"
#making the screen
pygame.init()
pygame.font.init()
screen = pygame.display.set_mode((screen_x,screen_y))
main_font = pygame.freetype.Font(font_style, font_size)
pygame_icon = pygame.image.load(img_path)
pygame.display.set_icon(pygame_icon)
pygame.display.set_caption(title + " : " + current_version)
screen.fill((255,255,255))
main_font.render_to(screen, (180,100), "Hot Streak Trivia", (255,0,0))
pygame.display.flip()
running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
pygame.quit()                            