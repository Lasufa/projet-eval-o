from evaluation import Evaluation
from apprentissage import Apprentissage
from competence import Competence
from bonus import Bonus
from livrable import Livrable



class GrilleInfo:
    evaluation : Evaluation = None
    bonus = []
    competences = []
    livrables = []


    def __init__(self):
        pass

    def get_competences(self, ACS : Apprentissage)-> Competence:
        pass

    def ajouter_ACS(self, ACS: Apprentissage) -> bool:
        pass

    def retirer_ACS(self, ACS : Apprentissage) -> bool:
        pass

    def __repr__(self) -> str:
        pass
