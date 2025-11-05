from ..app import db
from sqlalchemy.orm import relationship
from sqlalchemy.sql.schema import ForeignKey
from sqlalchemy import Column, Integer, String, DateTime, Float, Boolean, Double


class Competence(db.Model):

    __tablename__ = 'competence'

    num_competence = db.Column(db.Integer, primary_key=True, autoincrement=True)
    nom_competence = db.Column(db.String(30))

    relation_posseder = relationship("Posseder", back_populates="relation_competence")
    relation_apprentissage = relationship("Apprentissage", back_populates="relation_competence")

    def __init__(self, nom_competence: str):
        self.nom_competence = nom_competence

    def __repr__(self) -> str:
        return "<Compétence (%d) %s>" % (self.num_competence, self.nom_competence)

    def ressource_associes(self) -> list:
        pass

    def coefficient_ressource(self, ressource) -> float:
        pass

    def get_num_competence(self):
        return self.num_competence