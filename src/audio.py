import pygame
from src.constants import *

class AudioManager:
    def __init__(self):
        pygame.mixer.init()
        self.sounds = {}
        self.music_volume = 0.3
        self.load_sounds()
        
    def load_sounds(self):
        # Load background music
        try:
            pygame.mixer.music.load("assets/Music.mp3")
            pygame.mixer.music.set_volume(self.music_volume)
            pygame.mixer.music.play(-1)  # -1 means loop indefinitely
        except Exception as e:
            print(f"Warning: Music could not be loaded: {e}")
    
    def play_sound(self, sound_name):
        # Since we're not using sound effects anymore, this is just a placeholder
        pass
            
    def set_volume(self, volume):
        self.music_volume = max(0.0, min(1.0, volume))
        try:
            pygame.mixer.music.set_volume(self.music_volume)
        except:
            pass
    
    def stop_all(self):
        try:
            pygame.mixer.music.stop()
        except:
            pass
    
    def play_sound(self, sound_name):
        if sound_name in self.sounds:
            self.sounds[sound_name].play()
    
    def stop_all(self):
        pygame.mixer.stop()
        pygame.mixer.music.stop()