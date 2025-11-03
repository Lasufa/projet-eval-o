from ..app import db
from sqlalchemy.orm import relationship
from sqlalchemy.sql.schema import ForeignKey
from sqlalchemy import Column, Integer, String, DateTime, Float, Boolean, Double
from .groupe import Groupe
from .evaluation import Evaluation


class Envoyer(db.Model):

    tablename__ = 'envoyer'

    lien_git = db.Column(db.String(100))
    num_evaluation = db.Column(db.Integer, ForeignKey('evaluation.numEvaluation'), primary_key=True)
    id_etudiant = db.Column(db.Integer, ForeignKey('etudiant.idEtudiant', primary_key=True))

    relation_evaluation = relationship("Evaluation", back_populates="relation_lien_git")
    relation_etudiant = relationship("Etudiant", back_populates="relation_lien_git")

    def get_lien_git(self) -> str:
        return self.lien_git
    
    def get_groupe(self) -> Groupe:
        return self.groupe
    
    def get_evaluation(self) -> Evaluation:
        return self.evaluation
    
    def __repr__(self):
        return '<LienGit %s>' % (self.lien_git)
