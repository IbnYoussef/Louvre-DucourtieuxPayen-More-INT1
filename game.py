from random import *
import characters as ch
import utils as ut
from main import *

def press_enter():
    i = input("⇒ Press enter to continue... ")

def _generate_game():
    truth = {
        "main_culprit": None,
        "accomplice": None,
        "case_type": None,
        "innocent": None,
        "initial_theft_value": None,
        "base_scores": {}
    }
    case_type = choice(["single_thief", "thief_with_accomplice", "frame_up", "fake_theft"])
    case_type = "frame_up"
    truth["case_type"] = case_type

    if case_type != "fake_theft":
        truth["main_culprit"] = choice(ch.VISITORS)[0]
    if case_type == "thief_with_accomplice":
        truth["accomplice"] = choice(ch.EMPLOYEES)[0]
    elif case_type == "frame_up":
        inno = []
        for e in ch.VISITORS:
            if e[0] != truth["main_culprit"]:
                inno.append(e[0])
        truth["innocent"] = choice(inno)
    
    scores = {}
    for e in ch.VISITORS:
        scores[e[0]] = randint(5, 30)
    for e in ch.EMPLOYEES:
        scores[e[0]] = randint(5, 30)
    truth["base_scores"] = scores

    items = ut.load_file("data/stolen_items.json")
    total = 0
    for e in items:
        total += e['estimated_value']
    truth["initial_theft_value"] = total

    ut.write_json(truth, "data/game_truth.json")
    return truth
    
def _display_status(detective, truth):
    header(f"Investigation status — Chapter {detective['chapter']}")
    body(f"Detective's score: {detective['score']}")

    details = ""
    if detective['identified_suspects'] != []:
        for e in detective['identified_suspects']:
            if e == detective['identified_suspects'][len(detective['identified_suspects'])-1]:
                details += ch.CODES[e]
            else:
                details += ch.CODES[e] + ", "
    body(f"Identified suspects ({len(detective['identified_suspects'])}/{len(ut.load_file('data/visitors.json'))}): {details}")

    details = ""
    if detective['found_clues'] != []:
        for e in detective['found_clues']:
            if e == detective['found_clues'][len(detective['found_clues'])-1]:
                details += e
            else:
                details += e + ", "
    body(f"Clues found ({len(detective['found_clues'])}/{len(ut.load_file('data/clues.json'))}): {details}")


def _chapter1(detective, context, truth):
    print(context)

if __name__ == '__main__':
    _chapter1(ut.load_file("data/detective.json"), ut.load_file("data/savegame.json")["context"], ut.load_file("data/game_truth.json"))