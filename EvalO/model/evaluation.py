from ..app import db
from sqlalchemy.orm import relationship
from sqlalchemy.sql.schema import ForeignKey
from sqlalchemy import Column, Integer, String, DateTime, Float, Boolean, Double
from EvalO.app import session
from EvalO.model.ressource import Ressource

class Evaluation(db.Model):

    __tablename__ = 'evaluation'

    num_evaluation = db.Column(db.Integer, primary_key=True, autoincrement=True)
    nom_evaluation = db.Column(db.String(20))
    description_evaluation = db.Column(db.String(100))
    date_creation = db.Column(db.String(20))
    coef_evaluation = db.Column(db.Integer)
    git_demande = db.Column(db.Boolean)
    ressource = db.Column(db.Integer, ForeignKey('ressource.id_ressource'))
    
    relation_obtenir_total = relationship("ObtenirTotal", back_populates="relation_evaluation")
    relation_recevoir = relationship("Recevoir", back_populates="relation_evaluation")
    relation_remplir = relationship("Remplir", back_populates="relation_evaluation")
    relation_obtenir_total = relationship("ObtenirTotal", back_populates="relation_evaluation")
    relation_bonus = relationship("Bonus", back_populates="relation_evaluation")
    relation_critere = relationship("Critere", back_populates="relation_evaluation")
    relation_ressource = relationship("Ressource", back_populates="relation_evaluation")
    relation_groupe = relationship("Groupe", back_populates="relation_evaluation")
    relation_livrables = relationship("Livrable", back_populates="relation_evaluation")

    def __init__(self, nom_evaluation : str, description_evaluation : str, date_creation: str, coef_evaluation : int, git_demande : bool, ressource : int, num_evaluation: int = None):
        self.nom_evaluation = nom_evaluation
        self.description_evaluation = description_evaluation
        self.date_creation = date_creation
        self.coef_evaluation = coef_evaluation
        self.git_demande = git_demande
        self.ressource = ressource
        if num_evaluation is not None:
            self.num_evaluation = num_evaluation

    def __repr__(self) -> str:
        return f'<Evaluation ({self.num_evaluation}) {self.nom_evaluation} , {self.relation_critere}>'

    def get_ressource(self):
        return session.query(Ressource).filter_by(id_ressource=self.ressource).first()

    def est_note(self):
        return len(self.relation_recevoir)>0

    def get_notes(self) -> list[float]:
        notes = []
        for reception_note in self.relation_recevoir:
            notes.append(reception_note.get_note_finale())
        return notes

    def min_promo(self) -> float:
        if not self.est_note():
            return None
        return min(self.get_notes())

    def max_promo(self) -> float:
        if not self.est_note():
            return None
        return max(self.get_notes())

    def est_sae(self) -> bool:
        return self.ressource.est_sae()

    def ecart_type_promo(self) -> float:
        pass

    def est_en_groupe(self) -> bool:
        return self.ressource.est_en_groupe()

    def moyenne_evaluation(self) -> float:
        notes=0
        nb_notes=len(self.relation_recevoir)
        if not self.est_note():
            return None

        for note in self.get_notes():
            notes+=note
        return notes/nb_notes

    def get_coef(self):
        return self.coef_evaluation