from typing import TypedDict, Protocol, Literal
import time
import random
from ..utils.typage import Frappe, PlayerLabel
from .GestionScore import GestionScore
from .BasePersonnage import BasePersonnage

RESET = "\033[0m"
BOLD = "\033[1m"
RED = "\033[31m"
GREEN = "\033[32m"
YELLOW = "\033[33m"
BLUE = "\033[34m"
MAGENTA = "\033[35m"
CYAN = "\033[36m"

class ChoixFrappe(Protocol):
    """Protocol pour choisir l'attaque qui sera envoyées"""

    def choisir_frappe(self) -> dict:
        ...
    
    def frappe(self, cible, force: int):
        ...
    
    def esquive(self) -> bool:
        ...
    
    def recoit_degat(self, adversaire, force: int):
        ...
    

    @property
    def nom(self) -> str: 
        ...
    @property
    def vie_restante(self) -> int: 
        ...
    @property
    def vie(self) -> int: 
        ...
    @property
    def experience(self) -> int: 
        ...
    @property
    def degats(self) -> int: 
        ...
    @property
    def tour(self) -> PlayerLabel: 
        ...
    

def combat(j1, j2, gestion_score: GestionScore, pause: float = 0.5):
    """Simulation du combat ente 2 joueurs"""

    mapping = {"joueur1": j1, "joueur2": j2}

    # début
    print(f"\n{BOLD}{CYAN}=== Début du combat : {j1.nom} vs {j2.nom} ==={RESET}\n")
    tour_actuel: PlayerLabel = "joueur1"
    round_num = 1

    while True:
        attaquant = mapping[tour_actuel]
        defenseur = j1 if attaquant is j2 else j2
        
        print(f"{BOLD}--- Tour {round_num} : {attaquant.nom} ({attaquant.tour}) attaque {defenseur.nom} ({defenseur.tour}) ---{RESET}")

        gestion_score.enregistrer_tour(attaquant.tour)

        frappe = attaquant.choisir_frappe()
        force = int(frappe["force"])
        xp_gain = int(frappe["xp"])

        print(f"    {attaquant.nom}{RESET} lance {BOLD}{frappe['nom']}{RESET} ({force}) 🪄 -> {defenseur.nom}")

        attaquant.frappe(defenseur, force)

        gestion_score.enregistrer_xp(tour_actuel, attaquant.experience)

        degats_infliges = min(force + int(attaquant.experience), defenseur.vie)

        gestion_score.enregistrer_degats(tour_actuel, degats_infliges)

        print(f"  🫀 {defenseur.nom} → Vie restante : {BOLD}{defenseur.vie_restante}{RESET} / {defenseur.vie}    ✨ XP : {defenseur.experience}")
        print(f"  🪄 {attaquant.nom} → Dégâts accumulés : {attaquant.degats}    XP : {attaquant.experience}")
        print("")

        if defenseur.degats > defenseur.vie:
            print(f"{BOLD}{RED}☠️  {defenseur.nom} est vaincu !{RESET}")
            print(f"{BOLD}{GREEN}🏆  {attaquant.nom} remporte le combat !{RESET}\n")
            gestion_score.enregistrer_victoire(tour_actuel)
            break
        if attaquant.degats > attaquant.vie:
            # improbable mais on vérifie l'auto-dommage
            perdant_label = tour_actuel
            gagnant_label = "joueur2" if tour_actuel == "joueur1" else "joueur1"
            gagnant = mapping[gagnant_label]
            print(f"{BOLD}{RED}☠️  {attaquant.nom} est vaincu (auto-dommage) !{RESET}")
            print(f"{BOLD}{GREEN}🏆  {gagnant.nom} remporte le combat !{RESET}\n")
            gestion_score.enregistrer_victoire(gagnant_label)
            break

        # changement de tour
        tour_actuel = "joueur2" if tour_actuel == "joueur1" else "joueur1"
        round_num += 1
        time.sleep(pause)

    # fin : afficher stats
    gestion_score.afficher_stats()