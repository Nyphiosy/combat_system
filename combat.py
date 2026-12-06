import time
import random
from classes import Personnage, Ennemy, Consumable, Weapons, Sort
from tools import texte

# sorts

fireball = Sort("Fireball", 18, None)

griffe = Sort("Griffe", 12, None)

croc = Sort("Croc", 15, None)

plongee = Sort("Plongée", 20, None)

lame = Sort("Lame", 22, None)

crachat = Sort("Crachat", 8, None)

fumee = Sort("Fumée", 15, None)

feu = Sort("Feu", 15, 10)

lames = Sort("Lames", 18, 5)

explosion = Sort("Explosion", 25, 2)

# armes

excalibur = Weapons("Excalibur", 12)

# items d'Esry

pomme = Consumable("Pomme", 200, 3)

tarte = Consumable("Tarte", 300, 1)

# personnages

Elden = Personnage("Elden", 12, 800, 800, 15, 7, excalibur, [feu, lames, explosion], [pomme, tarte])

Esry = Ennemy("Esry", 15, 800, 800, 15, 8, None, [griffe, fireball, croc, plongee, lame], Ennemy.attaesry)

Goblin = Ennemy("Goblin", 6, 300, 300, 6, 3, None, [griffe, crachat, fumee], Ennemy.attagoblin)

def combat(joueur, ennemy):
    while ennemy.HP > 0:
        if joueur.HP <= 0:
            break
        print("-"*33)
        time.sleep(0.1)
        print("|", ennemy.nom.center(29), "|")
        time.sleep(0.1)
        print("-"*33)
        print("|", f"LV {ennemy.niveau}".ljust(29), "|")
        time.sleep(0.1)
        print("|", f"HP {ennemy.HP}".ljust(29), "|")
        time.sleep(0.1)
        print("-"*33)
        print("|" + " " * 31 + "|")
        time.sleep(0.1)
        print("|" + " " * 31 + "|")
        time.sleep(0.1)
        print("-"*33)
        time.sleep(0.1)
        print("|", f"HP {joueur.HP} LV {joueur.niveau}".ljust(29), "|")
        time.sleep(0.1)
        print("-"*33)
        time.sleep(0.1)
        print("")
        time.sleep(0.1)
        print("[A] Attaquer")
        time.sleep(0.1)
        print("[B] Magie")
        time.sleep(0.1)
        print("[C] Items")
        time.sleep(0.1)
        print("[D] Statistiques")
        time.sleep(0.1)
        print("[E] Fuir")
        time.sleep(0.1)
        print("")
        time.sleep(0.1)
        dmd = input("> ").lower()
        if dmd == "a":
            joueur.attaquer(ennemy)
            if ennemy.HP <= 0:
                time.sleep(1)
                break
            time.sleep(1)
            ennemy.attaquer(joueur)
            time.sleep(1)
            continue
        elif dmd == "b":
            for a, spell in enumerate(joueur.sort, start=1):
                texte(f"[{a}] {spell.nom} \treste {spell.nbu}")
            texte("[E] Retour")
            texte("")
            texte("Que voulez-vous utiliser ?")
            print("")
            use = input("> ").lower()

            if use == "e":
                continue

            if use.isdigit():
                use = int(use)
                if 1 <= use <= len(joueur.sort):
                    sor = joueur.sort[use - 1]
                    if sor.nbu <= 0:
                        texte("Vous êtes à court d'utilisation !")
                        continue
                    joueur.use(sor, ennemy)
                    if ennemy.HP <= 0:
                        break
                    ennemy.attaquer(joueur)
                else:
                    texte("Commande introuvable !")
                    continue
            else:
                texte("Commande introuvable !")
                continue
        elif dmd == "c":
            for b, items in enumerate(joueur.consumable, start=1):
                texte(f"[{b}] {items.nom}\treste {items.nbu}")
            texte("[E] Retour")
            texte("")
            texte("Que voulez-vous utiliser ?")
            print("")
            usi = input("> ").lower()
                
            if usi == "e":
                continue
                
            if usi.isdigit():
                usi = int(usi)
                if 1 <= usi <= len(joueur.consumable):
                    soi = joueur.consumable[usi - 1]
                    if soi.nbu <= 0:
                        texte("Vous êtes à court !")
                        continue
                    joueur.usi(soi)
                    ennemy.attaquer(joueur)
                else:
                    texte("Commande introuvable !")
                    continue
            else:
                texte("Commande introuvable !")
                continue
        elif dmd == "d":
            joueur.stat()
        elif dmd == "e":
            texte("Vous fuyez !")
            time.sleep(1)
            break
        else:
            texte("Commande introuvable !")
            time.sleep(1)
            continue

    if joueur.HP <= 0:
        texte(f"Vous êtes vaincu par {ennemy.nom}!")
    elif ennemy.HP <= 0:
        texte(f"Félicitation, vous avez vaincu {ennemy.nom} !")

combat(Elden, Goblin)