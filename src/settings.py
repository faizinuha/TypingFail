import json
import os
from src.constants import DEFAULT_SETTINGS

class Settings:
    def __init__(self):
        self.settings_file = "data/settings.json"
        self.current_settings = self.load_settings()
        
    def load_settings(self):
        try:
            if os.path.exists(self.settings_file):
                with open(self.settings_file, 'r', encoding='utf-8') as f:
                    return json.load(f)
            return DEFAULT_SETTINGS.copy()
        except:
            return DEFAULT_SETTINGS.copy()
    
    def save_settings(self):
        os.makedirs(os.path.dirname(self.settings_file), exist_ok=True)
        with open(self.settings_file, 'w', encoding='utf-8') as f:
            json.dump(self.current_settings, f, indent=2)
    
    def get_setting(self, key):
        return self.current_settings.get(key, DEFAULT_SETTINGS.get(key))
    
    def update_setting(self, key, value):
        self.current_settings[key] = value
        self.save_settings()
        
    def get_time_limit(self):
        return self.current_settings.get('time_limit', 60)
    
    def get_keyboard_sound(self):
        return self.current_settings.get('keyboard_sound', 'soft')
    
    def get_language(self):
        return self.current_settings.get('language', 'id')