from ui import *
import random
from characters import *
from utils import *
from clues import *
from mini_games import *
from savegame import *
from investigation import *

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
    
def _display_status(detective):
    print(header(f"Investigation status — Chapter {detective['chapter']}"))
    print(f"Detective's score: {detective['score']}")

    details = ""
    if detective['found_clues'] != []:
        for e in detective['found_clues']:
            if e == detective['found_clues'][len(detective['found_clues'])-1]:
                details += e
            else:
                details += e + ", "
    print(f"Clues found ({len(detective['found_clues'])}/{len(load_file('data/clues.json'))}): {details}")

def _collect_clue(detective, code, truth):
    available = choose_clues(truth['case_type'])
    discovered = detective['found_clues']
    if code in available and code not in discovered:
        discovered.append(code)
    detective['found_clues'] = discovered
    write_json(detective, path('detective'))
    return discovered

def start_investigation(detective):
    if check() == True:
        saved = load()
        truth = saved[2]
        context = saved[1]
        detective = saved[0]
        _display_status(detective)
    else:
        truth = _generate_game()
        context = load_file(path('savegame'))['context']
    chapter = detective['chapter']
    if chapter == 1:
        _chapter1(detective, context, truth)
        _chapter2(detective, context, truth)
        _chapter3(detective, context, truth)
        _chapter4(detective, context, truth)
    elif chapter == 2:
        _chapter2(detective, context, truth)
        _chapter3(detective, context, truth)
        _chapter4(detective, context, truth)
    elif chapter == 3:
        _chapter3(detective, context, truth)
        _chapter4(detective, context, truth)
    elif chapter == 4:
        _chapter4(detective, context, truth)

def _chapter1(detective, context, truth):
    add_to_log("Reached Chapter 1")
    print(header("CHAPTER 1 — DISCOVERY OF THE THEFT"))
    print("Paris, 8:05 a.m. A cold March night has just ended.\nThe phone rings: the director of the Louvre Museum is on the line.")
    wait(1)
    print(f"“Detective {detective['name']}, you must come immediately! Last night, the Apollo Gallery was robbed. Four major pieces have disappeared.”")
    wait(1)
    print("List of missing pieces:")
    items = load_file("data/stolen_items.json")
    total = 0
    for e in items:
        total += e['estimated_value']
        print(f" • {e['id']} — {e['name']} — display case {e['display_case']}, {e['location']} — {money(e['estimated_value'])}")
    print(f" Total estimated value: {money(total)}")
    wait(2)
    print("You reach the Apollo Gallery: four empty display cases, a disabled alarm system and staff in shock. The investigation begins.")
    detective['chapter'] = 2
    save(detective, context, truth)
    wait(1)
    press_enter()

def _chapter2(detective, context, truth):
    add_to_log("Reached Chapter 2")
    print(header("CHAPTER 2 — CRIME SCENE INSPECTION"))
    print("The scene is sealed off with police tape. You examine the display cases:")
    wait(1)
    print("the locks of V12, V14, V16 and V18 show recent micro-scratches, and the alarm system was disabled from 11:52 p.m. to 12:01 a.m.")
    wait(1)
    print("Only someone who knew the maintenance code could have done this.")
    _collect_clue(detective, 'C01', truth)
    printlog("[+ Clue C01 added to your file]")
    wait(1)
    print("The director gives you access: “Open the camera room to review last night's recordings.”")
    solved = logic_puzzle(detective)
    if solved == True:
        print('Well spotted! The light turns green.')
        add_to_log('Camera room unlocked')
    else:
        print('You failed 3 times, the door is being forced')
        add_to_log('Camera room door forced')
    wait(2)
    print("The camera room is open. The footage is being copied, analyzing it will take a few hours (it will be available in chapter 4).")
    detective['chapter'] = 3
    save(detective, context, truth)
    wait(1)
    press_enter()

def _chapter3(detective, context, truth):
    add_to_log("Reached chapter 3")
    if context == None:
        context = { "interrogated": [] }
    print(header("CHAPTER 3 — INTERROGATIONS"))
    wait(1)
    print("Seven visitors were in the museum during the night : ")
    for i in range(0,len(VISITORS)):
        print(f"  {VISITORS[i][0]} — {VISITORS[i][1]} ({VISITORS[i][2]})")
    print("Five employees were on duty : ")
    for j in range(0,len(EMPLOYEES)):
        print(f"  {EMPLOYEES[j][0]} — {EMPLOYEES[j][1]} ({EMPLOYEES[j][2]})")
    wait(1)
    print("Question the people one by one. Type a code (V01 to V07, E01 to E05), 'help' to show the list again, or 'next' to move on to the next chapter.")
    code = input("Code : ")
    while code != 'next':
        if code == 'help':
            print('Visitors: V01 to V07. Employees: E01 to E05.')
            code = input("Code : ")
        else:
            name = find_person(code)[1]
            role = find_person(code)[2]            
            print(f"You question {name}, {role} (present last night).")
            printlog(f"{name} states '{interrogate(detective, code, truth, context)}'")
            code = input("Code : ")
    if code == 'next':
        print("Before you leave the museum, a guard hands you the night log found on a USB stick in the security office.")
    _collect_clue(detective, 'C03', truth)
    printlog("[+ Clue C03 added to your file]")
    solved = keywords(detective)
    if solved == True:
        print("Correct. This detail confirms that several people were there.")
    else:
        print('The keyword was "storage"')
    add_to_log('Keyword found')
    _collect_clue(detective, 'C04', truth)
    printlog('[+ Clue C04 added to your file]')
    wait(1)
    print('By cross-checking the statements, you spot a clear contradiction.')
    _collect_clue(detective, 'C05', truth)
    printlog('[+ Clue C05 added to your file]')
    detective['chapter'] = 4
    save(detective, context, truth)
    wait(1)
    press_enter()

def _chapter4(detective, context, truth):
    print("The laboratory and the video department deliver their findings:")
    _collect_clue(detective, 'C02', truth)
    printlog('  [+ Clue C02 added to your file]')
    _collect_clue(detective, 'C06', truth)
    printlog('  [+ Clue C06 added to your file]')
    _collect_clue(detective, 'C08', truth)
    printlog('  [+ Clue C08 added to your file]')
    display_cards(detective, truth)
    print("One detail in the file bothers you. Examine the inconsistencies.")
    inconsistency(detective, truth)
    space(1)
    print("You compare each clue with everyone's schedule: the suspicion scores change.")
    new = analyze(detective, truth)
    display_scores(new)
    detective['chapter'] = 5
    save(detective, context, truth)
    wait(1)
    press_enter()