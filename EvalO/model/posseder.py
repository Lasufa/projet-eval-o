from ..app import db
from sqlalchemy.orm import relationship
from sqlalchemy.sql.schema import ForeignKey
from sqlalchemy import Column, Integer, String, DateTime, Float, Boolean, Double


class Posseder(db.Model):

    __tablename__ = 'posseder'
    
    id_ressource = db.Column(db.Integer, ForeignKey('ressource.id_ressource'), primary_key=True)
    num_competence = db.Column(db.Integer, ForeignKey('competence.num_competence'), primary_key=True)
    coeff_ressource = db.Column(db.Float, default=1.0)

    relation_ressource = relationship("Ressource", back_populates="relation_posseder")
    relation_competence = relationship("Competence", back_populates="relation_posseder")
