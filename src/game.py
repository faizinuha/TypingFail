import pygame
import json
import random
import time
from src.constants import *

class Game:
    def __init__(self):
        self.reset_game()
        self.load_texts()
        
    def load_texts(self):
        try:
            with open("data/texts.json", "r") as f:
                self.text_data = json.load(f)
        except:
            # Fallback texts if file not found
            self.text_data = {
                "game_texts": ["System Error: Text file not found"],
                "intro_messages": ["INITIALIZING..."],
                "error_messages": ["ERROR"],
                "death_messages": ["CONNECTION LOST"]
            }
    
    def reset_game(self):
        self.lives = MAX_LIVES
        self.stage = 1
        self.current_text = ""
        self.typed_text = ""
        self.accuracy = 100
        self.wpm = 0
        self.start_time = time.time()
        self.words_typed = 0
        self.errors = 0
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
    def update_coop_progress(self):
        # Simulated co-op progress
        self.coop_progress = min(1.0, self.coop_progress + random.uniform(0.001, 0.003))
        
        # Apply penalty if falling behind
        if self.coop_progress - self.player_progress > 0.3:
            self.take_damage(LAG_PENALTY)
    
    def take_damage(self, amount):
        self.lives = max(0, self.lives - amount)
    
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
            return True

        # Wrong key: don't advance the cursor, just count the error.
        self.errors += 1
        self.take_damage(TYPING_PENALTY)
        return False

    def handle_backspace(self):
        if self.typed_text:
            self.typed_text = self.typed_text[:-1]
            return True
        return False
    
    def calculate_stats(self):
        time_elapsed = time.time() - self.start_time
        words = len(self.typed_text.split())
        self.words_typed += words
        self.wpm = (words * 60) / max(time_elapsed, 1)
        total_chars = len(self.typed_text)
        self.accuracy = ((total_chars - self.errors) / max(total_chars, 1)) * 100
    
    def get_stats(self):
        return {
            "Pengguna": "Tereliminasi",
            "Penyebab": "Desinkronisasi",
            "Waktu bertahan": f"{int(time.time() - self.start_time)} detik",
            "Kata diketik": str(self.words_typed),
            "Akurasi": f"{self.accuracy:.1f}%"
        }
    
    def update(self):
        # Update progress
        if self.current_text:
            self.player_progress = len(self.typed_text) / len(self.current_text)
            
        # Update co-op simulation
        self.update_coop_progress()
        
        # Check if current text is completed
        if self.typed_text == self.current_text:
            self.stage += 1
            self.calculate_stats()
            self.start_new_stage()
            
        # Check for game over
        return self.lives <= 0