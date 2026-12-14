import random
from characters import *
from utils import *
from clues import *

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
        truth["main_culprit"] = random.choice(VISITORS)[0]
    
    if case_type == "thief_with_accomplice":
        truth["accomplice"] = random.choice(EMPLOYEES)[0]
    elif case_type == "frame_up":
        inno = []
        for e in VISITORS:
            if e[0] != truth["main_culprit"]:
                inno.append(e[0])
        truth["innocent"] = random.choice(inno)
    
    scores = {}
    for e in VISITORS:
        scores[e[0]] = random.randint(5, 30)
    for e in EMPLOYEES:
        scores[e[0]] = random.randint(5, 30)
    truth["base_scores"] = scores

    items = load_file(path('stolen_items'))
    total = 0
    for e in items:
        total += e['estimated_value']
    truth["initial_theft_value"] = total

    write_json(truth, path('game_truth'))
    return truth

def collect_clue(detective, code, truth):
    available = choose_clues(truth['case_type'])
    discovered = detective['found_clues']
    if code in available and code not in discovered:
        discovered.append(code)
    detective['found_clues'] = discovered
    write_json(detective, path('detective'))
    return discovered
