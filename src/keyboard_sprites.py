import pygame
from src.constants import *

class KeyboardSprites:
    def __init__(self):
        self.load_keyboard_images()
        self.key_positions = {}
        self.setup_key_positions()
        
    def load_keyboard_images(self):
        # Load keyboard sprites
        self.keyboard_letters = pygame.image.load(KEYBOARD_LETTERS_PATH).convert_alpha()
        self.keyboard_extras = pygame.image.load(KEYBOARD_EXTRAS_PATH).convert_alpha()
        
        # Dictionary untuk menyimpan sprite setiap karakter
        self.key_sprites = {}
        
        # Ukuran setiap key sprite
        self.key_width = 62
        self.key_height = 62
        
        # Memotong sprite untuk setiap karakter
        self.cut_letter_sprites()
        self.cut_extra_sprites()
        
    def cut_letter_sprites(self):
        # Grid layout untuk letters keyboard (10 kolom x 3 baris)
        letters = [
            'QWERTYUIOP',
            'ASDFGHJKL;',
            'ZXCVBNM,./',
        ]
        
        for row, letter_row in enumerate(letters):
            for col, letter in enumerate(letter_row):
                x = col * self.key_width
                y = row * self.key_height
                key_surface = pygame.Surface((self.key_width, self.key_height), pygame.SRCALPHA)
                key_surface.blit(self.keyboard_letters, (0, 0), 
                               (x, y, self.key_width, self.key_height))
                self.key_sprites[letter] = key_surface
                
    def cut_extra_sprites(self):
        # Special keys dari keyboard_extras
        extras = ['SHIFT', 'ENTER', 'BACKSPACE', 'SPACE']
        positions = {
            'SHIFT': (0, 0),
            'ENTER': (self.key_width, 0),
            'BACKSPACE': (self.key_width * 2, 0),
            'SPACE': (0, self.key_height)
        }
        
        for key, (x, y) in positions.items():
            width = self.key_width * 2 if key == 'SPACE' else self.key_width
            key_surface = pygame.Surface((width, self.key_height), pygame.SRCALPHA)
            key_surface.blit(self.keyboard_extras, (0, 0), 
                           (x, y, width, self.key_height))
            self.key_sprites[key] = key_surface
            
    def setup_key_positions(self):
        # Posisi base untuk keyboard (di bawah area mengetik)
        base_x = 50
        base_y = WINDOW_HEIGHT - 250
        
        # Setup posisi untuk setiap baris keyboard
        rows = [
            'QWERTYUIOP',
            'ASDFGHJKL;',
            'ZXCVBNM,./',
        ]
        
        for row_idx, row in enumerate(rows):
            for col_idx, key in enumerate(row):
                x = base_x + (col_idx * (self.key_width + 5))
                y = base_y + (row_idx * (self.key_height + 5))
                self.key_positions[key] = (x, y)
                
    def draw_keyboard(self, surface, active_key=None):
        # Gambar semua keys
        for key, pos in self.key_positions.items():
            sprite = self.key_sprites.get(key)
            if sprite:
                # Jika key sedang aktif, beri efek highlight
                if key == active_key:
                    # Buat copy sprite dan tambah highlight
                    highlighted = sprite.copy()
                    highlight = pygame.Surface(sprite.get_size(), pygame.SRCALPHA)
                    highlight.fill((0, 255, 0, 100))  # Green highlight
                    highlighted.blit(highlight, (0, 0))
                    surface.blit(highlighted, pos)
                else:
                    surface.blit(sprite, pos)
                    
    def get_key_rect(self, key):
        if key in self.key_positions:
            pos = self.key_positions[key]
            return pygame.Rect(pos[0], pos[1], self.key_width, self.key_height)
        return None