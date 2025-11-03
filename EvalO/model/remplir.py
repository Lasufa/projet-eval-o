from ..app import db
from sqlalchemy.orm import relationship
from sqlalchemy.sql.schema import ForeignKey
from sqlalchemy import Column, Integer, String, DateTime, Float, Boolean, Double


class Remplir(db.Model):

    tablename__ = 'remplir'

    id_etudiant = db.Column(db.Integer, ForeignKey('etudiant.id_etudiant'), primary_key=True)
    num_evaluation = db.Column(db.Integer, ForeignKey('evaluation.num_evaluation'), primary_key=True)
    id_enseignant = db.Column(db.Integer, ForeignKey('enseignant.id_enseignant'))

    note_individuelle_choisi = db.Column(db.Float, default=True)

    relation_etudiant = relationship("Etudiant", back_populates="relation_remplir")
    relation_evaluation = relationship("Evaluation", back_populates="relation_remplir")
    relation_enseignant = relationship("Enseignant", back_populates="relation_remplir")

    def __init__(self, id_etudiant: int, num_evaluation: int, id_enseignant: int, note_individuelle_choisi: bool = True) -> None:
        self.id_etudiant = id_etudiant
        self.num_evaluation = num_evaluation
        self.id_enseignant = id_enseignant
        self.note_individuelle_choisi = note_individuelle_choisi

    def __repr__(self) -> str:
        return "<Remplir Etudiant %d Evaluation %d> " % (self.id_etudiant, self.num_evaluation)