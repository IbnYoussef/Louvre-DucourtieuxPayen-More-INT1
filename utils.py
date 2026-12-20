import time
import json
import os

def add_to_log(message):
    with open("data/investigation_log.txt", "a", encoding="utf-8") as logs:
        string = f"{time.strftime('%d/%m/%Y %H:%M:%S')} {message}\n"
        logs.write(string)

def replace_report(content):
    with open("data/final_report.txt", "w", encoding="utf-8") as f:
        f.write(content)
    f.close()

def sort_scores(scores: dict):
    keys = scores.keys()
    array = []
    for e in keys:
        array.append((e, scores[e]))
    for i in range(len(array)):
        for j in range(i+1, len(array)):
            if array[j][1] > array[i][1]:
                t = array[i]
                array[i] = array[j]
                array[j] = t
    return array

def path(name):
    return f'./data/{name}.json'

def load_file(name):
    if os.path.exists(name) == False:
        return "this file does not exist"
    else:
        with open(name, 'r', encoding='utf-8') as f:
            content = json.load(f)
        f.close()
        return content

def write_json(data, name):
    f = open(name, 'w', encoding='utf-8')
    json.dump(data, f, ensure_ascii=False, indent=4)
    f.close()
