import json

with open ('./data/visitors.json', 'r', encoding='utf-8') as f1:
    visitors = json.load(f1)
with open ('./data/employees.json', 'r', encoding='utf-8') as f2:
    employees = json.load(f2)

def read_characters(file):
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

VISITORS = read_characters(visitors)
EMPLOYEES = read_characters(employees)
CODES = get_codes(VISITORS) | get_codes(EMPLOYEES)


