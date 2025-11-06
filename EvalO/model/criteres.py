from EvalO.model import ObtenirCritere
from EvalO.model.critere import Critere
from EvalO.model.apprentissage import Apprentissage
from EvalO.model.competence import Competence
from EvalO.model.note_critere import NoteCritere

class Criteres:
    criteres: dict[int, dict[str, dict[Critere, NoteCritere]]]={}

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

    def put_critere(self, competences: list[Competence], apprentissages: list[Apprentissage], critere: Critere, notes_critere: NoteCritere) -> None:
        for competence in competences:
            if competence.get_num_competence() not in self.criteres:
                self.criteres[competence.get_num_competence()] = {}

        for apprentissage in apprentissages:
            self.criteres[apprentissage.get_num_competence()][apprentissage.get_num_apprentissage()][critere]=notes_critere

    def put_critere_etudiant_in_criteres(self, id_etudiant: int, critere: Critere) -> None:
        for obtention_critere in critere.get_relation_obtenir_critere_etudiant():
            if obtention_critere.get_id_etudiant() == id_etudiant:
                apprentissages = Criteres.build_apprentissages_from_nums_apprentissages(critere.get_num_apprentissage())
                competences = Criteres.build_competences_from_apprentissages(apprentissages)
                note_critere_etudiant=NoteCritere()
                note_critere_etudiant.put_note_etudiant(id_etudiant, obtention_critere.get_note_critere_etudiant())
                self.put_critere(competences, apprentissages, critere, note_critere_etudiant)
                return None

    def put_critere_groupe_in_criteres(self, id_groupe: int, critere: Critere) -> None:
        for obtention_critere_groupe in critere.get_relation_obtenir_critere_groupe():
            if obtention_critere_groupe.get_id_groupe() == id_groupe:
                apprentissages = Criteres.build_apprentissages_from_nums_apprentissages(
                    critere.get_num_apprentissage())
                competences = Criteres.build_competences_from_apprentissages(apprentissages)
                notes_critere_groupe=NoteCritere(id_groupe, obtention_critere_groupe.get_note_critere_groupe())

                for id_etudiant in obtention_critere_groupe.get_groupe_in_list(id_groupe).get_id_etudiants():
                    notes_critere_groupe.put_note_etudiant(id_etudiant, ObtenirCritere.query.get((id_etudiant, critere.get_id_critere())).get_note_critere_etudiant())
                self.put_critere(competences, apprentissages, critere, notes_critere_groupe)
                return None