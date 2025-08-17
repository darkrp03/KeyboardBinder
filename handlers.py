import threading
from pynput import keyboard

class KeyboardHandlers:
    def __init__(self, keyboard_bindings):
        self.key_pressed = False
        self.kb_controller = keyboard.Controller()
        self.keyboard_bindings = keyboard_bindings

    def __type_text(self, text):
        self.key_pressed = True
        self.kb_controller.type(text)
        self.key_pressed = False    
    
    def __get_formatted_key(self, key):
        try:
            key_name = key.char
        except AttributeError:
            key_name = str(key).replace("Key.", "")
        
        return key_name
    
    def on_press_key_add(self, key):
        formatted_key = self.__get_formatted_key(key)
        
        command = input('Now write the command that will trigger when key is pressed\n\n')
        self.keyboard_bindings[formatted_key] = command

        print(f'The key {formatted_key} was successfully added.')

        return False
    
    def on_press_key_delete(self, key):
        print(self.keyboard_bindings)

        formatted_key = self.__get_formatted_key(key)
        exist_item = self.keyboard_bindings.get(formatted_key)

        if (exist_item is None):
            print('The key was not found!')

            return False
        
        self.keyboard_bindings.__delitem__(formatted_key)

        print(f'The key {formatted_key} was successfully deleted.')

        return False

    def on_press_key_edit(self, key):
        formatted_key = self.__get_formatted_key(key)
        command = self.keyboard_bindings.get(formatted_key)

        if (command is None):
            print('The key was not found!')

            return False
        
        newCommand = input('Now write a new command\n\n')
        self.keyboard_bindings[formatted_key] = newCommand

        print(f'The key {formatted_key} was successfully edited.')

        return False

    def on_press_key(self, key):
        try:
            key_name = key.char
        except AttributeError:
            key_name = str(key).replace("Key.", "")

        command = self.keyboard_bindings.get(key_name)

        if (command is None):
            return

        if self.key_pressed == False:
            threading.Thread(target=self.__type_text, args=(command,), daemon=True).start()

    def on_release_key(self, key):
        if key == keyboard.Key.esc:
            return False