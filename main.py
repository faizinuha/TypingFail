import pygame
import sys
from src.constants import *
from src.game import Game
from src.ui import UI
from src.audio import AudioManager
from src.keyboard_sprites import KeyboardSprites
from src.settings import Settings

MENU_BUTTONS = ["MAIN", "PENGATURAN", "KERJA SAMA", "KELUAR"]
SETTINGS_OPTION_COUNT = 4  # Bahasa, Suara Keyboard, Batas Waktu, Kembali


class TypeFall:
    def __init__(self):
        pygame.init()
        self.screen = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
        pygame.display.set_caption("TYPEFALL: Kekacauan Bersama")
        self.clock = pygame.time.Clock()

        self.settings = Settings()
        self.game = Game(self.settings)
        self.ui = UI()
        self.audio = AudioManager()
        self.keyboard = KeyboardSprites()
        self.current_scene = SCENE_MENU
        self.selected_menu_item = 0
        self.selected_settings_item = 0
        self.active_key = None  # Untuk tracking tombol yang sedang ditekan
        
    def handle_menu_input(self, event):
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_UP:
                self.selected_menu_item = (self.selected_menu_item - 1) % len(MENU_BUTTONS)
            elif event.key == pygame.K_DOWN:
                self.selected_menu_item = (self.selected_menu_item + 1) % len(MENU_BUTTONS)
            elif event.key in (pygame.K_RETURN, pygame.K_SPACE):
                self.handle_menu_selection()
            elif event.key == pygame.K_ESCAPE:
                self.quit_game()
        elif event.type == pygame.MOUSEMOTION:
            mouse_pos = pygame.mouse.get_pos()
            for i, rect in enumerate(self._menu_rects):
                if rect.collidepoint(mouse_pos):
                    self.selected_menu_item = i
        elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            mouse_pos = pygame.mouse.get_pos()
            for i, rect in enumerate(self._menu_rects):
                if rect.collidepoint(mouse_pos):
                    self.selected_menu_item = i
                    self.handle_menu_selection()
                    break

    def handle_menu_selection(self):
        if self.selected_menu_item == 0:  # MAIN
            self.start_game()
        elif self.selected_menu_item == 1:  # PENGATURAN
            self.selected_settings_item = 0
            self.current_scene = SCENE_SETTINGS
        elif self.selected_menu_item == 2:  # KERJA SAMA (belum tersedia)
            self.start_game()
        elif self.selected_menu_item == 3:  # KELUAR
            self.quit_game()

    def start_game(self):
        self.game.reset_game()
        if self.game.start_new_stage():
            self.current_scene = SCENE_GAME
        else:
            print("Error: Could not start game - no text available")

    def quit_game(self):
        pygame.quit()
        sys.exit()

    def handle_settings_input(self, event):
        if event.type != pygame.KEYDOWN:
            return
        if event.key == pygame.K_UP:
            self.selected_settings_item = (self.selected_settings_item - 1) % SETTINGS_OPTION_COUNT
        elif event.key == pygame.K_DOWN:
            self.selected_settings_item = (self.selected_settings_item + 1) % SETTINGS_OPTION_COUNT
        elif event.key == pygame.K_ESCAPE:
            self.current_scene = SCENE_MENU
        elif event.key in (pygame.K_RETURN, pygame.K_SPACE, pygame.K_LEFT, pygame.K_RIGHT):
            self.cycle_setting(event.key)

    def cycle_setting(self, key):
        direction = -1 if key == pygame.K_LEFT else 1
        if self.selected_settings_item == 0:
            langs = list(LANGUAGES.keys())
            idx = (langs.index(self.settings.get_language()) + direction) % len(langs)
            self.settings.update_setting("language", langs[idx])
            # Reload text bucket so new games use the selected language.
            self.game.refresh_language()
        elif self.selected_settings_item == 1:
            sounds = list(TYPING_SOUNDS.keys())
            idx = (sounds.index(self.settings.get_keyboard_sound()) + direction) % len(sounds)
            self.settings.update_setting("keyboard_sound", sounds[idx])
        elif self.selected_settings_item == 2:
            limits = [30, 60, 90, 120]
            current = self.settings.get_time_limit()
            idx = limits.index(current) if current in limits else 1
            idx = (idx + direction) % len(limits)
            self.settings.update_setting("time_limit", limits[idx])
        elif self.selected_settings_item == 3:
            self.current_scene = SCENE_MENU
    
    def handle_game_input(self, event):
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                self.current_scene = SCENE_MENU
            elif event.key == pygame.K_BACKSPACE:
                self.game.handle_backspace()
                self.active_key = "BACKSPACE"
            elif event.unicode and event.unicode.isprintable():
                self.game.update_typing(event.unicode)
                # Update active key for visual feedback
                self.active_key = event.unicode.upper() if event.unicode != " " else "SPACE"
        elif event.type == pygame.KEYUP:
            self.active_key = None  # Reset active key when key is released
    
    def handle_end_input(self, event):
        if event.type == pygame.KEYDOWN and event.key in (pygame.K_RETURN, pygame.K_SPACE, pygame.K_ESCAPE):
            self.current_scene = SCENE_MENU
        elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            mouse_pos = pygame.mouse.get_pos()
            if self._end_restart_rect and self._end_restart_rect.collidepoint(mouse_pos):
                self.current_scene = SCENE_MENU
    
    def run(self):
        self._menu_rects = []
        self._settings_rects = []
        self._end_restart_rect = None
        while True:
            self.screen.fill(BLACK)

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    self.quit_game()

                if self.current_scene == SCENE_MENU:
                    self.handle_menu_input(event)
                elif self.current_scene == SCENE_GAME:
                    self.handle_game_input(event)
                elif self.current_scene == SCENE_SETTINGS:
                    self.handle_settings_input(event)
                elif self.current_scene == SCENE_END:
                    self.handle_end_input(event)

            # Update and render current scene
            if self.current_scene == SCENE_MENU:
                self._menu_rects = self.ui.draw_menu(self.screen, self.selected_menu_item)

            elif self.current_scene == SCENE_SETTINGS:
                self._settings_rects = self.ui.draw_settings(
                    self.screen, self.settings, self.selected_settings_item
                )
                
            elif self.current_scene == SCENE_GAME:
                # Update game state with real elapsed frame time (seconds).
                dt = self.clock.get_time() / 1000.0 or 1.0 / FPS
                if self.game.update(dt):
                    self.current_scene = SCENE_END
                
                # Draw game UI
                self.ui.draw_lives(self.screen, int(self.game.lives))
                
                # Draw progress bars
                self.ui.draw_progress_bar(self.screen, self.game.player_progress, 
                                        50, 60, WINDOW_WIDTH-100, 20, GREEN)
                self.ui.draw_progress_bar(self.screen, self.game.coop_progress,
                                        50, 90, WINDOW_WIDTH-100, 10, RED)
                
                # Draw typing area (moved up to make room for keyboard)
                self.ui.draw_typing_text(self.screen, self.game.current_text,
                                       self.game.typed_text, WINDOW_HEIGHT//3)
                
                # Draw keyboard
                self.keyboard.draw_keyboard(self.screen, self.active_key)
                
                # Draw stats
                stats_text = f"WPM: {self.game.wpm:.0f} | Akurasi: {self.game.accuracy:.1f}% | Stage: {self.game.stage}"
                self.ui.draw_text(self.screen, stats_text, WHITE, (10, WINDOW_HEIGHT-40))
                
            elif self.current_scene == SCENE_END:
                self._end_restart_rect = self.ui.draw_game_over(
                    self.screen, self.game.get_stats()
                )
            
            pygame.display.flip()
            self.clock.tick(FPS)

if __name__ == "__main__":
    game = TypeFall()
    game.run()