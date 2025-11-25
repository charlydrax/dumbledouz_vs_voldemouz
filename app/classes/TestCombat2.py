# app/moteur.py
import time
from typing import Literal
from ..utils.typage import Frappe, PlayerLabel
from .GestionScore import GestionScore
from .BasePersonnage import BasePersonnage

RESET = "\033[0m"
BOLD = "\033[1m"
RED = "\033[31m"
GREEN = "\033[32m"
CYAN = "\033[36m"


class MoteurJeu2:
    """Classe moteur de combat entre deux personnages"""

    def __init__(self, j1: BasePersonnage, j2: BasePersonnage, gestion_score: GestionScore, pause: float = 0.5) -> None:
        self.j1 = j1
        self.j2 = j2
        self.gestion_score = gestion_score
        self.pause = pause
        self.mapping = {"j1": self.j1, "j2": self.j2}

    def effectuer_tour(self, attaquant: BasePersonnage, defenseur: BasePersonnage, tour_actuel: Literal["j1", "j2"], round_num: int) -> None:
        """Effectue un tour complet d'attaque"""
        print(f"{BOLD}--- Tour {round_num} : {attaquant.nom} ({attaquant.tour}) attaque {defenseur.nom} ({defenseur.tour}) ---{RESET}")

        # Enregistrer le tour
        self.gestion_score.enregistrer_tour(attaquant.tour)

        # Choisir la frappe et récupérer force + XP
        frappe: Frappe = attaquant.choisir_frappe()
        force = int(frappe["force"])
        xp_gain = int(frappe["xp"])

        print(f"    {attaquant.nom}{RESET} lance {BOLD}{frappe['nom']}{RESET} ({force}) 🪄 -> {defenseur.nom}")

        # Appliquer la frappe
        attaquant.frappe(defenseur, force)

        # Enregistrer XP et dégâts
        self.gestion_score.enregistrer_xp(attaquant.tour, attaquant.experience)
        degats_infliges = min(force + int(attaquant.experience), defenseur.vie)
        self.gestion_score.enregistrer_degats(attaquant.tour, degats_infliges)

        # Affichage état
        print(f"  🫀 {defenseur.nom} → Vie restante : {BOLD}{defenseur.vie_restante}{RESET} / {defenseur.vie}    ✨ XP : {defenseur.experience}")
        print(f"  🪄 {attaquant.nom} → Dégâts accumulés : {attaquant.degats}    XP : {attaquant.experience}")
        print("")

    def lancer_combat(self) -> str:
        """Boucle principale du combat"""
        print(self.j1.nom)
        print(f"\n{BOLD}{CYAN}=== Début du combat : {self.j1.nom} vs {self.j2.nom} ==={RESET}\n")
        tour_actuel: Literal["j1", "j2"] = "j1"
        round_num = 1

        while True:
            attaquant = self.mapping[tour_actuel]
            defenseur = self.j1 if attaquant is self.j2 else self.j2

            # Effectuer le tour
            self.effectuer_tour(attaquant, defenseur, tour_actuel, round_num)

            # Vérification de fin de combat
            if defenseur.degats > defenseur.vie:
                print(f"{BOLD}{RED}☠️  {defenseur.nom} est vaincu !{RESET}")
                print(f"{BOLD}{GREEN}🏆  {attaquant.nom} remporte le combat !{RESET}\n")
                self.gestion_score.enregistrer_victoire(tour_actuel)
                break
            if attaquant.degats > attaquant.vie:
                gagnant_label = "j2" if tour_actuel == "j1" else "j1"
                gagnant = self.mapping[gagnant_label]
                print(f"{BOLD}{RED}☠️  {attaquant.nom} est vaincu (auto-dommage) !{RESET}")
                print(f"{BOLD}{GREEN}🏆  {gagnant.nom} remporte le combat !{RESET}\n")
                self.gestion_score.enregistrer_victoire(gagnant_label)
                break

            # Changement de tour
            tour_actuel = "j2" if tour_actuel == "j1" else "j1"
            round_num += 1
            time.sleep(self.pause)

        # Stats finales
        self.gestion_score.afficher_stats()

        # Retourne le label du gagnant
        return "j1" if self.j1.degats <= self.j1.vie else "j2"
