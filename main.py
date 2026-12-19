from ui import *
from utils import *

def title():
    print(header("Welcome to The Louvre Mystery !"))
    print("Best text-based detective game in Python")

def main():
    print()
    name = input("Enter your detective name : ")
    while name == "":
        name = input("Enter your detective name : ")

    detective = {
        "name": name,
        "chapter": 1,
        "score": 0,
        "identified_suspects": [],
        "found_clues": []
    }
    write_json(detective, path('detective'))
    print()
    title()
    print(f"Dear {name}! You are invited to investigate")
    print()
    wait(5, "...")
    return detective
