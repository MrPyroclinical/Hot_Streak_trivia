import sys
import time
import random as rtd
import os
import pygame
import pygame.freetype
import pygame.color
import hot_streak_trivia._varholds
pygame.init()
pygame.font.init()
pygame.mixer.init()
#defining the variables
#- defining sounds
quit_sound = pygame.mixer.Sound("hot_streak_trivia\_sound files\_Ominous_worse_music.mp3")
select_sound = pygame.mixer.sound("hot_streak_trivia\_sound files\_selectsound.mp3")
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
option_x = 150
option_1_y = 400
option_2_y = 500
option_3_y = 600
option_4_y = 700


main_font = pygame.freetype.Font(font_style, font_size)
main_font.render_to(screen, (font_pos), "Hot Streak Trivia", (custom_color))
mm_option_playgame_text = pygame.freetype.Font(option_font, option_font_size)
mm_option_playgame_text.render_to(screen,(option_x,option_1_y), "play game:", (0,255,255))
mm_option_settings_text = pygame.freetype.Font(option_font, option_font_size)
mm_option_settings_text.render_to(screen,(option_x,option_2_y), "(to be added)", (0,255,255))
mm_option_extras_text = pygame.freetype.Font(option_font, option_font_size)
mm_option_extras_text.render_to(screen,(option_x,option_3_y), "(to be added)", (0,255,255))
mm_option_quitgame_text = pygame.freetype.Font(option_font, option_font_size)
mm_option_quitgame_text.render_to(screen,(option_x,option_4_y), "Quit", (0,255,255))




#passive requirements
pygame.display.flip()
running = True
while running:
    if mouse[0] in range(option_x -50 ,option_x + 150) and mouse[1] in range (option_1_y - 20, option_1_y + 30):
                    select_sound.play()
    elif mouse[0] in range(option_x -50,option_x + 150) and mouse[1] in range (option_2_y - 20, option_2_y + 30):
                    select_sound.play()
    elif mouse[0] in range(option_x -50,option_x + 150) and mouse[1] in range (option_3_y - 20, option_3_y + 30):
                    select_sound.play()
    elif mouse[0] in range(option_x -50,option_x + 150) and mouse[1] in range (option_4_y - 20, option_4_y + 30):
                    select_sound.play()
    else:    
        for event in pygame.event.get():
            if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                mouse = pygame.mouse.get_pos()
                print(mouse)
            if mouse[0] in range(option_x -50 ,option_x + 150) and mouse[1] in range (option_1_y - 20, option_1_y + 30):
                print("started game.")
            elif mouse[0] in range(option_x -50,option_x + 150) and mouse[1] in range (option_2_y - 20, option_2_y + 30):
                print("clicked on smthing that doesn't exist.")
            elif mouse[0] in range(option_x -50,option_x + 150) and mouse[1] in range (option_3_y - 20, option_3_y + 30):
                print("clicked on smthing that doesn't exist.")
            elif mouse[0] in range(option_x -50,option_x + 150) and mouse[1] in range (option_4_y - 20, option_4_y + 30):
                quit_sound.play()
                time.sleep(1.5)
                running = False            
    if event.type == pygame.QUIT:
            quit_sound.play()
            print("quitting game")
            time.sleep(1.5)
            running = False
pygame.quit()                            