from ..app import db
from sqlalchemy.orm import relationship
from sqlalchemy.sql.schema import ForeignKey
from sqlalchemy import Column, Integer, String, DateTime, Float, Boolean, Double

class ObtenirBonusGroupe(db.Model):
    id_groupe = db.Column(db.Integer, primary_key=True)
    id_evaluation = db.Column(db.Integer, primary_key=True)
    note_bonus_groupe = db.Column(db.Float)

    relation_groupe = relationship("Groupe", back_populates="relation_obtenir_bonus_groupe")
    relation_bonus = relationship("Bonus", back_populates="relation_obtenir_bonus_groupe")

    def __init__(self, id_groupe : int, id_evaluation : int, note_bonus_groupe : float):
        self.id_groupe = id_groupe
        self.id_evaluation = id_evaluation
        self.note_bonus_groupe = note_bonus_groupe

    def get_note_bonus_groupe(self) -> float:
        return self.note_bonus_groupe

    def __repr__(self) -> str:
        return '<NoteBonusGroupe %d>' % (self.note_bonus_groupe)