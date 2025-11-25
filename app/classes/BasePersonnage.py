from .Personnage import Personnage

class BasePersonnage(Personnage):

    def __init__(self, nom: str):
        super().__init__()

        self.__nom = None
        self.__vie = 100
        self.__frappes = []
        self.__experience = 0
        self.__degats = 0

        self.nom = nom
        self.vie = 100
        self.frappes = []
        self.experience = 0
        self.degats = 0
    

     #Nom
    @property
    def nom(self):
        return self.__nom

    @nom.setter
    def nom(self, value):
        if not isinstance(value, str) or not value.strip():
            raise ValueError("nom doit être une chaîne non vide")
        self.__nom = value.strip()

    #Vie
    @property
    def vie(self):
        return self.__vie

    @vie.setter
    def vie(self, value):
        if value <= 0:
            raise ValueError("vie doit être positive")
        self.__vie = int(value)

    #Frappes
    @property
    def frappes(self):
        return list(self.__frappes)

    @frappes.setter
    def frappes(self, value):
        if not isinstance(value, list):
            raise ValueError("frappes doit être une liste")
        self.__frappes = value

    #XP
    @property
    def experience(self):
        return self.__experience

    @experience.setter
    def experience(self, value):
        if value < 0:
            raise ValueError("experience ne peut être négative")
        self.__experience = int(value)

    #Dégâts
    @property
    def degats(self):
        return self.__degats

    @degats.setter
    def degats(self, value):
        if value < 0:
            raise ValueError("degats doit être >= 0")
        self.__degats = int(value)

    #Vie restante
    @property
    def vie_restante(self):
        return max(0, self.vie - self.degats)