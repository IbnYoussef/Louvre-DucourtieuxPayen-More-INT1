import random
from characters import VISITORS, CODES
from utils import *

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
    if role == 'alarm_bypass' or role == 'contradictory_testimony':
        if truth['accomplice'] == None:
            implicated.append(truth['main_culprit'])
        else:
            implicated.append(truth['accomplice'])
    elif role == 'glove_prints' or role == 'timeline_gap':
        implicated.append(truth['main_culprit'])
    elif role == 'camera_footage':
        if truth['case_type'] == 'frame_up':
            implicated.append(truth['innocent'])
        else:
            implicated.append(truth['main_culprit'])
    elif role == 'frame_up':
        implicated.append(truth['innocent'])
    elif role == 'fake_theft':
        for i in range(0,len(VISITORS)):
            cleared.append(VISITORS[i][0])
    elif role == 'solid_alibi':
        for i in range(0,len(VISITORS)):
            if VISITORS[i][0] != truth['main_culprit'] and VISITORS[i][0] != truth['innocent']:
                cleared.append(VISITORS[i][0])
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
            suspects = targets(info[a]['role'], truth)
            for i in suspects['implicated']:
                scores[s] += 15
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
    write_json(detective, './test_files/detective.json')
    print(hypotheses)
    return scores