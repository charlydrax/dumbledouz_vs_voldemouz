from ..utils.typage import PlayerLabel


class GestionScore:
    
    def __init__(self):
        self.stats = {
            "j1": {
                "joueur": "",
                "degats_infliges": 0,
                "tours_joues": 0,
                "victoires": 0,
                "xp_gagnee": 0,
            },
            "j2": {
                "degats_infliges": 0,
                "tours_joues": 0,
                "victoires": 0,
                "xp_gagnee": 0,
            }
        }
    
    def enregistrer_tour(self, joueur_tour: PlayerLabel):
        """enregistre un tour joué par le joueur"""
        self.stats[joueur_tour]["tours_joues"] += 1
    
    def enregistrer_degats(self, joueur_tour: PlayerLabel, quantite: int):
        """enregistre les dégâts infligés par le joueur"""
        self.stats[joueur_tour]["degats_infliges"] += quantite

    def enregistrer_xp(self, joueur_tour: PlayerLabel, xp: int):
        """enregistre l'expérience gagnée par le joueur"""
        self.stats[joueur_tour]["xp_gagnee"] += xp
    
    def enregistrer_victoire(self, joueur_tour: PlayerLabel):
        """enregistre une victoire pour le joueur"""
        self.stats[joueur_tour]["victoires"] += 1
    

    def afficher_stats(self):
        """ affiche les statistiques finales du combat """
        print("\n===== STATISTIQUES FINALES =====\n")
        for joueur, stat in self.stats.items():
            couleur = "\033[92m" if stat['victoires'] > 0 else "\033[31m"
            reset = "\033[0m"

            print(
                f"{couleur}{joueur} :\n"
                f"  • Dégâts infligés : {stat['degats_infliges']}\n"
                f"  • Tours joués : {stat['tours_joues']}\n"
                f"  • XP gagnée : {stat['xp_gagnee']}\n"
                f"  • Victoires : {stat['victoires']}{reset}\n"
            )