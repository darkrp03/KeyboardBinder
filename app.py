from binder import Binder
import sys

binder = Binder()

def config_menu():
    while True:
        print("""
------------------------
Config menu
1) Add new keyboard bind
2) Delete keyboard bind
3) Edit keyboard bind
4) Exit
------------------------
""")
    
        choice = input('Choose point: ')

        match choice:
            case "1": binder.add_key()
            case "2": binder.remove_key()
            case "3": binder.edit_key()
            case "4": break
            case _: print('Wrong option')

def run_watcher():
    print('Background watcher started!')

    binder.watch()

def main():
    try:
        binder.load_config()

        args = sys.argv
        last_arg = args[-1]

        if (last_arg == "--config"):
            config_menu()
        else:
            run_watcher()
    finally:
        binder.save_config()

if __name__ == "__main__":
    main()
