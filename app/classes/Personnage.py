from abc import ABC, abstractmethod


class Personnage(ABC):

    def __init__(self):
        self.tour = None


    @abstractmethod
    def frappe(self, cible, force: int):
        """Le personnage attaque une cible avec une force donnée."""
        ...


    @abstractmethod
    def esquive(self)->bool:
        """Le personnage esquive l'attaque"""
        ...
    

    @abstractmethod
    def recoit_degat(self, adversaire, force: int):
        """Les dégât reçu par le Personnage"""
        ...