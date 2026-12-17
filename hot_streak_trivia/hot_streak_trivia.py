import sys
import time
import random as rtd
import os
import pygame
import pygame.freetype
import pygame.color
import pygame.locals as KEY
import keyboard
import varfolder.varhold as varhold

#commands
def start_game():
    print(rtd.randint(1,100))
    screen.fill(varhold.colors["light_grey"])
    varhold.title_text = "no more"
    main_font.render_to(screen, (varhold.font_pos), varhold.title_text, varhold.colors["custom_color"])
    
    varhold.scene = varhold.scene + 1
    pygame.display.flip()
    print(varhold.scene)


pygame.init()
pygame.font.init()
pygame.mixer.init()
clock = pygame.time.Clock()
#defining the variables
Color = pygame.color.Color
#image icon and title
varhold.main_menu_music.play()
img_path = "hot_streak_trivia\_images\_buzzer.png"
current_version = "beta"
title = "Hot Streak Trivia"
#making the screen
screen = pygame.display.set_mode((varhold.screen_x,varhold.screen_y))
pygame_icon = pygame.image.load(img_path)
pygame.display.set_icon(pygame_icon)
pygame.display.set_caption(title + " : " + current_version)
screen.fill((varhold.colors["light_grey"]))
pygame.draw.rect(screen, varhold.colors["dark_grey"], (varhold.option_x - 10, varhold.option_1_y - 10, 500, 40))
pygame.draw.rect(screen, varhold.colors["dark_grey"], (varhold.option_x - 10, varhold.option_2_y - 10, 500, 40))
pygame.draw.rect(screen, varhold.colors["dark_grey"], (varhold.option_x - 10, varhold.option_3_y - 10, 500, 40))
pygame.draw.rect(screen, varhold.colors["dark_grey"], (varhold.option_x - 10, varhold.option_4_y - 10, 500, 50))
main_font = pygame.freetype.Font(varhold.font_style, varhold.font_size)
main_font.render_to(screen, (varhold.font_pos), varhold.title_text, (varhold.colors["custom_color"]))
mm_option_playgame_text = pygame.freetype.Font(varhold.option_font, varhold.option_font_size)
mm_option_playgame_text.render_to(screen,(varhold.option_x,varhold.option_1_y), varhold.op_text_1, (varhold.colors["fire_orange"]))
mm_option_settings_text = pygame.freetype.Font(varhold.option_font, varhold.option_font_size)
mm_option_settings_text.render_to(screen,(varhold.option_x,varhold.option_2_y), varhold.op_text_2, (varhold.colors["fire_orange"]))
mm_option_extras_text = pygame.freetype.Font(varhold.option_font, varhold.option_font_size)
mm_option_extras_text.render_to(screen,(varhold.option_x,varhold.option_3_y), varhold.op_text_3, (varhold.colors["fire_orange"]))
mm_option_quitgame_text = pygame.freetype.Font(varhold.option_font, varhold.option_font_size)
mm_option_quitgame_text.render_to(screen,(varhold.option_x,varhold.option_4_y), varhold.op_text_4, (varhold.colors["fire_orange"]))

#passive requirements
pygame.display.flip()
running = True
while running:    
        for event in pygame.event.get():
            if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:   
                mouse = pygame.mouse.get_pos()
                if varhold.scene == 0:
                        if mouse[0] in range(varhold.option_x -50 ,varhold.option_x + 150) and mouse[1] in range (varhold.option_1_y - 20, varhold.option_1_y + 30):
                            varhold.select_sound.play()
                            print("started game.")
                            start_game()
                        elif mouse[0] in range(varhold.option_x -50,varhold.option_x + 150) and mouse[1] in range (varhold.option_2_y - 20, varhold.option_2_y + 30):
                            varhold.select_sound.play()
                            print("clicked on somthing")
                        elif mouse[0] in range(varhold.option_x -50,varhold.option_x + 150) and mouse[1] in range (varhold.option_3_y - 20, varhold.option_3_y + 30):
                            varhold.select_sound.play()
                            print("clicked on extras")
                        elif mouse[0] in range(varhold.option_x -50,varhold.option_x + 150) and mouse[1] in range (varhold.option_4_y - 20, varhold.option_4_y + 30):
                            varhold.main_menu_music.stop()
                            varhold.quit_sound.play()
                            print("quitting game")
                            time.sleep(1.5)
                            running = False            
            if event.type == pygame.QUIT:
                        varhold.main_menu_music.stop()
                        varhold.quit_sound.play()
                        print("quitting game")
                        time.sleep(1.5)
                        running = False
                
pygame.quit()