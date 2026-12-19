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
    if code == "help":
        return CODES
    else:
        testimonies = load_file(path('testimonies'))
        for i in range(0,len(testimonies)):
            if testimonies[i]['code'] == code:
                person = testimonies[i]
        reverse = random.randint(1,10)
        if reverse > 3:
            if person['code'] == truth['main_culprit'] or person['code'] == truth['accomplice']:
                testimony = random.choice(person['guilty'])
            else:
                testimony = random.choice(person['innocent'])
        elif reverse <= 3:
            if person['code'] == truth['main_culprit'] or person['code'] == truth['accomplice']:
                testimony = random.choice(person['innocent'])
            else:
                testimony = random.choice(person['guilty'])
        if context == None:
            context = { "interrogated": [] }
        if code not in context["interrogated"]:
            context['interrogated'].append(code)
        if len(context["interrogated"]) <= 1:
            detective['score'] += 5
        for v in range(0,len(VISITORS)):
            if VISITORS[v][0] == code and code not in detective['identified_suspects']:
                detective['identified_suspects'].append(code)
        write_json(detective, path('detective'))
        save(detective, context, truth)
        return testimony