from typing import Literal, TypedDict

PlayerLabel = Literal["joueur1", "joueur2"]

class Frappe(TypedDict):
    name: str
    force: int
    xp: int