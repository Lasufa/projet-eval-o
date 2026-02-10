from __future__ import annotations
from ..app import db
from sqlalchemy.orm import relationship
from sqlalchemy.sql.schema import ForeignKey


class ObtenirTotal(db.Model):

    __tablename__ = 'OBTENIR_TOTAL'

    id_etudiant = db.Column(db.Integer, ForeignKey('ETUDIANT.id_etudiant'), primary_key=True)
    num_evaluation = db.Column(db.Integer, ForeignKey('EVALUATION.num_evaluation'), primary_key=True)
    note_etu = db.Column(db.Float, default=None)
    note_git = db.Column(db.Float, default=None)
    note_auto_eval = db.Column(db.Float, default=None)

    relation_etudiant = relationship("Etudiant", back_populates="relation_obtenir_total")
    relation_evaluation = relationship("Evaluation", back_populates="relation_obtenir_total")


    def __init__(self,id_etudiant: int , num_evaluation : int,  note_etu : float = None, note_git : float = None, note_auto_eval : float = None):
        self.id_etudiant = id_etudiant
        self.num_evaluation = num_evaluation
        self.note_etu = note_etu
        self.note_git = note_git
        self.note_auto_eval = note_auto_eval

    def __repr__(self) -> str:
        return "<Obtenir_total Etudiant %d Evaluation %d> " % (self.id_etudiant, self.num_evaluation)

    @classmethod
    def get_one(cls, id_etudiant, num_evaluation) -> ObtenirTotal:
        return cls.query.filter_by(id_etudiant=id_etudiant, num_evaluation=num_evaluation).first()

    def get_note_auto_eval(self):
        return self.note_auto_eval

    def get_id_etudiant(self):
        return self.id_etudiant

    def get_note_etudiant(self):
        return self.note_etu
    
    def set_note_etudiant(self, note_final : float):
        self.note_etu = note_final

    def get_note_git_etudiant(self):
        return self.note_git
    
    def set_note_git_etudiant(self, note_git):
        self.note_git = note_git