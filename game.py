import os
import pygame
from typing import List

HIGH_SCORE_FILE = "highscore.txt"
LEADERBOARD_FILE = "leaderboard.txt"
MAX_LEADERBOARD_ENTRIES = 5

# ─── High Score / Leaderboard ─────────────────────────────────────────────────

def _ensure_file(path: str, default: str = "0\n") -> None:
    if not os.path.exists(path):
        with open(path, "w", encoding="utf-8") as file:
            file.write(default)


def load_high_score() -> int:
    _ensure_file(HIGH_SCORE_FILE)
    with open(HIGH_SCORE_FILE, "r", encoding="utf-8") as file:
        contents = file.read().strip()
    return int(contents) if contents.isdigit() else 0


def load_leaderboard() -> List[int]:
    _ensure_file(LEADERBOARD_FILE, default="0\n")
    scores: List[int] = []
    with open(LEADERBOARD_FILE, "r", encoding="utf-8") as file:
        for line in file:
            if line.strip().isdigit():
                scores.append(int(line.strip()))
    scores.sort(reverse=True)
    return scores[:MAX_LEADERBOARD_ENTRIES]


def save_score(score: int) -> None:
    high = load_high_score()
    if score > high:
        with open(HIGH_SCORE_FILE, "w", encoding="utf-8") as file:
            file.write(str(score))

    leaderboard = load_leaderboard()
    leaderboard.append(score)
    leaderboard = sorted(leaderboard, reverse=True)[:MAX_LEADERBOARD_ENTRIES]

    with open(LEADERBOARD_FILE, "w", encoding="utf-8") as file:
        file.write("\n".join(str(item) for item in leaderboard) + "\n")


# ─── Sound System ────────────────────────────────────────────────────────────

SOUND_DIR = "assets/sounds"


class SoundManager:
    """Manages game sounds with fallback if files are missing."""

    def __init__(self):
        self.eat_sound = None
        self.gameover_sound = None
        self.background_music = None
        self.initialized = False
        self._init_sounds()

    def _init_sounds(self):
        """Initialize sound system and load sound files."""
        try:
            pygame.mixer.init(frequency=22050, size=-16, channels=2, buffer=512)
            self.initialized = True

            eat_path = os.path.join(SOUND_DIR, "eat.wav")
            gameover_path = os.path.join(SOUND_DIR, "gameover.wav")
            bg_path = os.path.join(SOUND_DIR, "background.mp3")

            if os.path.exists(eat_path):
                self.eat_sound = pygame.mixer.Sound(eat_path)
                self.eat_sound.set_volume(0.5)

            if os.path.exists(gameover_path):
                self.gameover_sound = pygame.mixer.Sound(gameover_path)
                self.gameover_sound.set_volume(0.7)

            if os.path.exists(bg_path):
                self.background_music = bg_path

        except Exception:
            self.initialized = False

    def play_eat(self):
        """Play the eating sound effect."""
        if self.initialized and self.eat_sound:
            self.eat_sound.play()

    def play_gameover(self):
        """Play the game over sound effect."""
        if self.initialized and self.gameover_sound:
            self.gameover_sound.play()

    def start_background_music(self):
        """Start playing background music (looped)."""
        if self.initialized and self.background_music:
            try:
                pygame.mixer.music.load(self.background_music)
                pygame.mixer.music.set_volume(0.3)
                pygame.mixer.music.play(-1)  # Loop indefinitely
            except Exception:
                pass

    def stop_background_music(self):
        """Stop background music."""
        if self.initialized:
            try:
                pygame.mixer.music.stop()
            except Exception:
                pass

    def pause_background_music(self):
        """Pause background music."""
        if self.initialized:
            try:
                pygame.mixer.music.pause()
            except Exception:
                pass

    def unpause_background_music(self):
        """Unpause background music."""
        if self.initialized:
            try:
                pygame.mixer.music.unpause()
            except Exception:
                pass

