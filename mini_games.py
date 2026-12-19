from utils import *

def load_puzzle(id):
    file = load_file(path('puzzles'))
    for i in range(0,len(file)):
        if file[i]['id'] == id:
            return file[i]
        break

