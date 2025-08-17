from handlers import KeyboardHandlers
from pynput import keyboard
import json

class Binder:
    def __init__(self):
        self.settings_filename = 'settings.json'
        self.keyboard_bindings = {}
        self.handlers = KeyboardHandlers(self.keyboard_bindings)
    
    def __bind_keyboard_handler(self, onPressKeyHandler): 
        with keyboard.Listener(on_press=onPressKeyHandler, on_release=self.handlers.on_release_key) as listener:
            listener.join()
        
    def save_config(self):
        with open(self.settings_filename, 'w') as file:
            json.dump(self.keyboard_bindings, file)

    def load_config(self):
        try:
            with open(self.settings_filename, 'r', encoding="utf-8") as file:
                loaded = json.load(file)
                self.keyboard_bindings.clear()
                self.keyboard_bindings.update(loaded)
        
        except FileNotFoundError:
            pass

        except json.JSONDecodeError:
            pass

    def watch(self):
        self.__bind_keyboard_handler(self.handlers.on_press_key)

    def add_key(self):
        print('Just press any key to continue setup...')

        self.__bind_keyboard_handler(self.handlers.on_press_key_add)

    def edit_key(self):
        print('Just press any key to continue setup...')

        self.__bind_keyboard_handler(self.handlers.on_press_key_edit)

    def remove_key(self):
        print('Just press any key to continue setup...')

        self.__bind_keyboard_handler(self.handlers.on_press_key_delete)