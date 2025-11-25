import random
from .BasePersonnage import BasePersonnage


class RoiSorcier(BasePersonnage):

    def __init__(self, nom, tour: str):
        super().__init__(nom)
        if tour not in ['j1', 'j2']:
            raise ValueError("tour doit être 'j1' ou 'j2'")
        
        self.tour = tour
        self.frappes = [
            {"nom": "Avada Kavada", "force": 20, "xp": 15},
            {"nom": "Crache Limas", "force": 15, "xp":10}
        ]

        self._esquive_chance = 0.3

    def choisir_frappe(self) -> dict:
        """choix de la frappe à utiliser"""
        return random.choice(self.frappes)
    
    def frappe(self, cible, force: int):
        """effectue une frappe sur la cible"""
        if cible.esquive():
            print(f"💨 {cible.nom} esquive l'attaque !")
            return

        # Calcul des dégâts totaux
        total = force + self.experience

        # Appliquer les dégâts à la cible
        cible.recoit_degat(self, total)

        # Augmenter l'expérience du joueur
        self.experience += next(f["xp"] for f in self.frappes if f["force"] == force)

    def esquive(self) -> bool:
        """détermine si le personnage esquive une attaque"""
        return random.random() < self._esquive_chance

    def recoit_degat(self, adversaire, force: int):
        """le personnage reçoit des dégâts"""
        total = force + adversaire.experience
        self.degats += total
        print(f"🔥 {self.nom} reçoit {total} dégâts")
