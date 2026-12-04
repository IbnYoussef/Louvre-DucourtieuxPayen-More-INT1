import json
import os

def path(name):
    dir = f'./data/{name}.json'
    if os.path.exists(dir) == False:
        return "this file does not exists"
    else: 
        return dir

def load_file(name):
    with open(name, 'r', encoding='utf-8') as f:
        content = json.load(f)
    f.close()
    return content

def write_json(data, name):
    f = open(name, 'w', encoding='utf-8')
    json.dump(data, f, ensure_ascii=False, indent=4)
    f.close()
