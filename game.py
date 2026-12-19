import random
from characters import *
from utils import *
from clues import *
from mini_games import *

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

def chapter_2(detective, context, truth):
    print("The scene is sealed off with police tape. You examine the display cases:")
    print("the locks of V12, V14, V16 and V18 show recent micro-scratches, and the alarm system was disabled from 11:52 p.m. to 12:01 a.m.")
    print("Only someone who knew the maintenance code could have done this.")
    collect_clue(detective, 'C01', truth)
    print("[+ Clue C01 added to your file]")
    print("The director gives you access: “Open the camera room to review last night's recordings.”")
    game = load_puzzle('P01')
    print(game['title'])
    print(game['question'])
    attempt = int(input("Code (3 digits) : "))
    while attempt != game['answer']:
        print(game['hint'])
        attempt = int(input("Code (3 digits) : "))
    if attempt == game['answer']:
        print('Well spotted! The light turns green.')
    print("The camera room is open. The footage is being copied, analyzing it will take a few hours (it will be available in chapter 4).")
    detective['chapter'] = 3
    press_enter()
    ## à finir avant le 20 ta grand mère

