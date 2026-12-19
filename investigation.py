from characters import *

def find_person(code):
    if code[0] == 'V':
        for i in range(0,len(VISITORS)):
            if VISITORS[i][0] == code:
                return VISITORS[i]
    elif code[0] == 'E':
        for i in range(0,len(EMPLOYEES)):
            if EMPLOYEES[i][0] == code:
                return EMPLOYEES[i]
    else:
        return (None, None, None)

    