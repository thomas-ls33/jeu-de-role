class ArmeCasseeError(Exception):
    pass


class Entité:
    def __init__(self, nom, pv, attaque):
        self.nom = nom
        self.pv = pv
        self.attaque = attaque

    def est_vivant(self):
        return self.pv > 0

    def subir_degats(self, degats):
        self.pv -= degats
        if self.pv < 0:
            self.pv = 0

    def __str__(self):
        return f"{self.nom} (PV: {self.pv}, ATQ: {self.attaque})"


class Objet:
    def __init__(self, nom, type_objet, effet):
        self.nom = nom
        self.type_objet = type_objet
        self.effet = effet
        self.casse = False

    def __str__(self):
        état = "cassé" if self.casse else "intact"
        return f"{self.nom} ({self.type_objet}, effet: {self.effet}, {état})"


class Personnage(Entité):
    def __init__(self, nom, pv, attaque):
        super().__init__(nom, pv, attaque)
        self.inventaire = []
        self.arme = None
        self.or_ = 0

    def ajouter_objet(self, objet):
        self.inventaire.append(objet)

    def equiper(self, objet):
        if objet.type_objet != "arme":
            raise ValueError(f"{objet.nom} n'est pas une arme.")
        self.arme = objet

    def attaquer(self, cible):
        if self.arme is None:
            raise ArmeCasseeError(f"{self.nom} n'a pas d'arme équipée !")
        if self.arme.casse:
            raise ArmeCasseeError(f"L'arme {self.arme.nom} est cassée !")
        degats = self.attaque + self.arme.effet
        cible.subir_degats(degats)
        return degats

    def utiliser_objet(self, objet):
        if objet not in self.inventaire:
            raise ValueError(f"{objet.nom} n'est pas dans l'inventaire.")
        if objet.type_objet == "potion":
            self.pv += objet.effet
            self.inventaire.remove(objet)
            return f"{self.nom} récupère {objet.effet} PV."
        raise ValueError(f"{objet.nom} ne peut pas être utilisé ainsi.")

    def __str__(self):
        arme = self.arme.nom if self.arme else "aucune"
        return f"{self.nom} (PV: {self.pv}, ATQ: {self.attaque}, arme: {arme})"