from ..app import db
from sqlalchemy.orm import relationship
from sqlalchemy.sql.schema import ForeignKey
from sqlalchemy import Column, Integer, String, DateTime, Float, Boolean, Double

class ObtenirLivrableGroupe(db.Model):
    id_groupe = db.Column(db.Integer, primary_key=True)
    id_evaluation = db.Column(db.Integer, primary_key=True)
    note_livrable_groupe = db.Column(db.Float)

    relation_groupe = relationship("Groupe", back_populates="relation_obtenir_livrable_groupe")
    relation_livrable = relationship("Livrable", back_populates="relation_obtenir_livrable_groupe")

    def __init__(self, id_groupe : int, id_evaluation : int, note_livrable_groupe : float):
        self.id_groupe = id_groupe
        self.id_evaluation = id_evaluation
        self.note_livrable_groupe = note_livrable_groupe

    def get_note_livrable_groupe(self) -> int:
        return self.note_livrable_groupe


    def __repr__(self) -> str:
        return '<NoteLivrableGroupe %d>' % (self.note_livrable_groupe)