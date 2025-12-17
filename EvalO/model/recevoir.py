from __future__ import annotations
from ..app import db, session
from .etudiant import Etudiant
from sqlalchemy.orm import relationship
from sqlalchemy.sql.schema import ForeignKey
from .etudiant import Etudiant
from sqlalchemy import Column, Integer, String, DateTime, Float, Boolean, Double


class Recevoir(db.Model):

    __tablename__ = 'RECEVOIR'

    id_etudiant = db.Column(db.Integer, ForeignKey('ETUDIANT.id_etudiant'), primary_key=True)
    num_evaluation = db.Column(db.Integer, ForeignKey('EVALUATION.num_evaluation'), primary_key=True)
    note_finale = db.Column(db.Float, default=None)
    feedback = db.Column(db.String(500), default=None)

    relation_etudiant = relationship("Etudiant", back_populates="relation_recevoir")
    relation_evaluation = relationship("Evaluation", back_populates="relation_recevoir")

    def __init__(self, id_etudiant : int, num_evaluation : int , note_finale: float = None, feedback: str = None) -> None:
        self.id_etudiant = id_etudiant
        self.num_evaluation = num_evaluation
        self.note_finale = note_finale
        self.feedback = feedback

    def __repr__(self) -> str:
        return "<Recevoir Etudiant %d Evaluation %d> " % (self.id_etudiant, self.num_evaluation)

    @classmethod
    def get_one(cls, id_etudiant, num_evaluation) -> Recevoir:
        return cls.query.filter_by(id_etudiant=id_etudiant, num_evaluation=num_evaluation).first()

    def get_note_finale(self):
        return self.note_finale

    def get_num_evaluation(self):
        return self.num_evaluation

    def get_id_etudiant(self):
        return self.id_etudiant

    def get_relation_evaluation(self):
        return self.relation_evaluation
    

    def get_etudiant_object(self, id_etudiant):
        return Etudiant.get_one(id_etudiant)

    def get_feedback(self):
        return self.feedback

    def set_feedback(self, feedback):
        self.feedback = feedback

    def add(self):
        db.session.add(self)
