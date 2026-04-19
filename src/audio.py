import pygame
from src.constants import MUSIC_PATH


class AudioManager:
    def __init__(self):
        try:
            pygame.mixer.init()
            self.mixer_ready = True
        except pygame.error as e:
            print(f"Warning: Audio mixer could not be initialized: {e}")
            self.mixer_ready = False

        self.sounds = {}
        self.music_volume = 0.3
        self.load_sounds()

    def load_sounds(self):
        if not self.mixer_ready:
            return
        try:
            pygame.mixer.music.load(MUSIC_PATH)
            pygame.mixer.music.set_volume(self.music_volume)
            pygame.mixer.music.play(-1)  # -1 means loop indefinitely
        except pygame.error as e:
            print(f"Warning: Music could not be loaded: {e}")

    def play_sound(self, sound_name):
        sound = self.sounds.get(sound_name)
        if sound is not None:
            try:
                sound.play()
            except pygame.error:
                pass

    def set_volume(self, volume):
        self.music_volume = max(0.0, min(1.0, volume))
        if not self.mixer_ready:
            return
        try:
            pygame.mixer.music.set_volume(self.music_volume)
        except pygame.error:
            pass

    def stop_all(self):
        if not self.mixer_ready:
            return
        try:
            pygame.mixer.stop()
            pygame.mixer.music.stop()
        except pygame.error:
            pass
