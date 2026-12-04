import time
from utils import *

def check():
    file = path('savegame')
    if file == "this file does not exists":
        return False
    else:
        save = load_file(file)
        if save and save['detective'] and save['context'] and save['truth']:
            return True
        else:
            return False

def load():
    file = path('savegame')
    if file == "this file does not exists":
        return False
    else:
        game = load_file(file)
        data = ()
        data += ({ "detective": game['detective'] },)
        data += ({ "context": game['context'] },)
        data += ({ "truth": game['truth'] },)
        return data

def save(detective, context, truth):
    file = path('savegame')
    timestamp = time.strftime("%d/%m/%Y %H:%M:%S")
    data = { "detective": detective, "context": context, "truth": truth, "saved_at": timestamp }
    write_json(data, file)
    return "Your game has been saved !"

def erase():
    file = path('savegame')
    data = { "detective": None, "context": None, "truth": None, "saved_at": None }
    write_json(data, file)
    return "Ready for a new game !"