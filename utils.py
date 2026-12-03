import datetime

def add_to_log(message):
    with open("data/investigation_log.txt", "a") as logs:
        string = f"[{datetime.datetime.now()}] {message} \n"
        logs.write(string)

def replace_report(content):
    with open("data/final_report.txt", "w") as f:
        f.write(content)

def sort_scores(scores:dict):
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