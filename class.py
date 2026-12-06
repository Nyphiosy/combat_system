import time
import random
from tools import texte

class Consumable:
    def __init__(self, nom, regen, nbu):
        self.nom = nom
        self.regen = regen
        self.nbu = nbu

class Weapons:
    def __init__(self, nom, force):
        self.nom = nom
        self.force = force

class Sort:
    def __init__(self, nom, force, nbu):
        self.nom = nom
        self.force = force
        self.nbu = nbu

class Personnage:
    def __init__(self, nom, niveau, HP_MAX, HP, force, defense, weapons, sort, consumable):
        self.nom = nom
        self.niveau = niveau
        self.HP_MAX = HP_MAX
        self.HP = HP
        self.force = force
        self.defense = defense
        self.weapons = weapons
        self.sort = sort
        self.consumable = consumable

    def usi(self, item):
        soin = min(item.regen, self.HP_MAX - self.HP)
        self.HP += soin
        item.nbu -= 1
        texte(f"Vous utilisez {item.nom} !")
        time.sleep(1)
        texte(f"+{soin} HP !")

    def use(self, sort, cible):
        degats = sort.force * random.randint(self.force, self.force * 2) / (random.randint(cible.defense, cible.defense * 2) / 2)
        degats = max(1, int(degats))
        cible.HP -= degats
        sort.nbu -= 1
        texte(f"Vous utilisez {sort.nom} !")
        time.sleep(1)
        texte(f"- {degats} HP !")
        time.sleep(1)

    def attaquer(self, cible):
        rate = random.randint(1,100)
        if rate <= 10:
            texte(f"{self.nom} attaque !")
            time.sleep(1)
            texte("Raté !")
            return
        critic = random.randint(1, 100)
        if critic <= 30:
            degats = self.weapons.force * random.randint(self.force *3, self.force * 4) / (random.randint(cible.defense, cible.defense * 2) / 2)
            degats = max(1, int(degats))
            texte(f"{self.nom} attaque !")
            time.sleep(1)
            texte("Coup critique !")
        else:
            degats = self.weapons.force * random.randint(self.force, self.force * 2) / (random.randint(cible.defense, cible.defense * 2) / 2)
            degats = max(1, int(degats))
            texte(f"{self.nom} attaque !")
        cible.HP -= degats
        time.sleep(1)
        texte(f"- {degats} HP !")

    def stat(self):
        print("")
        time.sleep(0.1)
        print(f"Nom : {self.nom}")
        time.sleep(0.1)
        print(f"Niveau : {self.niveau}")
        time.sleep(0.1)
        print(f"HP : {self.HP}/{self.HP_MAX}")
        time.sleep(0.1)
        print(f"Force : {self.force}")
        time.sleep(0.1)
        print(f"Défense : {self.defense}")
        time.sleep(0.1)
        if self.weapons is not None:
           print(f"Arme : {self.weapons.nom}")
           time.sleep(0.1)
           print(f"Force arme : {self.weapons.force}")
        else:
           print("Arme : Aucune")
        time.sleep(0.1)
        print("")
        time.sleep(0.1)
        print("[E] Retour")
        time.sleep(0.1)
        print("")
        time.sleep(0.1)
        ret = input("> ").lower()
        if ret == "e":
            return
        else:
            print("Commande introuvable !")

class Ennemy(Personnage):
    def __init__(self, nom, niveau, HP_MAX, HP, force, defense, weapons, sort, attaque):
        self.nom = nom
        self.niveau = niveau
        self.HP_MAX = HP_MAX
        self.HP = HP
        self.force = force
        self.defense = defense
        self.weapons = weapons
        self.sort = sort
        self.attaque = attaque

    def attaquer(self, cible):
        self.attaque(self, cible)

    def attaesry(self, cible):
        ch = random.randint(1, 100)
        texte(f"{self.nom} attaque !")
        time.sleep(1)
        if ch <= 10:
            texte("Raté !")
            return
        if 10 < ch <= 30:
            forces = self.sort[0]
            message = (f"{self.nom} plante ses griffes en vous !")
        elif 31 <= ch <= 60:
            forces = self.sort[1]
            message = (f"{self.nom} crache une boule de feu !")
        elif 61 <= ch <= 80:
            forces = self.sort[2]
            message = (f"{self.nom} plante ses crocs en vous !")
        elif 81 <= ch <= 85:
            forces = self.sort[3]
            message = (f"{self.nom} fend sur vous d'une force titanesque !")
        elif 86 <= ch <= 100:
            forces = self.sort[4]
            message = (f"{self.nom} plonge en vous une myriade de lame spectral !")
        degats = forces.force * random.randint(self.force, self.force * 2) / (random.randint(cible.defense, cible.defense * 2) / 2)
        degats = max(1, int(degats))
        cible.HP -= degats
        texte(message)
        time.sleep(1)
        texte(f"- {degats} HP !")

    def attagoblin(self, cible):
        ch = random.randint(1, 100)
        texte(f"{self.nom} attaque !")
        time.sleep(1)
        if ch <= 10:
            texte("Raté !")
            return
        if 10 < ch <= 50:
            forces = self.sort[0]
            message = (f"{self.nom} plante ses griffes en vous !")
        elif 51 <= ch <= 60:
            forces = self.sort[1]
            message = (f"{self.nom} vous crache dessus !")
        elif 61 <= ch <= 100:
            forces = self.sort[2]
            message = (f"{self.nom} propage une fumée toxique !")
        degats = forces.force * random.randint(self.force, self.force * 2) / (random.randint(cible.defense, cible.defense * 2) / 2)
        degats = max(1, int(degats))
        cible.HP -= degats
        texte(message)
        time.sleep(1)
        texte(f"- {degats} HP !")