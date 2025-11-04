from ..app import db
from sqlalchemy.orm import relationship
from sqlalchemy.sql.schema import ForeignKey
from sqlalchemy import Column, Integer, String, DateTime, Float, Boolean, Double

class Ressource(db.Model):

    __tablename__ = 'ressource'

    id_ressource = db.Column(db.Integer, primary_key=True, autoincrement=True)
    nom_ressource = db.Column(db.String(30))
    est_sae = db.Column(db.Boolean)
    est_en_groupe = db.Column(db.Boolean)
    semestre_ressource = db.Column(db.Integer)

    relation_posseder = relationship("Posseder", back_populates="relation_ressource")
    relation_evaluation = relationship("Evaluation", back_populates="relation_ressource")

    def __init__(self, nom_ressource : str, est_sae: bool, est_en_groupe, semsestre_ressource: bool):
        self.nom_ressource = nom_ressource
        self.est_sae = est_sae
        self.est_en_groupe = est_en_groupe
        self.semestre_ressource = semsestre_ressource

    def __repr__(self) -> str:
        return "Ressource (%d) %s" % (self.id_ressource, self.nom_ressource)
