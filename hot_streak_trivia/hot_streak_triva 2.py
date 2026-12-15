import sys
import time
import random as rtd
import os
import pygame
import pygame.freetype
import pygame.color
pygame.init()
pygame.font.init()
pygame.mixer.init()
#defining the variables
#- defining sounds
quit_sound = pygame.mixer.Sound("hot_streak_trivia\_sound files\_Ominous_worse_music.mp3")
# -defining colors
Color = pygame.color.Color
red = 255,0,0
green = 0,255,0
blue = 0,0,255
dark_grey = 100,100,100
light_grey = 150,150,150
custom_color = 100,50,0
#screen size
screen_x = 800
screen_y = 800
#title screen fonts

font_style = "hot_streak_trivia\_fonts\_FakeHope.ttf"
font_size = 100
font_pos = 45,100

#image icon and title
img_path = "hot_streak_trivia\_images\_buzzer.png"
current_version = "beta"
title = "Hot Streak Trivia"
#making the screen
screen = pygame.display.set_mode((screen_x,screen_y))
pygame_icon = pygame.image.load(img_path)
pygame.display.set_icon(pygame_icon)
pygame.display.set_caption(title + " : " + current_version)
screen.fill((light_grey))

#title screen options
option_font = "hot_streak_trivia\_fonts\_AARDC___.TTF"
option_font_size = 30
option1_font_pos = 150, 400
option2_font_pos = 150, 500
option3_font_pos = 150, 600


main_font = pygame.freetype.Font(font_style, font_size)
main_font.render_to(screen, (font_pos), "Hot Streak Trivia", (custom_color))
mm_option_playgame_text = pygame.freetype.Font(option_font, option_font_size)
mm_option_playgame_text.render_to(screen,(option1_font_pos), "play game:", (0,255,255))
mm_option_settings_text = pygame.freetype.Font(option_font, option_font_size)
mm_option_settings_text.render_to(screen,(option2_font_pos), "(to be added)", (0,255,255))



#passive requirements
pygame.display.flip()
running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            quit_sound.play()
            time.sleep(1.5)
            running = False
pygame.quit()                            