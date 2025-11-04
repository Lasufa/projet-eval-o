from ..app import db
from sqlalchemy.orm import relationship
from sqlalchemy.sql.schema import ForeignKey
from sqlalchemy import Column, Integer, String, DateTime, Float, Boolean, Double


class Etudiant(db.Model):

    __tablename__ = 'etudiant'

    id_etudiant = db.Column(db.Integer, primary_key=True, autoincrement=True)
    nom_etudiant = db.Column(db.String(30))
    prenom_etudiant = db.Column(db.String(30))
    annee_but = db.Column(db.Integer)

    relation_appartenir = relationship("Appartenir", back_populates="relation_etudiant")
    relation_obtenir_total = relationship("ObtenirTotal", back_populates="relation_etudiant")
    relation_recevoir = relationship("Recevoir", back_populates="relation_etudiant")
    relation_remplir = relationship("Remplir", back_populates="relation_etudiant")
    relation_obtenir_bonus = relationship("ObtenirBonus", back_populates="relation_etudiant")
    relation_obtenir_critere = relationship("ObtenirCritere", back_populates="relation_etudiant")
    relation_obtenir_livrable = relationship("ObtenirLivrable", back_populates="relation_etudiant")

    def __init__(self, nom_etudiant : str, prenom_etudiant : str, annee_but : int, id_etudiant=None):
        self.id_etudiant = id_etudiant
        self.nom_etudiant = nom_etudiant
        self.prenom_etudiant = prenom_etudiant
        self.annee_but = annee_but

        if id_etudiant is not None:
            self.id_etudiant = id_etudiant    

    def __repr__(self) -> str:
        return '<Etudiant %s %s de la promotion %d>' % (self.nom_etudiant, self.prenom_etudiant, self.annee_but)

    def get_id_etudiant(self) -> int:
        return self.id_etudiant

    def get_nom_etudiant(self) -> str:
        return self.nom_etudiant

    def get_prenom_etudiant(self) -> str:
        return self.prenom_etudiant

    def get_annee_but(self) -> int:
        return self.annee_but
