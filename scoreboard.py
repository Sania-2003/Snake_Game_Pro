import pygame
from settings import *


class Scoreboard:

    def __init__(self):
        pygame.font.init()
        self.font = pygame.font.SysFont(FONT_NAME, 24)
        self.title_font = pygame.font.SysFont(FONT_NAME, 40, bold=True)
        self.score = 0

    def reset(self):
        self.score = 0

    def increase(self, amount=10):
        self.score += amount

    def draw(self, screen, high_score):
        score_text = self.font.render(f"Score: {self.score}", True, MENU_TEXT)
        high_score_text = self.font.render(f"Best: {high_score}", True, MENU_TEXT)
        screen.blit(score_text, (24, 24))
        screen.blit(high_score_text, (24, 54))

        pygame.draw.rect(screen, ACCENT, (18, 18, 220, 82), 2, border_radius=16)

    def game_over(self, screen, high_score, leaderboard=None):
        overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.SRCALPHA)
        overlay.fill(OVERLAY_COLOR)
        screen.blit(overlay, (0, 0))

        title = self.title_font.render("Game Over", True, YELLOW)
        score_text = self.font.render(f"Final Score: {self.score}", True, MENU_TEXT)
        best_text = self.font.render(f"High Score: {high_score}", True, MENU_TEXT)
        restart_text = self.font.render("Press R to replay", True, MENU_TEXT)
        menu_text = self.font.render("Press M to menu", True, MENU_TEXT)

        screen.blit(title, (SCREEN_WIDTH // 2 - title.get_width() // 2, 150))
        screen.blit(score_text, (SCREEN_WIDTH // 2 - score_text.get_width() // 2, 220))
        screen.blit(best_text, (SCREEN_WIDTH // 2 - best_text.get_width() // 2, 260))
        screen.blit(restart_text, (SCREEN_WIDTH // 2 - restart_text.get_width() // 2, 330))
        screen.blit(menu_text, (SCREEN_WIDTH // 2 - menu_text.get_width() // 2, 370))

        if leaderboard:
            list_title = self.font.render("Leader board:", True, ACCENT)
            screen.blit(list_title, (SCREEN_WIDTH // 2 - list_title.get_width() // 2, 420))
            for idx, score in enumerate(leaderboard[:5], start=1):
                entry_text = self.font.render(f"{idx}. {score}", True, MENU_TEXT)
                screen.blit(entry_text, (SCREEN_WIDTH // 2 - entry_text.get_width() // 2, 420 + idx * 28))
