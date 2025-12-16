from abc import ABC,  abstractmethod

from EvalO.model import Apprentissage
from EvalO.model.critere import Critere
from EvalO.model.competence import Competence

class Grille(ABC):
    @classmethod
    def build_apprentissages_from_nums_apprentissages(cls, nums_apprentissages: list[int]) -> list[Apprentissage]:
        apprentissages: list[Apprentissage] = []
        print(nums_apprentissages)
        for num in nums_apprentissages:
            apprentissages.append(Apprentissage.query.get(num))
            print(apprentissages)
        return apprentissages

    @classmethod
    def build_competences_from_apprentissages(cls, apprentissages: list[Apprentissage]) -> list[Competence]:
        competences: list[Competence] = []
        for apprentissage in apprentissages:
            competences.append(Competence.query.get(apprentissage.get_num_competence()))
        return competences

    @classmethod
    def put_commons(cls, grille, competences: list[Competence], apprentissages: list[Apprentissage], default_value):
        for competence in competences:
            if competence.get_num_competence() not in grille:
                grille[competence.get_num_competence()] = {}

        for apprentissage in apprentissages:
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