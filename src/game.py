import pygame
import json
import os
import random
import time
from src.constants import *

MULTILANG_PATH = "data/multilang_texts.json"
LEGACY_TEXTS_PATH = "data/texts.json"
FALLBACK_TEXTS = {
    "game_texts": ["System Error: Text file not found"],
    "intro_messages": ["INITIALIZING..."],
    "error_messages": ["ERROR"],
    "death_messages": ["CONNECTION LOST"],
}


class Game:
    def __init__(self, settings=None):
        self.settings = settings
        self.reset_game()
        self.load_texts()

    def _read_json(self, path):
        try:
            with open(path, "r", encoding="utf-8") as f:
                return json.load(f)
        except (OSError, json.JSONDecodeError) as e:
            print(f"Warning: could not read {path}: {e}")
            return None

    def load_texts(self):
        self._multilang_data = self._read_json(MULTILANG_PATH) or {}
        legacy = self._read_json(LEGACY_TEXTS_PATH)
        language = self.settings.get_language() if self.settings else "id"
        bucket = self._multilang_data.get(language) or legacy or FALLBACK_TEXTS
        # Merge in legacy error/death messages (multilang file omits them).
        merged = dict(FALLBACK_TEXTS)
        if legacy:
            merged.update(legacy)
        merged.update(bucket)
        self.text_data = merged

    def refresh_language(self):
        """Re-pick the text bucket after the user changes the language."""
        self.load_texts()

    def reset_game(self):
        self.lives = float(MAX_LIVES)
        self.stage = 1
        self.current_text = ""
        self.typed_text = ""
        self.accuracy = 100.0
        self.wpm = 0.0
        self.start_time = time.time()
        self.words_typed = 0
        self.errors = 0
        self.total_chars_typed = 0
        self.coop_progress = 0.0
        self.player_progress = 0.0
        
    def get_random_text(self):
        base_text = random.choice(self.text_data["game_texts"])
        # Make text longer as stages progress
        if self.stage > 5:
            base_text = base_text + " " + random.choice(self.text_data["game_texts"])
        return base_text
    
    def start_new_stage(self):
        self.current_text = self.get_random_text()
        self.typed_text = ""
        self.stage_start_time = time.time()
        return self.current_text != ""  # Return True if we have valid text
    def update_coop_progress(self, dt_seconds=1.0 / FPS):
        # Simulated co-op progress — scaled by frame time so behavior is stable
        # regardless of FPS.
        self.coop_progress = min(
            1.0, self.coop_progress + random.uniform(0.06, 0.18) * dt_seconds
        )

        # Apply penalty if falling behind, scaled per second so `LAG_PENALTY`
        # actually means "damage per second" as the constant claims.
        if self.coop_progress - self.player_progress > 0.3:
            self.take_damage(LAG_PENALTY * dt_seconds)

    def take_damage(self, amount):
        self.lives = max(0.0, self.lives - amount)

    def update_typing(self, typed_char):
        if not self.current_text:
            self.start_new_stage()
            return True

        if len(self.typed_text) >= len(self.current_text):
            return False

        current_pos = len(self.typed_text)
        expected_char = self.current_text[current_pos]

        if typed_char == expected_char:
            self.typed_text += typed_char
            self.total_chars_typed += 1
            return True

        # Wrong key: don't advance the cursor, just count the error.
        self.errors += 1
        self.total_chars_typed += 1
        self.take_damage(TYPING_PENALTY)
        return False

    def handle_backspace(self):
        if self.typed_text:
            self.typed_text = self.typed_text[:-1]
            return True
        return False

    def calculate_stats(self):
        time_elapsed = time.time() - self.start_time
        # Average word length ~= 5 characters (standard typing-test convention).
        # Require at least one full second of data before showing a WPM so the
        # counter doesn't explode on the first few keystrokes.
        if time_elapsed >= 1.0:
            self.wpm = (self.total_chars_typed / 5.0) * (60.0 / time_elapsed)
        else:
            self.wpm = 0.0
        correct_chars = max(self.total_chars_typed - self.errors, 0)
        self.accuracy = (
            (correct_chars / self.total_chars_typed) * 100.0
            if self.total_chars_typed
            else 100.0
        )

    def get_stats(self):
        # Refresh stats so the game-over screen reflects current state even if
        # the player died mid-stage.
        self.calculate_stats()
        return {
            "Pengguna": "Tereliminasi",
            "Penyebab": "Desinkronisasi",
            "Waktu bertahan": f"{int(time.time() - self.start_time)} detik",
            "Stage": str(self.stage),
            "Kata diketik": str(self.words_typed),
            "WPM": f"{self.wpm:.0f}",
            "Akurasi": f"{self.accuracy:.1f}%",
        }

    def update(self, dt_seconds=1.0 / FPS):
        # Update progress
        if self.current_text:
            self.player_progress = len(self.typed_text) / len(self.current_text)

        # Update co-op simulation
        self.update_coop_progress(dt_seconds)

        # Refresh live stats shown in the HUD.
        self.calculate_stats()

        # Check if current text is completed
        if self.typed_text == self.current_text:
            self.stage += 1
            self.words_typed += len(self.typed_text.split())
            self.start_new_stage()

        # Check for game over
        return self.lives <= 0