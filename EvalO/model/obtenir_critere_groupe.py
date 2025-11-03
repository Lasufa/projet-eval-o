from ..app import db
from sqlalchemy.orm import relationship
from sqlalchemy.sql.schema import ForeignKey
from sqlalchemy import Column, Integer, String, DateTime, Float, Boolean, Double

class ObtenirCritereGroupe(db.Model):
    id_groupe = db.Column(db.Integer)
    id_critere = db.Column(db.Integer)
    note_critere_groupe = db.Column(db.Integer)

    relation_groupe = relationship("Groupe", back_populates="relation_obtenir_critere_groupe")
    relation_critere = relationship("Critere", back_populates="relation_obtenir_critere_groupe")

    def __init__(self, id_groupe : int, id_critere : int, note_critere_groupe : float):
        self.id_groupe = id_groupe
        self.id_critere = id_critere
        self.note_critere_groupe = note_critere_groupe

    def __repr__(self) -> str:
        return "<Note Groupe %d>" % self.id_groupe