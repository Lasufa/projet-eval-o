from ..app import db
from sqlalchemy.orm import relationship
from sqlalchemy.sql.schema import ForeignKey
from sqlalchemy import Column, Integer, String, DateTime, Float, Boolean, Double

class ObtenirCritere(db.Model):
    id_etudiant = db.Column(db.Integer, ForeignKey("etudiant.id_etudiant"), primary_key=True)
    id_critere = db.Column(db.Integer, ForeignKey("critere.id_critere"), primary_key=True)
    note_critere_etudiant = db.Column(db.Integer)

    relation_etudiant = relationship("Etudiant", back_populates="relation_obtenir_critere")
    relation_critere = relationship("Critere", back_populates="relation_obtenir_critere")

    def __init__(self, id_etudiant : int, id_critere : int, note_critere_etudiant : float):
        self.id_etudiant = id_etudiant
        self.id_critere = id_critere
        self.note_critere_etudiant = note_critere_etudiant

    def __repr__(self) -> str:
        return "<Note Etudiant %d>" % self.id_etudiant

    def get_id_etudiant(self):
        return self.id_etudiant

    def get_note_critere_etudiant(self):
        return self.note_critere_etudiant