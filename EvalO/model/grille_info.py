from EvalO.model.grille import Grille
from EvalO.model.apprentissage import Apprentissage
from EvalO.model.competence import Competence
from EvalO.model.critere import Critere

class GrilleInfo(Grille):
    grille_info: dict[int, dict[str, list[Critere]]] = {}

    def get_grille_info(self):
        return self.grille_info

    def set_grille_info(self, grille_info):
        self.grille_info = grille_info

    def put(self, competence: Competence, apprentissage: Apprentissage, critere: Critere) -> None:
        Grille.put_commons(self.grille_info, competence, apprentissage, [])

        self.grille_info[apprentissage.get_num_competence()][apprentissage.get_num_apprentissage()].append(critere)

    def put_critere(self, critere: Critere) -> None:
        apprentissage = Apprentissage.get_one(critere.get_num_apprentissage())
        competence = Competence.get_one(apprentissage.get_num_competence())
        self.put(competence, apprentissage, critere)

    def put_in_grille_notes_etudiant(self, id_etudiant: int, critere: Critere) -> None:
        pass

    def put_in_grille_notes_groupe(self, id_groupe: int, critere: Critere) -> None:
        pass