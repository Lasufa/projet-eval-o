from EvalO.model.critere import Critere
from EvalO.model.apprentissage import Apprentissage
from EvalO.model.competence import Competence

class Criteres:
    criteres: dict[int, dict[str, list[Critere]]]={}

    def get_criteres(self):
        return self.criteres

    @classmethod
    def build_apprentissages_from_nums_apprentissages(cls, nums_apprentissages: list[int]) -> list[Apprentissage]:
        apprentissages: list[Apprentissage] = []
        for num in nums_apprentissages:
            apprentissages.append(Apprentissage.query.get(num))
        return apprentissages

    @classmethod
    def build_competences_from_apprentissages(cls, apprentissages: list[Apprentissage]) -> list[Competence]:
        competences: list[Competence] = []
        for apprentissage in apprentissages:
            competences.append(Competence.query.get(apprentissage.get_num_competence()))
        return competences

    def put_critere(self, competences: list[Competence], apprentissages: list[Apprentissage], critere: Critere) -> None:
        for competence in competences:
            if competence.get_num_competence() not in self.criteres:
                self.criteres[competence.get_num_competence()] = {}

        for apprentissage in apprentissages:
            self.criteres[apprentissage.get_num_competence()][apprentissage.get_num_apprentissage()].append(critere)

    def put_critere_etudiant_in_criteres(self, id_etudiant: int, critere: Critere) -> None:
        for obtention_critere in critere.get_relation_obtenir_critere_etudiant():
            if obtention_critere.get_id_etudiant() == id_etudiant:
                apprentissages = Criteres.build_apprentissages_from_nums_apprentissages(critere.get_num_apprentissage())
                competences = Criteres.build_competences_from_apprentissages(apprentissages)
                self.put_critere(competences, apprentissages, critere)

    def put_critere_groupe_in_criteres(self, id_groupe: int, critere: Critere) -> None:
        for obtention_critere_groupe in critere.get_relation_obtenir_critere_groupe():
            if obtention_critere_groupe.get_id_groupe() == id_groupe:
                apprentissages = Criteres.build_apprentissages_from_nums_apprentissages(
                    critere.get_num_apprentissage())
                competences = Criteres.build_competences_from_apprentissages(apprentissages)
                self.put_critere(competences, apprentissages, critere)