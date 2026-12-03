import json

def path(name):
    return f'./data/{name}.json'

def load_file(name):
    with open(name, 'r', encoding='utf-8') as f:
        content = json.load(f)
    f.close()
    return content

def write_json(data, name):
    f = open(name, 'w', encoding='utf-8')
    json.dump(data, f)
    f.close()

