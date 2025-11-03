from ..app import db
from sqlalchemy.orm import relationship
from sqlalchemy.sql.schema import ForeignKey
from sqlalchemy import Column, Integer, String, DateTime, Float, Boolean, Double

class ObtenirBonus(db.Model):
    id_etudiant = db.Column(db.Integer, primary_key=True)
    note_bonus_etudiant = db.Column(db.Float)
    id_evaluation = db.Column(db.Integer, primary_key=True)

    relation_etudiant = relationship("Etudiant", back_populates="relation_obtenir_bonus")
    relation_bonus = relationship("Bonus", back_populates="relation_obtenir_bonus")

    def __init__(self, id_etudiant: int, note_bonus_etudiant: float, id_evaluation: int) -> None:
        self.id_etudiant = id_etudiant
        self.note_bonus_etudiant = note_bonus_etudiant
        self.id_evaluation = id_evaluation

    def get_note_bonus_etudiant(self) -> float:
        return self.note_bonus_etudiant


    def __repr__(self) -> str:
        return '<NoteBonusEtudiant %d>' % (self.note_bonus_etudiant)