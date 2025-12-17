from EvalO.model import Competence


class NoteCritere:
    def __init__(self, id_groupe: int=None, note_groupe: float=None):
        self.id_groupe=id_groupe
        self.note_groupe=note_groupe
        self.notes_etudiants: dict[int, float] = {}

    def put_note_etudiant(self, id_etudiant: int, note_critere_etudiant: float) -> None:
        self.notes_etudiants[id_etudiant] = note_critere_etudiant

    def get_note_etudiant(self, id_etudiant: int) -> float:
        return self.notes_etudiants[id_etudiant]

    def get_note_groupe(self):
        return self.note_groupe

    def get_id_groupe(self):
        return self.id_groupe

    def get_notes_etudiants(self):
        return self.notes_etudiants