from app.classes.Magicien import Magicien
from app.classes.GestionScore import GestionScore
from app.classes.RoiSorcier import RoiSorcier
from app.classes.Combat import combat
from app.classes.TestCombat2 import MoteurJeu2

def main():
    print("Debut d'execution du programme.")

    mage = Magicien("Dumbeldouz", "j1")
    sorcier = RoiSorcier("Voldemouz", "j2")
    print(mage.nom)
    print(sorcier.nom)
    score = GestionScore()


    moteur = MoteurJeu2(mage, sorcier, score, pause=0.5)
    moteur.lancer_combat()


if __name__ == "__main__":
    main()



