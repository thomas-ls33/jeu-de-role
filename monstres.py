import random

from personnages import Entité


class Monstre(Entité):
    def __init__(self, nom, pv, attaque, recompense):
        super().__init__(nom, pv, attaque)
        self.recompense = recompense

    def __str__(self):
        return (f"{self.nom} (PV: {self.pv}, ATQ: {self.attaque}, "
                f"récompense: {self.recompense} or)")


class Quête:
    def __init__(self, titre, monstres_a_vaincre, recompense):
        self.titre = titre
        self.monstres_a_vaincre = monstres_a_vaincre
        self.recompense = recompense
        self.vaincus = 0

    def est_terminee(self):
        return self.vaincus >= self.monstres_a_vaincre

    def progresser(self):
        self.vaincus += 1

    def __str__(self):
        return (f"Quête : {self.titre} "
                f"({self.vaincus}/{self.monstres_a_vaincre} vaincus, "
                f"récompense: {self.recompense} or)")


# Modèles de monstres : (nom, pv, attaque, récompense)
MODELES_MONSTRES = [
    ("Gobelin", 30, 5, 10),
    ("Squelette", 40, 8, 15),
    ("Orc", 60, 12, 25),
    ("Loup", 25, 7, 8),
    ("Dragon", 120, 20, 100),
]

TITRES_QUETES = [
    "Nettoyer la forêt",
    "Défendre le village",
    "Explorer la caverne",
    "Chasser la prime",
    "Repousser l'invasion",
]


def generer_monstres(nombre):
    """Génère aléatoirement 'nombre' monstres à la volée (générateur, yield)."""
    for _ in range(nombre):
        nom, pv, attaque, recompense = random.choice(MODELES_MONSTRES)
        # petite variation pour que chaque monstre soit unique
        pv_var = pv + random.randint(-5, 5)
        yield Monstre(nom, pv_var, attaque, recompense)


def generer_quetes(nombre):
    """Génère aléatoirement 'nombre' quêtes à la volée (générateur, yield)."""
    for _ in range(nombre):
        titre = random.choice(TITRES_QUETES)
        monstres_a_vaincre = random.randint(1, 4)
        recompense = monstres_a_vaincre * random.randint(20, 40)
        yield Quête(titre, monstres_a_vaincre, recompense)