import math
import pygame
from settings import *


def draw_gradient_background(screen):
    for y in range(SCREEN_HEIGHT):
        ratio = y / SCREEN_HEIGHT
        red = int(DARK_BLUE[0] * (1 - ratio) + BLACK[0] * ratio)
        green = int(DARK_BLUE[1] * (1 - ratio) + BLACK[1] * ratio)
        blue = int(DARK_BLUE[2] * (1 - ratio) + BLACK[2] * ratio)
        pygame.draw.line(screen, (red, green, blue), (0, y), (SCREEN_WIDTH, y))


def draw_grid(screen):
    for x in range(0, SCREEN_WIDTH, CELL_SIZE):
        pygame.draw.line(screen, GRID_COLOR, (x, 0), (x, SCREEN_HEIGHT), 1)
    for y in range(0, SCREEN_HEIGHT, CELL_SIZE):
        pygame.draw.line(screen, GRID_COLOR, (0, y), (SCREEN_WIDTH, y), 1)


def draw_centered_text(screen, text, font, color, y):
    surface = font.render(text, True, color)
    screen.blit(surface, (SCREEN_WIDTH // 2 - surface.get_width() // 2, y))


def draw_button(screen, text, font, center, selected=False):
    surface = font.render(text, True, MENU_TEXT)
    rect = surface.get_rect(center=center)
    button_rect = rect.inflate(36, 20)
    bg_color = BUTTON_HIGHLIGHT if selected else BUTTON_BG
    border_color = GOLD if selected else ACCENT

    pygame.draw.rect(screen, bg_color, button_rect, border_radius=20)
    pygame.draw.rect(screen, border_color, button_rect, 3, border_radius=20)
    screen.blit(surface, rect)
    return button_rect


def draw_main_menu(screen, selected_index, high_score, leaderboard, pulse):
    title_font = pygame.font.SysFont(FONT_NAME, 72, bold=True)
    subtitle_font = pygame.font.SysFont(FONT_NAME, 30)
    small_font = pygame.font.SysFont(FONT_NAME, 22)

    title_y = 110 + int(math.sin(pulse) * 8)
    draw_centered_text(screen, "Snake Game Pro Max", title_font, ACCENT, title_y)
    draw_centered_text(screen, "Arcade speed, cinematic polish", subtitle_font, MENU_TEXT, 190)

    difficulties = ["Easy", "Medium", "Hard"]
    menu_rects = []
    y = 300
    for i, difficulty in enumerate(difficulties):
        center = (SCREEN_WIDTH // 2, y)
        rect = draw_button(screen, difficulty, subtitle_font, center, selected=(i == selected_index))
        menu_rects.append({"action": "difficulty", "index": i, "rect": rect})
        y += 70

    start_rect = draw_button(screen, "Start Game", subtitle_font, (SCREEN_WIDTH // 2, y + 40), selected=False)
    quit_rect = draw_button(screen, "Quit", subtitle_font, (SCREEN_WIDTH // 2, y + 110), selected=False)
    menu_rects.append({"action": "start", "rect": start_rect})
    menu_rects.append({"action": "quit", "rect": quit_rect})

    draw_centered_text(screen, "Click a button or press ENTER to start", small_font, MENU_TEXT, y + 170)
    draw_centered_text(screen, "Use ARROWS or WASD in-game", small_font, MENU_TEXT, y + 200)
    draw_centered_text(screen, f"Best Score: {high_score}", small_font, MENU_TEXT, y + 230)

    leaderboard_y = y + 260
    draw_centered_text(screen, "Top leaderboard", small_font, GOLD, leaderboard_y)
    for idx, value in enumerate(leaderboard[:3], start=1):
        draw_centered_text(screen, f"{idx}. {value}", small_font, MENU_TEXT, leaderboard_y + idx * 24)

    return menu_rects


def draw_pause_overlay(screen):
    overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.SRCALPHA)
    overlay.fill(OVERLAY_COLOR)
    screen.blit(overlay, (0, 0))

    pause_font = pygame.font.SysFont(FONT_NAME, 48, bold=True)
    small_font = pygame.font.SysFont(FONT_NAME, 24)

    draw_centered_text(screen, "Game Paused", pause_font, YELLOW, 240)
    draw_centered_text(screen, "Press P to continue", small_font, MENU_TEXT, 320)
    draw_centered_text(screen, "Press M to return to menu", small_font, MENU_TEXT, 356)


def draw_game_overlay(screen, score, high_score, difficulty, speed, combo):
    header_font = pygame.font.SysFont(FONT_NAME, 22, bold=True)
    label_font = pygame.font.SysFont(FONT_NAME, 18)

    status_text = header_font.render(f"Score: {score}", True, MENU_TEXT)
    best_text = label_font.render(f"High Score: {high_score}", True, MENU_TEXT)
    mode_text = label_font.render(f"Mode: {difficulty}", True, MENU_TEXT)
    speed_text = label_font.render(f"Speed: {speed}", True, MENU_TEXT)
    combo_text = label_font.render(f"Combo: x{combo}", True, ACCENT) if combo > 1 else None

    shadow_offset = 2
    for text_surface, pos in [
        (status_text, (SCREEN_WIDTH - 258, 24)),
        (best_text, (SCREEN_WIDTH - 258, 54)),
        (mode_text, (SCREEN_WIDTH - 258, 74)),
        (speed_text, (SCREEN_WIDTH - 258, 94)),
    ]:
        shadow = pygame.Surface(text_surface.get_size(), pygame.SRCALPHA)
        shadow.fill((0, 0, 0, 140))
        screen.blit(shadow, (pos[0] + shadow_offset, pos[1] + shadow_offset))
        screen.blit(text_surface, pos)

    if combo_text:
        combo_pos = (SCREEN_WIDTH - 258, 118)
        shadow = pygame.Surface(combo_text.get_size(), pygame.SRCALPHA)
        shadow.fill((0, 0, 0, 140))
        screen.blit(shadow, (combo_pos[0] + shadow_offset, combo_pos[1] + shadow_offset))
        screen.blit(combo_text, combo_pos)
