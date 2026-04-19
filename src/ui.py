import pygame
from src.constants import *

class UI:
    def __init__(self):
        pygame.font.init()
        # Using system font until custom font is added
        self.font = pygame.font.SysFont("courier", FONT_SIZE)
        self.small_font = pygame.font.SysFont("courier", SMALL_FONT_SIZE)
        
    def draw_text(self, surface, text, color, pos, centered=False):
        text_surface = self.font.render(text, True, color)
        if centered:
            rect = text_surface.get_rect(center=pos)
        else:
            rect = text_surface.get_rect(topleft=pos)
        surface.blit(text_surface, rect)
        return rect
    
    def draw_progress_bar(self, surface, progress, x, y, width, height, color):
        pygame.draw.rect(surface, DARK_GRAY, (x, y, width, height))
        pygame.draw.rect(surface, color, (x, y, width * progress, height))
    
    def draw_lives(self, surface, lives):
        for i in range(MAX_LIVES):
            color = RED if i < lives else DARK_GRAY
            pygame.draw.circle(surface, color, (30 + i * 40, 30), 10)
    
    def draw_typing_text(self, surface, target_text, typed_text, y_pos):
        # Draw target text
        self.draw_text(surface, target_text, WHITE, (50, y_pos))
        
        # Draw typed text with color highlighting
        for i, (target_char, typed_char) in enumerate(zip(target_text, typed_text + " " * (len(target_text) - len(typed_text)))):
            color = GREEN if i < len(typed_text) and typed_char == target_char else \
                   RED if i < len(typed_text) else DARK_GRAY
            self.draw_text(surface, target_char, color, (50 + i * 20, y_pos + 40))
    
    def draw_menu(self, surface, selected_index):
        # Title at left
        title_pos = (50, 50)
        self.draw_text(surface, "TYPEFALL: Kekacauan Bersama", GREEN, title_pos, False)
        
        # Buttons aligned left
        button_y = WINDOW_HEIGHT // 3
        buttons = ["MAIN", "PENGATURAN", "KERJA SAMA", "KELUAR"]
        rects = []
        
        for i, text in enumerate(buttons):
            display_text = text
            if i == selected_index:
                display_text = "-> " + text
            
            pos = (100, button_y + i * 60)
            rect = self.draw_text(surface, display_text, WHITE, pos, False)
            rects.append(rect)
            
        return rects
        
    def draw_settings(self, surface, settings, selected_index=0):
        title_pos = (50, 50)
        self.draw_text(surface, "PENGATURAN", GREEN, title_pos, False)

        hint = "Enter/<-/->: ubah  |  Esc: kembali"
        self.draw_text(surface, hint, DARK_GRAY, (50, 100), False)

        y_pos = WINDOW_HEIGHT // 3
        options = [
            f"Bahasa: {LANGUAGES.get(settings.get_language(), settings.get_language())}",
            f"Suara Keyboard: {settings.get_keyboard_sound().title()}",
            f"Batas Waktu: {settings.get_time_limit()} detik",
            "Kembali",
        ]
        rects = []

        for i, text in enumerate(options):
            display_text = f"-> {text}" if i == selected_index else text
            color = GREEN if i == selected_index else WHITE
            pos = (100, y_pos + i * 60)
            rect = self.draw_text(surface, display_text, color, pos, False)
            rects.append(rect)

        return rects
    
    def draw_game_over(self, surface, stats):
        self.draw_text(surface, "[SYSTEM LOG]", RED, (WINDOW_WIDTH//2, WINDOW_HEIGHT//4), True)
        y_pos = WINDOW_HEIGHT//3
        
        for key, value in stats.items():
            text = f"{key}: {value}"
            self.draw_text(surface, text, WHITE, (WINDOW_WIDTH//2, y_pos), True)
            y_pos += 40
        
        restart_pos = (WINDOW_WIDTH//2, WINDOW_HEIGHT * 3//4)
        return self.draw_text(surface, "[REDEPLOY]", GREEN, restart_pos, True)