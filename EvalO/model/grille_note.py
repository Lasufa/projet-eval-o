
from EvalO.model.evaluation import Evaluation
from EvalO.model.apprentissage import Apprentissage
from EvalO.model.competence import Competence
from EvalO.model.bonus import Bonus
from EvalO.model.livrable import Livrable
from EvalO.model.etudiant import Etudiant
from EvalO.model.groupe import Groupe



class GrilleNote:
    evaluation : Evaluation = None
    livrables  : list[Livrable] = []
    bonus : list[Bonus] = []
    competences : list[Competence] = []
    etudiants : list[Etudiant] = None
    groupe : Groupe = None

    def __init__(self, evaluation: Evaluation, livrables: list[Livrable], bonus: list[Bonus], competences: list[Competence], etudiants: list[Etudiant] = None, groupe: Groupe = None) -> None:
        self.evaluation = evaluation
        self.livrables = livrables
        self.bonus = bonus
        self.competences = competences
        self.etudiants = etudiants
        self.groupe = groupe 

    def get_evaluation(self) -> None:
        pass

    def get_livrables(self) -> None:
        pass

    def get_bonus(self) -> None:
        pass

    def get_competences(self) -> None:
        pass

    def get_etudiant(self) -> None:
        pass

    def get_groupe(self) -> None:
        pass

    def total_point(self) -> None:
        pass

    def total_points_etu(self, etudiant: Etudiant) -> float:
        pass

    def total_points_groupe(self, groupe: Groupe) -> float:
        pass

    def total_points_sur_20_etu(self) -> float:
        pass

    def total_points_sur_20_groupe(self) -> float:
        pass

    def get_competence(self, ACS : Apprentissage) -> int:
        pass

    def attribuer_note_etu(self, etudiant : Etudiant) -> None:
        pass

    def attribuer_note_groupe(self, etudiant : Etudiant) -> None:
        pass

    def __repr__(self) -> str:
        pass
