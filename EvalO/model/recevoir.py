from ..app import db
from sqlalchemy.orm import relationship
from sqlalchemy.sql.schema import ForeignKey
from sqlalchemy import Column, Integer, String, DateTime, Float, Boolean, Double


class Recevoir(db.Model):

    __tablename__ = 'recevoir'

    id_etuidant = db.Column(db.Integer, ForeignKey('etudiant.id_etudiant'), primary_key=True)
    num_evaluation = db.Column(db.Integer, ForeignKey('evaluation.num_evaluation'), primary_key=True)
    noteFinale = db.Column(db.Float, default=None)
    feedback = db.Column(db.String(500), default=None)

    relation_etudiant = relationship("Etudiant", back_populates="relation_recevoir")
    relation_evaluation = relationship("Evaluation", back_populates="relation_recevoir")


    def __init__(self, id_etuidant, num_evaluation, noteFinale=None, feedback=None):
        self.id_etuidant = id_etuidant
        self.num_evaluation = num_evaluation
        self.noteFinale = noteFinale
        self.feedback = feedback