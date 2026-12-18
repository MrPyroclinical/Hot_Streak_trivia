import os
import random as rtd
import sys
import time
import pygame
import pygame.color
import pygame.freetype
import pygame.locals as KEY
import varfolder.varhold as varhold

running = True


# commands
def start_game():
  varhold.main_menu_music.stop()
  screen.fill(varhold.colors["light_grey"])
  varhold.title_text = varhold.changed_text_1
  varhold.font_pos = varhold.font_pos_1
  main_font.render_to(
      screen,
      varhold.font_pos,
      varhold.title_text,
      varhold.colors["custom_color"],
  )
  varhold.scene = varhold.scene + 1
  pygame.display.update()
  time.sleep(3)
  introduction()

def introduction():
  screen.fill(varhold.colors["white"])
  varhold.title_text = varhold.changed_text_2
  varhold.font_pos = varhold.font_pos_2
  main_font.render_to(
      screen,
      varhold.font_pos,
      varhold.title_text,
      varhold.colors["custom_color"])
  introduction_text = pygame.freetype.Font(varhold.introduction_font, varhold.introduction_font_size)
  introduction_text.render_to(
    screen,
    varhold.introduction_font_pos,
    varhold.introduction_words,
    varhold.colors["jeopardy blue"]
  )
  pygame.display.update()

  return





def quit_game():
  varhold.main_menu_music.stop()
  varhold.quit_sound.play()
  time.sleep(0.5)


pygame.init()
pygame.font.init()
pygame.mixer.init()
clock = pygame.time.Clock()

# defining the variables
Color = pygame.color.Color

# image icon and title
varhold.main_menu_music.play()

# making the screen
screen = pygame.display.set_mode(
    (varhold.screen_x, varhold.screen_y), pygame.RESIZABLE
)
pygame_icon = pygame.image.load(varhold.img_path)
pygame.display.set_icon(pygame_icon)
pygame.display.set_caption(varhold.title + " : " + varhold.current_version)
screen.fill(varhold.colors["light_grey"])

pygame.draw.rect(
    screen,
    varhold.colors["dark_grey"],
    (varhold.option_x - 10, varhold.option_1_y - 10, 500, 40),
)
pygame.draw.rect(
    screen,
    varhold.colors["dark_grey"],
    (varhold.option_x - 10, varhold.option_2_y - 10, 500, 40),
)
pygame.draw.rect(
    screen,
    varhold.colors["dark_grey"],
    (varhold.option_x - 10, varhold.option_3_y - 10, 500, 40),
)
pygame.draw.rect(
    screen,
    varhold.colors["dark_grey"],
    (varhold.option_x - 10, varhold.option_4_y - 10, 500, 50),
)

main_font = pygame.freetype.Font(varhold.font_style, varhold.font_size)
main_font.render_to(
    screen, varhold.font_pos, varhold.title_text, varhold.colors["custom_color"]
)

mm_option_playgame_text = pygame.freetype.Font(
    varhold.option_font, varhold.option_font_size
)
mm_option_playgame_text.render_to(
    screen,
    (varhold.option_x, varhold.option_1_y),
    varhold.op_text_1,
    varhold.colors["fire_orange"],
)

mm_option_settings_text = pygame.freetype.Font(
    varhold.option_font, varhold.option_font_size
)
mm_option_settings_text.render_to(
    screen,
    (varhold.option_x, varhold.option_2_y),
    varhold.op_text_2,
    varhold.colors["fire_orange"],
)

mm_option_extras_text = pygame.freetype.Font(
    varhold.option_font, varhold.option_font_size
)
mm_option_extras_text.render_to(
    screen,
    (varhold.option_x, varhold.option_3_y),
    varhold.op_text_3,
    varhold.colors["fire_orange"],
)

mm_option_quitgame_text = pygame.freetype.Font(
    varhold.option_font, varhold.option_font_size
)
mm_option_quitgame_text.render_to(
    screen,
    (varhold.option_x, varhold.option_4_y),
    varhold.op_text_4,
    varhold.colors["fire_orange"],
)

# passive requirements
scaled_image = pygame.transform.scale(varhold.logo, (200, 200))
screen.blit(varhold.scaled_image, (150, varhold.screen_y // 5))

pygame.display.flip()
running = True

while running:
  pygame.display.update()
  for event in pygame.event.get():
    if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
      quit_game()
      running = False
    if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
      mouse = pygame.mouse.get_pos()
      if varhold.scene == 0:
        if mouse[0] in range(
            varhold.option_x - 50, varhold.option_x + 150
        ) and mouse[1] in range(
            varhold.option_1_y - 20, varhold.option_1_y + 30
        ):
          varhold.select_sound.play()
          start_game()
        elif mouse[0] in range(
            varhold.option_x - 50, varhold.option_x + 150
        ) and mouse[1] in range(
            varhold.option_2_y - 20, varhold.option_2_y + 30
        ):
          varhold.select_sound.play()
        elif mouse[0] in range(
            varhold.option_x - 50, varhold.option_x + 150
        ) and mouse[1] in range(
            varhold.option_3_y - 20, varhold.option_3_y + 30
        ):
          varhold.select_sound.play()
        elif mouse[0] in range(
            varhold.option_x - 50, varhold.option_x + 150
        ) and mouse[1] in range(
            varhold.option_4_y - 20, varhold.option_4_y + 30
        ):
          quit_game()
          running = False
    if event.type == pygame.QUIT:
      quit_game()
      running = False
  clock.tick(60)

pygame.quit()
