import json
import os


class Sauvegarde:
    def __init__(self, fichier):
        self.fichier = fichier
        self.donnees = {}

    def __enter__(self):
        # Si le fichier existe, on charge son contenu
        if os.path.exists(self.fichier):
            with open(self.fichier, "r", encoding="utf-8") as f:
                self.donnees = json.load(f)
        return self

    def __exit__(self, *args):
        # À la sortie du bloc, on écrit les données dans le fichier
        with open(self.fichier, "w", encoding="utf-8") as f:
            json.dump(self.donnees, f, ensure_ascii=False, indent=4)

    def sauver_partie(self, personnage, quete):
        self.donnees = {
            "nom": personnage.nom,
            "pv": personnage.pv,
            "or": getattr(personnage, "or_", 0),
            "inventaire": [
                {
                    "nom": objet.nom,
                    "type_objet": objet.type_objet,
                    "effet": objet.effet,
                    "casse": objet.casse,
                }
                for objet in personnage.inventaire
            ],
            "quete": {
                "titre": quete.titre,
                "monstres_a_vaincre": quete.monstres_a_vaincre,
                "vaincus": quete.vaincus,
                "recompense": quete.recompense,
            } if quete else None,
        }

    def charger_partie(self):
        return self.donnees