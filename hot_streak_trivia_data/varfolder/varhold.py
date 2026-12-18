import pygame
import sys
import os
import random as rtd

pygame.init()
pygame.mixer.init()
pygame.font.init()

def resource_path(relative_path):
    if hasattr(sys, "_MEIPASS"):
        return os.path.join(sys._MEIPASS, relative_path)
    script_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    clean_rel = relative_path.replace("hot_streak_trivia\\", "").replace("hot_streak_trivia/", "")
    return os.path.join(script_dir, clean_rel)

scene = 0
# screen size
info = pygame.display.Info()
screen_x, screen_y = info.current_w, info.current_h

# color var
colors = {
    "red": (255, 0, 0),
    "orange": (255, 100, 0),
    "dark_orange": (255, 140, 0),
    "fire_orange": (255, 119, 0),
    "yellow": (255, 255, 0),
    "green": (0, 255, 0),
    "turqouis": (64, 224, 208),
    "blue": (0, 0, 255),
    "black": (0, 0, 0),
    "dark_grey": (100, 100, 100),
    "light_grey": (150, 150, 150),
    "custom_color": (100, 50, 0),
    "white": (255, 255, 255),
    "jeopardy blue":(6, 12, 233)
}

# option cords
option_x = (screen_x // 2)
option_1_y = 400
option_2_y = 475
option_3_y = 550
option_4_y = 625

# title screen font vars
font_style = resource_path(r"hot_streak_trivia\_fonts\_FakeHope.ttf")
font_size = 100
font_pos = 150, 100
title_text = "Hot Streak Trivia"

# title screen options
option_font = resource_path(r"hot_streak_trivia\_fonts\_AARDC___.TTF")
option_font_size = 30

logo = pygame.image.load(resource_path(r"hot_streak_trivia\_images\_logo.png"))
scaled_image = pygame.transform.scale(logo, (500, 500))

# title screen option text
op_text_1 = "Start game:"
op_text_2 = "To be added:"
op_text_3 = "Extras:"
op_text_4 = "Quit game:"

# sound vars
quit_sound = pygame.mixer.Sound(resource_path(r"hot_streak_trivia\_sound files\_Ominous_worse_music.mp3"))
select_sound = pygame.mixer.Sound(resource_path(r"hot_streak_trivia\_sound files\_selectsound.mp3"))
main_menu_music = pygame.mixer.Sound(resource_path(r"hot_streak_trivia\_sound files\_main_menu_music.mp3"))

# hotbar settings
img_path = resource_path(r"hot_streak_trivia\_images\_buzzer.png")
current_version = "beta"
title = "Hot Streak Trivia"

#new text
changed_text_1 = "Loading..."
font_pos_1 = 750,500
#___________________________________________
changed_text_2 = "welcome to hot streak trivia"
font_pos_2 = 100,100
#he sacrifices the rook!!!!!!
rook = pygame.image.load(resource_path(r"hot_streak_trivia\_images\_LightRook.png"))
rook_start_x, rook_start_y = 0,0
#_________________________________________
introduction_font = resource_path(r"_fonts\Geoparody Rg.otf")
introduction_font_pos = 150, 500
introduction_words ="In this game you will score points though multipliers, not through the main questions"
introduction_font_size = 24