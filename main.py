from ui import *
from utils import *
import game

def title():
    print(header("Welcome to The Louvre Mystery !"))
    print("Best text-based detective game in Python")

def main():
    space(1)
    name = ask("Enter your detective name : ")
    while name == "":
        name = ask("Enter your detective name : ")

    detective = {
        "name": name,
        "chapter": 1,
        "score": 0,
        "identified_suspects": [],
        "found_clues": []
    }
    write_json(detective, path('detective'))
    space(1)
    title()
    print(f"Dear {name}! You are invited to investigate")
    space(1)
    wait(3, "...")
    game.start_investigation(detective)

if __name__ == '__main__':
    main()