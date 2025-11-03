from ..app import db
from sqlalchemy.orm import relationship
from sqlalchemy.sql.schema import ForeignKey
from sqlalchemy import Column, Integer, String, DateTime, Float, Boolean, Double
from .evaluation import Evaluation


class Enseignant(db.Model):

    tablename__ = 'enseignant'

    id_enseignant = db.Column(db.Integer, primary_key=True)
    nom_enseignant = db.Column(db.String(30))
    prenom_enseignant = db.Column(db.String(30))

    relation_remplir = relationship("Remplir", back_populates="relation_enseignant")

    def get_id_enseignant(self) -> int:
        return self.id_enseignant
    
    def get_nom_enseignant(self) -> str:
        return self.nom_enseignant
    
    def get_prenom_enseignant(self) -> str:
        return self.prenom_enseignant
    
    def get_evaluations(self) -> list[Evaluation]:
        return self.evaluations
    
    def ajouter_evaluation(self, evaluation: Evaluation) -> None:
        self.evaluations.append(evaluation)

    def grille_to_bd(self, grille):
        pass

    def bd_to_grille_groupe(self, evaluation, groupe):
        pass

    def bd_to_grille_etu(self, evaluation, etudiant):
        pass

    def ajouter_evaluation_simple_bd(self, evaluation):
        pass

    def grille_note_to_bd(self):
        pass

    def grille_info_to_bd(self):
        pass

    def __repr__(self):
        return '<Enseignant %s %s>' % (self.nom_enseignant, self.prenom_enseignant)
