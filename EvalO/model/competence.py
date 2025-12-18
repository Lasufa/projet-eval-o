from ..app import db, session
from sqlalchemy.orm import relationship
from sqlalchemy.sql.schema import ForeignKey
from sqlalchemy import Column, Integer, String, DateTime, Float, Boolean, Double
from EvalO.model.ressource import Ressource


class Competence(db.Model):

    __tablename__ = 'COMPETENCE'

    num_competence = db.Column(db.Integer, primary_key=True, autoincrement=True)
    nom_competence = db.Column(db.String(30))

    relation_posseder = relationship("Posseder", back_populates="relation_competence")
    relation_apprentissage = relationship("Apprentissage", back_populates="relation_competence")

    def __init__(self, nom_competence: str):
        self.nom_competence = nom_competence

    def __repr__(self) -> str:
        return "<Compétence (%d) %s>" % (self.num_competence, self.nom_competence)

    def get_num_competence(self):
        return self.num_competence

    def get_ressources(self) -> list[Ressource]:
        ressources = []
        for possede_ressources in self.relation_posseder:
            res = db.session.get(Ressource, possede_ressources.get_id_ressource())
            if res is not None:
                ressources.append(res)
        return ressources

    @classmethod
    def liste_competences(cls) -> list:
        les_competences = cls.all()
        liste_des_competences = []
        for comp in les_competences:
            liste_des_competences.append((comp.get_num_competence(), comp.get_nom_competence()))
        return liste_des_competences

    @classmethod
    def get_one(cls, num_competence):
        return db.session.query(cls).filter_by(num_competence=num_competence).first()

    @classmethod
    def all(cls):
        return db.session.query(cls).all()

    def get_nom_competence(self):
        return self.nom_competence

    def set_num_competence(self, num_competence):
        self.num_competence = num_competence

    def add(self):
        db.session.add(self)