from __future__ import annotations
from ..app import db
from sqlalchemy.orm import relationship
from sqlalchemy.sql.schema import ForeignKey
from sqlalchemy import Column, Integer, String, DateTime, Float, Boolean, Double

class Appartenir(db.Model):

    __tablename__ = 'APPARTENIR'

    id_etudiant = db.Column(db.Integer, ForeignKey('ETUDIANT.id_etudiant'), primary_key=True)
    id_groupe = db.Column(db.Integer, ForeignKey('GROUPE.id_groupe'), primary_key=True)

    relation_etudiant = relationship("Etudiant", back_populates="relation_appartenir")
    relation_groupe = relationship("Groupe", back_populates="relation_appartenir")

    def __init__(self, id_etudiant : int, id_groupe : int):
        self.id_etudiant = id_etudiant
        self.id_groupe = id_groupe

    def __repr__(self) -> str:
        return '<Appartenance Etudiant %d au Groupe %d>' % (self.id_etudiant, self.id_groupe)

    def get_id_etudiant(self):
        return self.id_etudiant

    def get_id_groupe(self):
        return self.id_groupe

    def get_relation_groupe(self):
        return self.relation_groupe
    
    def get_relation_etudiant(self):
        return self.relation_etudiant

    def delete(self):
        db.session.delete(self)

    def add(self):
        db.session.add(self)

    @classmethod
    def add_all(cls, appartenirs):
        db.session.add_all(appartenirs)

    @classmethod
    def get_one(cls, id_etudiant, id_groupe):
        return db.session.query(cls).filter_by(id_etudiant=id_etudiant, id_groupe=id_groupe).first()