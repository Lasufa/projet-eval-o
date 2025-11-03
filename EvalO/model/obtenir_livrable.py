from ..app import db
from sqlalchemy.orm import relationship
from sqlalchemy.sql.schema import ForeignKey
from sqlalchemy import Column, Integer, String, DateTime, Float, Boolean, Double

class ObtenirLivrable(db.Model):
    id_etudiant = db.Column(db.Integer, primary_key=True)
    note_livrable_etudiant = db.Column(db.Float)
    id_evaluation = db.Column(db.Integer, primary_key=True)

    relation_etudiant = relationship("Etudiant", back_populates="relation_obtenir_livrable")
    relation_livrable = relationship("Livrable", back_populates="relation_obtenir_livrable")

    def __init__(self, id_etudiant: int, note_livrable_etudiant: float, id_evaluation: int) -> None:
        self.id_etudiant = id_etudiant
        self.note_livrable_etudiant = note_livrable_etudiant
        self.id_evaluation = id_evaluation

    def get_note_livrable_etudiant(self) -> float:
        return self.note_livrable_etudiant


    def __repr__(self) -> str:
        return '<NoteLivrableEtudiant %d>' % (self.note_livrable_etudiant)
