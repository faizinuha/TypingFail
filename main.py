import pygame
import sys
from src.constants import *
from src.game import Game
from src.ui import UI
from src.audio import AudioManager
from src.keyboard_sprites import KeyboardSprites

class TypeFall:
    def __init__(self):
        pygame.init()
        self.screen = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
        pygame.display.set_caption("TYPEFALL: Kekacauan Bersama")
        self.clock = pygame.time.Clock()
        
        self.game = Game()
        self.ui = UI()
        self.audio = AudioManager()
        self.keyboard = KeyboardSprites()
        self.current_scene = SCENE_MENU
        self.selected_menu_item = 0
        self.active_key = None  # Untuk tracking tombol yang sedang ditekan
        
    def handle_menu_input(self, event):
        buttons = ["MAIN", "PENGATURAN", "KERJA SAMA", "KELUAR"]
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_UP:
                self.selected_menu_item = (self.selected_menu_item - 1) % len(buttons)
            elif event.key == pygame.K_DOWN:
                self.selected_menu_item = (self.selected_menu_item + 1) % len(buttons)
            elif event.key == pygame.K_RETURN:
                self.handle_menu_selection()

        if event.type == pygame.MOUSEMOTION:
            mouse_pos = pygame.mouse.get_pos()
            button_rects = self.ui.draw_menu(self.screen, self.selected_menu_item)
            for i, rect in enumerate(button_rects):
                if rect.collidepoint(mouse_pos):
                    self.selected_menu_item = i

        if event.type == pygame.MOUSEBUTTONDOWN:
            self.handle_menu_selection()
    
    def handle_menu_selection(self):
        if self.selected_menu_item == 0:  # PLAY
            self.game.reset_game()
            if self.game.start_new_stage():
                self.current_scene = SCENE_GAME
            else:
                print("Error: Could not start game - no text available")
        elif self.selected_menu_item == 3:  # EXIT
            pygame.quit()
            sys.exit()
    
    def handle_game_input(self, event):
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                self.current_scene = SCENE_MENU
            elif event.unicode.isprintable():
                self.game.update_typing(event.unicode)
                # Update active key for visual feedback
                self.active_key = event.unicode.upper()
        elif event.type == pygame.KEYUP:
            self.active_key = None  # Reset active key when key is released
    
    def handle_end_input(self, event):
        if event.type == pygame.MOUSEBUTTONDOWN:
            mouse_pos = pygame.mouse.get_pos()
            restart_rect = self.ui.draw_game_over(self.screen, self.game.get_stats())
            if restart_rect.collidepoint(mouse_pos):
                self.current_scene = SCENE_MENU
    
    def run(self):
        while True:
            self.screen.fill(BLACK)
            
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()
                
                if self.current_scene == SCENE_MENU:
                    self.handle_menu_input(event)
                elif self.current_scene == SCENE_GAME:
                    self.handle_game_input(event)
                elif self.current_scene == SCENE_END:
                    self.handle_end_input(event)
            
            # Update and render current scene
            if self.current_scene == SCENE_MENU:
                self.ui.draw_menu(self.screen, self.selected_menu_item)
                
            elif self.current_scene == SCENE_GAME:
                # Update game state
                if self.game.update():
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
                self.ui.draw_game_over(self.screen, self.game.get_stats())
            
            pygame.display.flip()
            self.clock.tick(FPS)

if __name__ == "__main__":
    game = TypeFall()
    game.run()