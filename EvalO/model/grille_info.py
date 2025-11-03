from EvalO.model.evaluation import Evaluation
from EvalO.model.apprentissage import Apprentissage
from EvalO.model.competence import Competence





class GrilleInfo:
    evaluation : Evaluation = None
    bonus = []
    competences = []
    livrables = []


    def __init__(self) -> None:
        pass

    def get_competences(self, ACS : Apprentissage) -> Competence:
        pass

    def ajouter_ACS(self, ACS: Apprentissage) -> bool:
        pass

    def retirer_ACS(self, ACS : Apprentissage) -> bool:
        pass

    def __repr__(self) -> str:
        pass
