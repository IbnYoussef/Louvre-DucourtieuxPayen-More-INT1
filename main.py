import time as t
from utils import *

def anim_wait(time, txt=""):
    delay = 0.15
    anim = ["◐", "◓", "◑", "◒"]
    for i in range(int((time+1)/delay)):
        print(f"{  anim[i % len(anim)] } {txt}", end="\r", flush=True)
        t.sleep(delay)
    print(" "*(len(txt)+2))

def ask(string):
    return input( f"⇒ {string}" ) 

def header(string):
    print("  ╔" + "═" * (len(string) + 2) + "╗")
    print("  ║ " + string + " ║")
    print("  ╚" + "═" * (len(string) + 2) + "╝")

def body(string):
    print(f"  {string}")

def space(n=1):
    for i in range(n):
        print()

def title():
    header("Welcome to The Louvre Mystery !")



def main():
    space(2)
    name = ""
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
    space(2)
    title()
    body(f"Dear {name}! You are invited to investigate")
    space(2)
    anim_wait(5, "Waiting...")