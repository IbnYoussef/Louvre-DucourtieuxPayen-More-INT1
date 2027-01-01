from utils import *
from ui import *

def load_puzzle(id):
    file = load_file(path('puzzles'))
    for i in range(0,len(file)):
        if file[i]['id'] == id:
            return file[i]

def normalize(text):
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
    game = load_puzzle('P01')
    print(game['title'])
    wait(1)
    print(game['question'])
    wait(1)
    attempt = input("Code (3 digits) : ")
    for nb in range(0,3):
        if attempt == game['answer']:
            detective['score'] += 10
            return True
        else:
            if nb < 2:
                print(f"Code Rejected ({2-nb} attempt(s) left). Hint: {game['hint']}")
                attempt = input("Code (3 digits) : ")
    detective['score'] -= 10
    return False

def keywords(detective):
    game = load_puzzle('P02')
    wait(1)
    print(game['title'])
    wait(1)
    print(game['text'])
    attempt = input("Which keyword appears most often in this log? ")
    for nb in range(0,3):
        if normalize(attempt) == game['answer']:
            detective['score'] += 10
            return True
        else:
            if nb < 2:
                print(f"Wrong keyword ({2-nb} attempt(s) left). Hint: {game['hint']}")
                detective['score'] -= 2
                attempt = input("Which keyword appears most often in this log? ")
    return False

def inconsistency(detective, truth):
    game = load_puzzle('P03')
    wait(1)
    print(f"--- {game['title']} ---")
    wait(1)
    for e in game['versions']:
        if e['type'] == truth['case_type']:
            print(e['question'])
            for c in e['choices']:
                print(f"{c}. {e['choices'][c]}")
            attempts = 3
            while attempts != 0:
                answer = normalize(ask("Your choice (A, B or C): "))
                if answer in ['a', 'b', 'c']:
                    if answer == normalize(e['correct_answer']):
                        detective['score'] += 10
                        print("Inconsistency identified: you now know how to interpret these elements.")
                        return True
                    else:
                        detective['score'] -= 3
                        attempts -= 1
                        print("Wrong answer...")
            print(f"The correct answer was : {e['correct_answer']}")
            return False
    return False                    