import json
from utils import load_file, path

visitors = load_file(path('visitors'))
employees = load_file(path('employees'))

def _read_characters(file):
    characters = ()
    for i in range(0,len(file)):
        perso = ()
        perso += (file[i]['code'],)
        perso += (file[i]['name'],)
        perso += (file[i]['role'],)
        characters += perso,
    return characters

def get_codes(list):
    codes = {}
    for j in range(0,len(list)):
        codes[list[j][0]] = list[j][1]
    return codes

VISITORS = _read_characters(visitors)
EMPLOYEES = _read_characters(employees)
CODES = get_codes(VISITORS) | get_codes(EMPLOYEES)


