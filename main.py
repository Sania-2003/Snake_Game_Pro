import pygame
import sys

from food import Food
from game import SoundManager, load_high_score, load_leaderboard, save_score
from scoreboard import Scoreboard
from settings import *
from snake import Snake
from ui import (
    draw_gradient_background,
    draw_main_menu,
    draw_pause_overlay,
    draw_game_overlay,
)


pygame.init()

try:
    icon = pygame.image.load(ICON).convert_alpha()
    pygame.display.set_icon(icon)
except Exception:
    icon = None

screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption(TITLE)
clock = pygame.time.Clock()

try:
    background_image = pygame.image.load(BACKGROUND).convert()
    background_image = pygame.transform.scale(background_image, (SCREEN_WIDTH, SCREEN_HEIGHT))
except Exception:
    background_image = None

sound_manager = SoundManager()
high_score = load_high_score()
leaderboard = load_leaderboard()
scoreboard = Scoreboard()

DIFFICULTIES = [("Easy", 150, 8), ("Medium", 110, 12), ("Hard", 75, 16)]
selected_difficulty = 1
move_interval = DIFFICULTIES[selected_difficulty][1]
last_move = pygame.time.get_ticks()
pulse = 0.0
combo = 1
combo_timer = 0
combo_window = 1500

def set_difficulty(index):
    global selected_difficulty, move_interval
    selected_difficulty = index
    move_interval = DIFFICULTIES[selected_difficulty][1]


def reset_game():
    global snake, food, last_move, combo, combo_timer
    snake = Snake()
    food = Food()
    food.generate(snake.body, avoid_right_columns=13)
    scoreboard.reset()
    last_move = pygame.time.get_ticks()
    combo = 1
    combo_timer = 0
    set_difficulty(selected_difficulty)
    return False


def start_game():
    global game_state
    game_state = "PLAYING"
    sound_manager.start_background_music()
    reset_game()


game_state = "MENU"
set_difficulty(selected_difficulty)
snake = Snake()
food = Food()
food.generate(snake.body)

while True:
    dt = clock.tick(FPS)
    pulse += dt * 0.003
    if combo > 1:
        combo_timer -= dt
        if combo_timer <= 0:
            combo = 1

    menu_rects = []

    if game_state == "MENU":
        if background_image:
            screen.blit(background_image, (0, 0))
        else:
            draw_gradient_background(screen)
        menu_rects = draw_main_menu(screen, selected_difficulty, high_score, leaderboard, pulse)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

        if event.type == pygame.KEYDOWN:
            if game_state == "MENU":
                if event.key == pygame.K_RIGHT:
                    set_difficulty(min(selected_difficulty + 1, len(DIFFICULTIES) - 1))
                elif event.key == pygame.K_LEFT:
                    set_difficulty(max(selected_difficulty - 1, 0))
                elif event.key == pygame.K_RETURN:
                    start_game()
                elif event.key == pygame.K_ESCAPE:
                    pygame.quit()
                    sys.exit()

            elif game_state == "PLAYING":
                if event.key in (pygame.K_UP, pygame.K_w):
                    snake.change_direction("UP")
                elif event.key in (pygame.K_DOWN, pygame.K_s):
                    snake.change_direction("DOWN")
                elif event.key in (pygame.K_LEFT, pygame.K_a):
                    snake.change_direction("LEFT")
                elif event.key in (pygame.K_RIGHT, pygame.K_d):
                    snake.change_direction("RIGHT")
                elif event.key == pygame.K_p:
                    game_state = "PAUSED"
                    sound_manager.pause_background_music()

            elif game_state == "PAUSED":
                if event.key == pygame.K_p:
                    game_state = "PLAYING"
                    sound_manager.unpause_background_music()
                elif event.key == pygame.K_m:
                    game_state = "MENU"
                    sound_manager.stop_background_music()

            elif game_state == "GAME_OVER":
                if event.key == pygame.K_r:
                    start_game()
                elif event.key == pygame.K_m:
                    game_state = "MENU"
                    sound_manager.stop_background_music()

        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1 and game_state == "MENU":
            for item in menu_rects:
                if item["rect"].collidepoint(event.pos):
                    if item["action"] == "difficulty":
                        set_difficulty(item["index"])
                    elif item["action"] == "start":
                        start_game()
                    elif item["action"] == "quit":
                        pygame.quit()
                        sys.exit()

    if game_state != "MENU":
        if background_image:
            screen.blit(background_image, (0, 0))
        else:
            draw_gradient_background(screen)
        snake.draw(screen)
        food.draw(screen)
        draw_game_overlay(
            screen,
            scoreboard.score,
            high_score,
            DIFFICULTIES[selected_difficulty][0],
            DIFFICULTIES[selected_difficulty][2],
            combo,
        )

        if game_state == "PLAYING":
            now = pygame.time.get_ticks()
            if now - last_move >= move_interval:
                last_move = now
                snake.move()
                if snake.body[0] == food.position:
                    snake.grow()
                    food.generate(snake.body, avoid_right_columns=13)
                    combo = min(combo + 1, 5)
                    combo_timer = combo_window
                    score_bonus = 10 * combo
                    scoreboard.increase(score_bonus)
                    sound_manager.play_eat()

                if snake.check_collision():
                    game_state = "GAME_OVER"
                    sound_manager.play_gameover()
                    save_score(scoreboard.score)
                    high_score = load_high_score()
                    leaderboard = load_leaderboard()

        elif game_state == "PAUSED":
            draw_pause_overlay(screen)

        elif game_state == "GAME_OVER":
            scoreboard.game_over(screen, high_score, leaderboard)

    pygame.display.update()
