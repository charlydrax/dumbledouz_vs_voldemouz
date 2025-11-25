from app.classes.Magicien import Magicien
from app.classes.GestionScore import GestionScore
from app.classes.RoiSorcier import RoiSorcier
from app.classes.Combat import Combat

def main():
    print("Debut d'execution du programme.")

    mage = Magicien("Dumbeldouz", "j1")
    sorcier = RoiSorcier("Voldemouz", "j2")
    score = GestionScore()
    moteur = Combat(mage, sorcier, score, pause=0.5)
    
    moteur.lancer_combat()


if __name__ == "__main__":
    main()



