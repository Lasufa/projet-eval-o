from ..app import db, session
from sqlalchemy.orm import relationship
from sqlalchemy.sql.schema import ForeignKey
from sqlalchemy import Column, Integer, String, DateTime, Float, Boolean, Double

class Apprentissage(db.Model):

    __tablename__ = 'APPRENTISSAGE'

    num_apprentissage = db.Column(db.String(10), primary_key=True)
    desc_apprentissage = db.Column(db.String(50))
    num_competence = db.Column(db.Integer, ForeignKey('COMPETENCE.num_competence'),)

    relation_competence = relationship("Competence", back_populates="relation_apprentissage")
    relation_critere = relationship("Critere", back_populates="relation_apprentissage")

    def __init__(self, num_apprentissage: str, desc_apprentissage: str, num_competence : int):
        self.num_apprentissage = num_apprentissage
        self.desc_apprentissage = desc_apprentissage
        self.num_competence = num_competence

    def ajouter_critere(self, critere) -> None:
        self.relation_critere.append(critere)

    def retirer_critere(self, index: int) -> None:
        self.relation_critere.pop(index)

    def __repr__(self) -> str:
        return "<Apprentissage (%s) %s>" % (self.num_apprentissage, self.desc_apprentissage)

    def get_num_competence(self):
        return self.num_competence

    def get_num_apprentissage(self):
        return self.num_apprentissage

    @classmethod
    def liste_acs(cls) -> list:
        les_acs = cls.all()
        liste_des_acs = []
        for ac in les_acs:
            liste_des_acs.append((ac.get_num_apprentissage(), ac.get_description_apprentissage()))
        return liste_des_acs

    @classmethod
    def all(cls):
        return db.session.query(cls).all()

    def add(self):
        db.session.add(self)

    def get_relation_critere(self):
        return self.relation_critere

    @classmethod
    def get_one(cls, num_apprentissage):
        return db.session.query(cls).filter_by(num_apprentissage=num_apprentissage).first()

    def get_description_apprentissage(self):
        return self.desc_apprentissage

    def set_description_apprentissage(self, description):
        self.desc_apprentissage = description

    def set_num_competence(self, num_competence):
        self.num_competence = num_competence

    def get_relation_competence(self):
        return self.relation_competence

    def set_num_apprentissage(self, num_apprentissage):
        self.num_apprentissage = num_apprentissage
