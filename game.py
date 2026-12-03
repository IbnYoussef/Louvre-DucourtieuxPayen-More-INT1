from random import *

def press_enter():
    i = input("⇒ Press enter to continue... ")

def _generate_game():
    truth = {
        "main_culprit": None,
        "accomplice": None,
        "case_type": None,
        "innocent": None,
        "initial_theft_value": None,
        "base_scores": {}
    }
    cases = ["single_thief", "thief_with_accomplice", "frame_up", "fake_theft"]
    case_type = choice(cases)
    if case_type != "fake_theft":
        main_culprit = choice()
_generate_game()