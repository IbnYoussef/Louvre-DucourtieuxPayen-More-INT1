from characters import *
from utils import *
from investigation import find_person

def choose_clues(case):
    clues = []
    if case == 'fake_theft':
        clues = ['C01', 'C07', 'C09', 'C10']
    elif case == 'frame_up':
        clues = ['C08']
    else:
        clues = ['C01', 'C02', 'C03', 'C04', 'C05', 'C06', 'C07']
    return clues

def targets(role, truth):
    implicated = []
    cleared = []

    def add_implicated(code):
        if code is not None:
            implicated.append(code)

    if role in ('alarm_bypass', 'contradictory_testimony'):
        if truth['accomplice'] is not None:
            add_implicated(truth['accomplice'])
        else:
            add_implicated(truth['main_culprit'])
    elif role in ('glove_prints', 'timeline_gap'):
        add_implicated(truth['main_culprit'])
    elif role == 'camera_footage':
        if truth['case_type'] == 'frame_up':
            add_implicated(truth['innocent'])
        else:
            add_implicated(truth['main_culprit'])
    elif role == 'frame_up':
        add_implicated(truth['innocent'])
    elif role == 'fake_theft':
        for visitor in VISITORS:
            cleared.append(visitor[0])
    elif role == 'solid_alibi':
        for visitor in VISITORS:
            if visitor[0] != truth['main_culprit'] and visitor[0] != truth['innocent']:
                cleared.append(visitor[0])
    return { 
        "cleared": cleared, 
        "implicated": implicated 
        }

def analyze(detective, truth):
    scores = truth['base_scores']
    clues = detective['found_clues']
    info = load_file(path('clues'))
    hypotheses = {}
    for a in range(0,len(info)):
        if info[a]['id'] in clues:
            suspects = targets(info[a]['role'], truth)
            for i in suspects['implicated']:
                scores[i] += 15
            for c in suspects['cleared']:
                scores[c] -= 20
        for j in scores:
            if scores[j] >= 70:
                hypotheses[j] = "Highly suspicious"
            elif 45 <= scores[j] < 70:
                hypotheses[j] = "Suspicious"
            elif 0 < scores[j] <= 10:
                hypotheses[j] = "Practically cleared"
            elif scores[j] < 0 or scores[j] > 100:
                print("Invalid Score")
    detective['hypotheses'] = hypotheses
    write_json(detective, path('detective'))
    return scores

def found_cards(detective, truth):
    clues = load_file("data/clues.json")
    found = detective["found_clues"]
    enrich = []
    for e in clues:
        if e['id'] in found:
            datas = targets(e['role'], truth)
            e['cleared'] = datas['cleared']
            e['implicated'] = datas['implicated']
            enrich.append(e)
    return enrich

def display_cards(detective, truth):
    found = found_cards(detective, truth)
    for card in found:
        print(f" ◈ {card['title']}")
        print(f" {card['text']}")

def display_scores(scores):
    ranked = sort_scores(scores)
    print("--- Suspicion scores (out of 100) ---")
    first = True
    for item in ranked:
        code = item[0]
        score = item[1]
        person = find_person(code)
        if person[1] is not None:
            name = person[1]
        else:
            name = code
        if first:
            print(f"  {name:<24} {score} ◄")
            first = False
        else:
            print(f"  {name:<24} {score}")