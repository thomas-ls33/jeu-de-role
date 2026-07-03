from personnages import Personnage, Objet, ArmeCasseeError
from monstres import generer_monstres, generer_quetes
from sauvegarde import Sauvegarde

FICHIER_SAUVEGARDE = "partie.json"


def creer_heros():
    nom = input("Quel est le nom de ton héros ? ")
    heros = Personnage(nom, pv=100, attaque=10)
    epee = Objet("Épée courte", "arme", 5)
    potion = Objet("Potion de soin", "potion", 20)
    heros.ajouter_objet(epee)
    heros.ajouter_objet(potion)
    heros.equiper(epee)
    return heros


def combat(heros, monstre, quete):
    print(f"\nUn {monstre.nom} apparaît !")
    print(monstre)

    while heros.est_vivant() and monstre.est_vivant():
        print(f"\n{heros}")
        print("1. Attaquer")
        print("2. Utiliser une potion")
        print("3. Fuir")
        choix = input("Ton action : ")

        if choix == "1":
            try:
                degats = heros.attaquer(monstre)
                print(f"Tu infliges {degats} dégâts à {monstre.nom}.")
            except ArmeCasseeError as e:
                print(f"Erreur : {e}")
                continue
        elif choix == "2":
            potions = [o for o in heros.inventaire if o.type_objet == "potion"]
            if not potions:
                print("Tu n'as plus de potion !")
                continue
            print(heros.utiliser_objet(potions[0]))
        elif choix == "3":
            print("Tu prends la fuite !")
            return False
        else:
            print("Action invalide.")
            continue

        # Le monstre riposte s'il est encore en vie
        if monstre.est_vivant():
            heros.subir_degats(monstre.attaque)
            print(f"{monstre.nom} riposte et t'inflige {monstre.attaque} dégâts.")

    if not heros.est_vivant():
        print("\nTu es mort... Game Over.")
        return False

    # Le monstre est vaincu
    print(f"\nTu as vaincu {monstre.nom} ! (+{monstre.recompense} or)")
    heros.or_ += monstre.recompense
    quete.progresser()
    return True


def jouer():
    print("=== Bienvenue dans le RPG textuel ===")
    heros = creer_heros()

    # On pioche une quête générée aléatoirement
    quete = next(generer_quetes(1))
    print(f"\n{quete}")

    # On génère autant de monstres que la quête en demande
    monstres = generer_monstres(quete.monstres_a_vaincre)

    for monstre in monstres:
        if not combat(heros, monstre, quete):
            break
        if quete.est_terminee():
            print(f"\nQuête terminée ! Récompense : {quete.recompense} or.")
            heros.or_ += quete.recompense
            break

    print(f"\nFin de partie. {heros.nom} possède {heros.or_} or.")

    # Sauvegarde via le context manager
    reponse = input("Sauvegarder la partie ? (o/n) ")
    if reponse.lower() == "o":
        with Sauvegarde(FICHIER_SAUVEGARDE) as save:
            save.sauver_partie(heros, quete)
        print("Partie sauvegardée !")


if __name__ == "__main__":
    jouer()