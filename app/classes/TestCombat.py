# app/moteur.py
from typing import Optional
from app.classes.BasePersonnage import BasePersonnage as PersonnageBase
from app.classes.GestionScore import GestionScore as ScoreManager


class MoteurJeu:

    def __init__(self, joueur1: PersonnageBase, joueur2: PersonnageBase) -> None:
        self.joueur1 = joueur1
        self.joueur2 = joueur2
        self.score = ScoreManager()

    def effectuer_tour(
        self,
        attaquant: PersonnageBase,
        defenseur: PersonnageBase,
        joueur_id: str
    ) -> None:

        # Enregistrer que ce joueur joue un tour
        self.score.enregistrer_tour(joueur_id)

        # Le joueur attaque → renvoie les dégâts infligés
        degats = attaquant.attaquer(defenseur)

        # Enregistrer les dégâts infligés dans les stats
        self.score.enregistrer_degats(joueur_id, degats)

        print(f"{attaquant.nom} attaque et inflige {degats} dégâts à {defenseur.nom} !")
        print(f"{defenseur.nom} → Vie restante : {defenseur.vie}")

    def jouer(self) -> str:
        print("\n===== DÉBUT DU COMBAT =====")

        numero_tour = 1

        while self.joueur1.experience >0 and self.joueur2.experience >0:
            print(f"\n--- TOUR {numero_tour} ---")

            if numero_tour % 2 == 1:
                self.effectuer_tour(self.joueur1, self.joueur2, "joueur1")
            else:
                self.effectuer_tour(self.joueur2, self.joueur1, "joueur2")

            numero_tour += 1

        # Déterminer le gagnant
        gagnant = "joueur1" if self.joueur1.experience >0 else "joueur2"
        self.score.enregistrer_victoire(gagnant)

        print(f"\n===== VICTOIRE : {gagnant} =====")
        self.score.afficher_stats()

        return gagnant
