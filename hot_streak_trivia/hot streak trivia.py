import sys
import time
import random as rtd
import os
import pygame
import pygame.freetype
import pygame.color
import varfolder.varhold as varhold

#defining commands
def start_game():
    print(rtd.randint(1,100))
    return


pygame.init()
pygame.font.init()
pygame.mixer.init()
#defining the variables
Color = pygame.color.Color
#image icon and title
img_path = "hot_streak_trivia\_images\_buzzer.png"
current_version = "beta"
title = "Hot Streak Trivia"
#making the screen
screen = pygame.display.set_mode((varhold.screen_x,varhold.screen_y))
pygame_icon = pygame.image.load(img_path)
pygame.display.set_icon(pygame_icon)
pygame.display.set_caption(title + " : " + current_version)
screen.fill((varhold.light_grey))
#sound vars
quit_sound = pygame.mixer.Sound("hot_streak_trivia\_sound files\_Ominous_worse_music.mp3")
select_sound = pygame.mixer.Sound("hot_streak_trivia\_sound files\_selectsound.mp3")

pygame.draw.rect(screen, varhold.dark_grey, (varhold.option_x - 10, varhold.option_1_y - 10, 500, 50))
pygame.draw.rect(screen, varhold.dark_grey, (varhold.option_x - 10, varhold.option_2_y - 10, 500, 40))
pygame.draw.rect(screen, varhold.dark_grey, (varhold.option_x - 10, varhold.option_3_y - 10, 500, 40))
pygame.draw.rect(screen, varhold.dark_grey, (varhold.option_x - 10, varhold.option_4_y - 10, 500, 50))
main_font = pygame.freetype.Font(varhold.font_style, varhold.font_size)
main_font.render_to(screen, (varhold.font_pos), "Hot Streak Trivia", (varhold.custom_color))
mm_option_playgame_text = pygame.freetype.Font(varhold.option_font, varhold.option_font_size)
mm_option_playgame_text.render_to(screen,(varhold.option_x,varhold.option_1_y), varhold.op_text_1, (varhold.fire_orange))
mm_option_settings_text = pygame.freetype.Font(varhold.option_font, varhold.option_font_size)
mm_option_settings_text.render_to(screen,(varhold.option_x,varhold.option_2_y), varhold.op_text_2, (varhold.fire_orange))
mm_option_extras_text = pygame.freetype.Font(varhold.option_font, varhold.option_font_size)
mm_option_extras_text.render_to(screen,(varhold.option_x,varhold.option_3_y), varhold.op_text_3, (varhold.fire_orange))
mm_option_quitgame_text = pygame.freetype.Font(varhold.option_font, varhold.option_font_size)
mm_option_quitgame_text.render_to(screen,(varhold.option_x,varhold.option_4_y), varhold.op_text_4, (varhold.fire_orange))




#passive requirements
pygame.display.flip()
running = True
while running:    
        for event in pygame.event.get():
            mouse = pygame.mouse.get_pos()
            if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:   
                if mouse[0] in range(varhold.option_x -50 ,varhold.option_x + 150) and mouse[1] in range (varhold.option_1_y - 20, varhold.option_1_y + 30):
                    select_sound.play()
                    print("started game.")
                    start_game()
                elif mouse[0] in range(varhold.option_x -50,varhold.option_x + 150) and mouse[1] in range (varhold.option_2_y - 20, varhold.option_2_y + 30):
                    select_sound.play()
                    print("clicked on somthing")
                elif mouse[0] in range(varhold.option_x -50,varhold.option_x + 150) and mouse[1] in range (varhold.option_3_y - 20, varhold.option_3_y + 30):
                    select_sound.play()
                    print("clicked on extras")
                elif mouse[0] in range(varhold.option_x -50,varhold.option_x + 150) and mouse[1] in range (varhold.option_4_y - 20, varhold.option_4_y + 30):
                    quit_sound.play()
                    time.sleep(1.5)
                    running = False            
            if event.type == pygame.QUIT:
                quit_sound.play()
                print("quitting game")
                time.sleep(1.5)
                running = False
pygame.quit()                            