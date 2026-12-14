import random
from characters import VISITORS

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