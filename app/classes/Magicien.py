import random
from .BasePersonnage import BasePersonnage


class Magicien(BasePersonnage):

    def __init__(self, nom, tour: str):
        super().__init__(nom)
        if tour not in ['j1', 'j2']:
            raise ValueError("tour doit être 'j1' ou 'j2'")
        
        self.tour = tour
        self.frappes = [
            {"nom": "Spero Patronum", "force": 20, "xp": 15},
            {"nom": "Wingardium Leviosa", "force": 15, "xp":10}
        ]

        self._esquive_chance = 0.3

    def choisir_frappe(self) -> dict:
        return random.choice(self.frappes)
    
    def frappe(self, cible, force: int):
        if cible.esquive():
            print(f"💨 {cible.nom} esquive l'attaque !")
            return

        # Calcul des dégâts totaux
        total = force + self.experience

        # Appliquer les dégâts à la cible
        cible.recoit_degat(self, force)

        # Augmenter l'expérience du joueur
        self.experience += next(f["xp"] for f in self.frappes if f["force"] == force)

    def esquive(self) -> bool:
        return random.random() < self._esquive_chance

    def recoit_degat(self, adversaire, force: int):
        total = force + adversaire.experience
        self.degats += total
        print(f"🔥 {self.nom} reçoit {total} dégâts")
