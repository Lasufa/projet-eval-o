from ..app import db
from sqlalchemy.orm import relationship
from sqlalchemy.sql.schema import ForeignKey
from sqlalchemy import Column, Integer, String, DateTime, Float, Boolean, Double


class Evaluation(db.Model):

    __tablename__ = 'evaluation'

    num_evaluation = db.Column(db.Integer, primary_key=True, autoincrement=True)
    nom_evaluation = db.Column(db.String(20))
    description_evaluation = db.Column(db.String(100))
    date_creation = db.Column(db.String(20))
    promo_cible = db.Column(db.Integer)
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

    def __init__(self, nom_evaluation : str, description_evaluation : str, date_creation: str, promo_cible : int, coef_evaluation : int, git_demande : bool, ressource : int):
        self.nom_evaluation = nom_evaluation
        self.description_evaluation = description_evaluation
        self.date_creation = date_creation
        self.promo_cible = promo_cible
        self.coef_evaluation = coef_evaluation
        self.git_demande = git_demande
        self.ressource = ressource

    def __repr__(self) -> str:
        return '<Evaluation (%d) %s>' % (self.num_evaluation, self.nom_evaluation)

    def moyenne_promo(self) -> float:
        somme_notes = 0
        nb_notes = len(self.notes)
        for note in self.notes:
            somme_notes += note
        return somme_notes / nb_notes
    
    def get_num_evaluation(self):
        return self.num_evaluation
    
    def get_nom_evaluation(self):
        return self.nom_evaluation
    
    def get_description_evaluation(self):
        return self.description_evaluation
    
    def get_date_creation(self):
        return self.date_creation
    
    def get_promo_cible(self):
        return self.promo_cible
    
    def get_coef_evaluation(self):
        return self.coef_evaluation
    
    def get_git_demande(self):
        return self.git_demande
    
    def get_ressource(self):
        return self.ressource

    def min_promo(self) -> float:
        return min(self.notes)

    def max_promo(self) -> float:
        return max(self.notes)

    def est_sae(self) -> bool:
        return self.ressource.est_sae()

    def ecart_type_promo(self) -> float:
        pass

    def est_en_groupe(self) -> bool:
        return self.ressource.est_en_groupe()
