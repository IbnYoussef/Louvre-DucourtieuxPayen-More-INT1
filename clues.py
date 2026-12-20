import random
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

def _targets(role, truth):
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
    for a in range(0,len(clues)):
        if info[a]['id'] in range(0, len(clues)):
            suspects = _targets(info[a]['role'], truth)
            for i in suspects['implicated']:
                scores[i] += 15
            for c in suspects['cleared']:
                scores[c] -= 20
        for j in scores:
            if scores[j] >= 70:
                hypotheses[j] = "Highly suspicious"
            elif 45 <= scores[j] < 70:
                hypotheses[j] = "suspicious"
            elif 0 < scores[j] <= 10:
                hypotheses[j] = "practically cleared"
            elif scores[j] < 0 or scores[j] > 100:
                print("Invalid Score")
    detective['hypotheses'] = hypotheses
    write_json(detective, path('detective'))
    print(hypotheses)
    return scores

def found_cards(detective, truth):
    clues = load_file("data/clues.json")
    found = detective["found_clues"]
    enrich = []
    for e in clues:
        if e['id'] in found:
            datas = _targets(e['role'], truth)
            e['cleared'] = datas['cleared']
            e['implicated'] = datas['implicated']
            enrich.append(e)
    return enrich

def display_cards(detective, truth):
    found = found_cards(detective, truth)
    print(found)
    print("DISCOVERED CLUES:")
    for e in found:
        print(f" • {e['id']} - {e['title']}")
        if e['implicated'] != []:
            txt = ""
            for k in e['implicated']:
                pers = find_person(k)
                txt += f"{pers[1]} ({pers[2]})"
            print(f"   ↳ Implicating : {txt}")
        if e['cleared'] != []:
            txt = ""
            for k in e['cleared']:
                pers = find_person(k)
                txt += f"{pers[1]} ({pers[2]})"
            print(f"   ↳ Clearing : {txt}")

def display_scores(scores):
    print(scores)
    sort = []
    for e in scores:
        done = False
        i = 0
        for s in sort:
            if scores[e]>s['score']:
                sort.insert(i, {'id': e, 'score': scores[e]})
                done = True
                break
            i += 1
        if not done:
            sort.append({'id': e, 'score': scores[e]})
    print('SUSPECTS RANKING:')
    for e in sort:
        print(f" • {find_person(e['id'])[1]} ({find_person(e['id'])[2]}) : {e['score']}/100")


#display_cards(load_file('data/detective.json'),load_file('data/game_truth.json'))
display_scores(load_file('data/game_truth.json')['base_scores'])