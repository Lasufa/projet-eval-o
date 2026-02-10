from EvalO.app import db
from EvalO.model.grille import Grille
from EvalO.model.apprentissage import Apprentissage
from EvalO.model.competence import Competence
from EvalO.model.note_critere import NoteCritere
from EvalO.model.critere import Critere
from EvalO.model.obtenir_critere import ObtenirCritere

from EvalO.model.etudiant import Etudiant
from EvalO.model.evaluation import Evaluation

class GrilleNote(Grille):
    # attention j'ai changé la clé de compétence est maintenant le nom de la compétence (pour collé au truc de sileye)
    grille_notes: dict[str, dict[str, dict[Critere, NoteCritere]]] = {}

    def get_grille_notes(self):
        return self.grille_notes

    def set_grille_notes(self, grille_notes):
        self.grille_notes = grille_notes

    def put(self, competence: Competence, apprentissage: Apprentissage, critere: Critere, notes_critere: NoteCritere) -> None:
        Grille.put_commons(self.grille_notes, competence, apprentissage, {})

        self.grille_notes[competence.get_nom_competence()][apprentissage.get_num_apprentissage()][critere]=notes_critere

    def put_in_grille_notes_etudiant(self, id_etudiant: int, critere: Critere) -> None:
        for obtention_critere in critere.get_relation_obtenir_critere_etudiant():
            if obtention_critere.get_id_etudiant() == id_etudiant:
                apprentissage = Apprentissage.get_one(critere.get_num_apprentissage())
                competence = Competence.get_one(apprentissage.get_num_competence())
                note_critere_etudiant = NoteCritere()
                note_critere_etudiant.put_note_etudiant(id_etudiant, obtention_critere.get_note_critere_etudiant())
                self.put(competence, apprentissage, critere, note_critere_etudiant)
                return None
        return None

    def put_in_grille_notes_groupe(self, id_groupe: int, critere: Critere) -> None:
        for obtention_critere_groupe in critere.get_relation_obtenir_critere_groupe():
            if obtention_critere_groupe.get_id_groupe() == id_groupe:
                apprentissage = Apprentissage.get_one(critere.get_num_apprentissage())
                competence = Competence.get_one(apprentissage.get_num_competence())
                notes_critere_groupe = NoteCritere(id_groupe, obtention_critere_groupe.get_note_critere_groupe())

                ids_etudiants=obtention_critere_groupe.get_groupe().get_id_etudiants()
                for id_etudiant in ids_etudiants:
                    obt_etudiant = db.session.get(ObtenirCritere, (id_etudiant, critere.get_id_critere(), critere.get_num_evaluation()))
                    if obt_etudiant:
                        notes_critere_groupe.put_note_etudiant(
                            id_etudiant,
                            obt_etudiant.get_note_critere_etudiant()
                        )
                self.put(competence, apprentissage, critere, notes_critere_groupe)
                return None
        return None

    def put_critere(self, critere: Critere) -> None:
        pass

class GrilleNoteEtudiantIndividuel(GrilleNote):
    def __init__(self, id_etudiant: int, num_evaluation: int):
        super().__init__()
        evaluations = Evaluation.get_one(num_evaluation=num_evaluation)
        for critere in evaluations.get_relation_critere():
            self.put_in_grille_notes_etudiant(id_etudiant, critere)


class GrilleNoteGroupe(GrilleNote):
    def __init__(self, id_groupe: int, num_evaluation: int):
        super().__init__()
        evaluations = Evaluation.get_one(num_evaluation=num_evaluation)
        for critere in evaluations.get_relation_critere():
            self.put_in_grille_notes_groupe(id_groupe, critere)



