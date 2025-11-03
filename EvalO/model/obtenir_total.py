from ..app import db
from sqlalchemy.orm import relationship
from sqlalchemy.sql.schema import ForeignKey
from sqlalchemy import Column, Integer, String, DateTime, Float, Boolean, Double


class ObtenirTotal(db.Model):

    __tablename__ = 'obtenir_total'

    id_etudiant = db.Column(db.Integer, ForeignKey('etudiant.id_etudiant'), primary_key=True)
    id_evaluation = db.Column(db.Integer, ForeignKey('evaluation.num_evaluation'), primary_key=True)
    note_etu = db.Column(db.Float, default=None)
    note_auto_eval = db.Column(db.Float, default=None)

    relation_etudiant = relationship("Etudiant", back_populates="relation_obtenir_t")
    relation_evaluation = relationship("Evaluation", back_populates="relation_obtenir_t")
