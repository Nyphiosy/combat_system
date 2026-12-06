import time

def texte(message):
    for lettre in message:
        print(lettre, end="", flush=True)
        time.sleep(0.05)
    print()