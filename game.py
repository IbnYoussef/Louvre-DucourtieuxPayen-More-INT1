from random import *
import characters as ch
import utils as ut
from ui import *

def press_enter():
    i = input("⇒ Press enter to continue... ")

def generate_game():
    truth = {
        "main_culprit": None,
        "accomplice": None,
        "case_type": None,
        "innocent": None,
        "initial_theft_value": None,
        "base_scores": {}
    }
    case_type = random.choice(["single_thief", "thief_with_accomplice", "frame_up", "fake_theft"])
    truth["case_type"] = case_type

    if case_type != "fake_theft":
        truth["main_culprit"] = random.choice(ch.VISITORS)[0]
    
    if case_type == "thief_with_accomplice":
        truth["accomplice"] = random.choice(ch.EMPLOYEES)[0]
    elif case_type == "frame_up":
        inno = []
        for e in ch.VISITORS:
            if e[0] != truth["main_culprit"]:
                inno.append(e[0])
        truth["innocent"] = random.choice(inno)
    
    scores = {}
    for e in ch.VISITORS:
        scores[e[0]] = random.randint(5, 30)
    for e in ch.EMPLOYEES:
        scores[e[0]] = random.randint(5, 30)
    truth["base_scores"] = scores

    items = ut.load_file(ut.path('stolen_items'))
    total = 0
    for e in items:
        total += e['estimated_value']
    truth["initial_theft_value"] = total

    ut.write_json(truth, ut.path('game_truth'))
    return truth
    
def _display_status(detective, truth):
    print(header(f"Investigation status — Chapter {detective['chapter']}"))
    print(f"Detective's score: {detective['score']}")

    details = ""
    if detective['identified_suspects'] != []:
        for e in detective['identified_suspects']:
            if e == detective['identified_suspects'][len(detective['identified_suspects'])-1]:
                details += ch.CODES[e]
            else:
                details += ch.CODES[e] + ", "
    print(f"Identified suspects ({len(detective['identified_suspects'])}/{len(ut.load_file('data/visitors.json'))}): {details}")

    details = ""
    if detective['found_clues'] != []:
        for e in detective['found_clues']:
            if e == detective['found_clues'][len(detective['found_clues'])-1]:
                details += e
            else:
                details += e + ", "
    print(f"Clues found ({len(detective['found_clues'])}/{len(ut.load_file('data/clues.json'))}): {details}")


def _chapter1(detective, context, truth):
    add_to_log("Reached Chapter 1")
    print(header("CHAPTER 1 — DISCOVERY OF THE THEFT"))
    print("Paris, 8:05 a.m. A cold March night has just ended.\nThe phone rings: the director of the Louvre Museum is on the line.")
    wait(1)
    print(f"“Detective {detective['name']}, you must come immediately! Last night, the Apollo Gallerywas robbed. Four major pieces have disappeared.”")
    wait(1)
    print("List of missing pieces:")
    items = ut.load_file("data/stolen_items.json")
    total = 0
    for e in items:
        total += e['estimated_value']
        print(f" • {e['id']} — {e['name']} — display case {e['display_case']}, {e['location']} — {money(e['estimated_value'])}")
    print(f" Total estimated value: {money(total)}")
    wait(2)
    print("You reach the Apollo Gallery: four empty display cases, a disabled alarm system and staff in shock. The investigation begins.")
    wait(1)
    print("CHANGE CHAPTER !!!!!")
    press_enter()

if __name__ == '__main__':
    _chapter1(ut.load_file("data/detective.json"), ut.load_file("data/savegame.json")["context"], ut.load_file("data/game_truth.json"))