from EvalO.app import db
from EvalO.model.grille import Grille
from EvalO.model.apprentissage import Apprentissage
from EvalO.model.competence import Competence
from EvalO.model.note_critere import NoteCritere
from EvalO.model.critere import Critere
from EvalO.model.obtenir_critere import ObtenirCritere

class GrilleNote(Grille):
    grille_notes: dict[int, dict[str, dict[Critere, NoteCritere]]] = {}

    def get_grille_notes(self):
        return self.grille_notes

    def set_grille_notes(self, grille_notes):
        self.grille_notes = grille_notes

    def put(self, competences: list[Competence], apprentissages: list[Apprentissage], critere: Critere, notes_critere: NoteCritere) -> None:
        Grille.put_commons(self.grille_notes, competences, apprentissages, {})

        for apprentissage in apprentissages:
            self.grille_notes[apprentissage.get_num_competence()][apprentissage.get_num_apprentissage()][critere] = notes_critere

    def put_in_grille_notes_etudiant(self, id_etudiant: int, critere: Critere) -> None:
        for obtention_critere in critere.get_relation_obtenir_critere_etudiant():
            if obtention_critere.get_id_etudiant() == id_etudiant:
                apprentissages = Grille.build_apprentissages_from_nums_apprentissages(critere.get_num_apprentissage())
                competences = Grille.build_competences_from_apprentissages(apprentissages)
                note_critere_etudiant = NoteCritere()
                note_critere_etudiant.put_note_etudiant(id_etudiant, obtention_critere.get_note_critere_etudiant())
                self.put(competences, apprentissages, critere, note_critere_etudiant)
                return None

    def put_in_grille_notes_groupe(self, id_groupe: int, critere: Critere) -> None:
        for obtention_critere_groupe in critere.get_relation_obtenir_critere_groupe():
            if obtention_critere_groupe.get_id_groupe() == id_groupe:
                apprentissages = Grille.build_apprentissages_from_nums_apprentissages(critere.get_num_apprentissage())
                competences = Grille.build_competences_from_apprentissages(apprentissages)
                notes_critere_groupe = NoteCritere(id_groupe, obtention_critere_groupe.get_note_critere_groupe())

                for id_etudiant in obtention_critere_groupe.get_groupe_in_list(id_groupe).get_id_etudiants():
                    obt_etudiant = db.session.get(ObtenirCritere, (id_etudiant, critere.get_id_critere()))
                    if obt_etudiant:
                        notes_critere_groupe.put_note_etudiant(
                            id_etudiant,
                            obt_etudiant.get_note_critere_etudiant()
                        )
                self.put(competences, apprentissages, critere, notes_critere_groupe)
                return None

    def put_critere(self, critere: Critere) -> None:
        pass