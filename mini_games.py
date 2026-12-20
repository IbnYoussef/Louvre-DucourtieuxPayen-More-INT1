from utils import *
from ui import *

def _load_puzzle(id):
    file = load_file(path('puzzles'))
    for i in range(0,len(file)):
        if file[i]['id'] == id:
            return file[i]

def _normalize(text):
    text = text.lower()
    text = text.replace("à", "a").replace("á", "a").replace("â", "a").replace("ã", "a").replace("ä", "a").replace("å", "a")
    text = text.replace("ç", "c")
    text = text.replace("è", "e").replace("é", "e").replace("ê", "e").replace("ë", "e")
    text = text.replace("ì", "i").replace("í", "i").replace("î", "i").replace("ï", "i")
    text = text.replace("ñ", "n")
    text = text.replace("ò", "o").replace("ó", "o").replace("ô", "o").replace("õ", "o").replace("ö", "o")
    text = text.replace("ù", "u").replace("ú", "u").replace("û", "u").replace("ü", "u")
    text = text.replace("ý", "y").replace("ÿ", "y")
    return text

def logic_puzzle(detective):
    game = _load_puzzle('P01')
    print(game['title'])
    wait(1)
    print(game['question'])
    nb = 0
    wait(1)
    attempt = input("Code (3 digits) : ")
    if attempt == game['answer']:
        detective['score'] += 10
        return True
    while attempt != game['answer'] and nb < 3:
        print(game['hint'])
        nb += 1
        attempt = input("Code (3 digits) : ")
    if nb == 3:
        detective['score'] -= 10
        return False

def keywords(detective):
    game = _load_puzzle('P02')
    wait(1)
    print(game['title'])
    wait(1)
    print(game['text'])
    nb = 3
    attempt = input("Which keyword appears most often in this log? ")
    while _normalize(attempt) != game['answer'] and nb < 3:
        print(f"Wrong keyord. Hint: {game['hint']}")
        detective['score'] -= 2
        nb += 1
        attempt = input("Which keyword appears most often in this log? ")
    if _normalize(attempt) == game['answer']:
        detective['score'] += 10
        return True
    if nb == 3:
        return False