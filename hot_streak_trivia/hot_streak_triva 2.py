import sys
import time
import random as rtd
import os
import pygame
import pygame.freetype

#defining the variables
screen_x = 800
screen_y = 800
red = 255,0,0
blue = 0,0,255
green = 0,255,0
font_style = "D:\hot_streak_trivia\_fonts\_AARDC___.TTF"
font_size = 10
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
screen.fill(red)
font.render(screen, (red), "Hello World!", (red))
pygame.display.flip()


running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
pygame.quit()                            