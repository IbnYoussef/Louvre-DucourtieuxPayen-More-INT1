import time as t
from utils import add_to_log

def anim_wait(time, txt=""):
    bypass = True
    if bypass :
        print("")
    else:
        delay = 0.15
        anim = ["◐", "◓", "◑", "◒"]
        for i in range(int((time+1)/delay)):
            print(f"{  anim[i % len(anim)] } {txt}", end="\r", flush=True)
            t.sleep(delay)
        print(" "*(len(txt)+2))

def ask(string):
    return input( f"⇒ {string}")

def header(string):
    s = ""
    s += "╔" + "═" * (len(string) + 2) + "╗\n"
    s += "║ " + string + " ║\n"
    s += "╚" + "═" * (len(string) + 2) + "╝"
    return s

def space(n=1):
    for i in range(n):
        print()

def printlog(string):
    print(string)
    add_to_log(string)