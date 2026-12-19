from characters import *
from savegame import *
import random

def find_person(code):
    if code[0] == 'V':
        for i in range(0,len(VISITORS)):
            if VISITORS[i][0] == code:
                return VISITORS[i]
    elif code[0] == 'E':
        for i in range(0,len(EMPLOYEES)):
            if EMPLOYEES[i][0] == code:
                return EMPLOYEES[i]
    else:
        return (None, None, None)

def interrogate(detective, code, truth, context):
    testimonies = load_file(path('testimonies'))
    for i in range(0,len(testimonies)):
        if testimonies[i]['code'] == code:
            person = testimonies[i]

    if person['code'] == truth['main_culprit'] or person['code'] == truth['accomplice']:
        testimony = random.choice(person['guilty'])
    else:
        testimony = random.choice(person['innocent'])

    if type(context["context"]["interrogated"]) != list:
        context["context"]["interrogated"] = []

    if code not in context["context"]["interrogated"]:
        context['context']['interrogated'].append(code)

    if len(context["context"]["interrogated"]) <= 1:
        detective['score'] += 5

    if code in VISITORS and code not in detective['identified_suspects']:
        detective['identified_suspects'].append(code)

    save(detective, context, truth)
    return testimony