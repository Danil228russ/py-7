import random

def random_line():
    try:
        with open('lines.txt', 'r', encoding='utf-8') as f:
            lines = f.readlines()
        if lines:
            print(random.choice(lines).strip())
    except FileNotFoundError:
        pass  

random_line()