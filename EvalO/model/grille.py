from abc import ABC,  abstractmethod

from EvalO.model import Apprentissage
from EvalO.model.critere import Critere
from EvalO.model.competence import Competence

class Grille(ABC):
    @classmethod
    def put_commons(cls, grille, competence: Competence, apprentissage: Apprentissage, default_value):
        if competence.get_num_competence() not in grille:
            grille[competence.get_num_competence()]={}

        if apprentissage.get_num_apprentissage() not in grille:
            grille[apprentissage.get_num_competence()][apprentissage.get_num_apprentissage()] = default_value

    @abstractmethod
    def put_critere(self, critere: Critere) -> None:
        pass

    @abstractmethod
    def put_in_grille_notes_etudiant(self, id_etudiant: int, critere: Critere) -> None:
        pass

    @abstractmethod
    def put_in_grille_notes_groupe(self, id_groupe: int, critere: Critere) -> None:
        pass