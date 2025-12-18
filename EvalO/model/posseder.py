from ..app import db
from sqlalchemy.orm import relationship
from sqlalchemy.sql.schema import ForeignKey
from sqlalchemy import Column, Integer, String, DateTime, Float, Boolean, Double


class Posseder(db.Model):

    __tablename__ = 'POSSEDER'
    
    id_ressource = db.Column(db.Integer, ForeignKey('RESSOURCE.id_ressource'), primary_key=True)
    num_competence = db.Column(db.Integer, ForeignKey('COMPETENCE.num_competence'), primary_key=True)
    coeff_ressource = db.Column(db.Float, default=1.0)

    relation_ressource = relationship("Ressource", back_populates="relation_posseder")
    relation_competence = relationship("Competence", back_populates="relation_posseder")

    def __init__(self, id_ressource : int, num_competence : int, coeff_ressource : float = 1.0) -> None:
        self.id_ressource = id_ressource
        self.num_competence = num_competence
        self.coeff_ressource = coeff_ressource

    def __repr__(self) -> str:
        return "<Posseder Ressource (%d) pour Compétence (%d) avec coefficient %.2f>" % (self.id_ressource, self.num_competence, self.coeff_ressource)

    def get_id_ressource(self):
        return self.id_ressource

    def get_coef_ressource(self):
        return self.coeff_ressource

    def get_num_competence(self):
        return self.num_competence

    def get_relation_competence(self):
        return self.relation_competence

    def add(self):
        db.session.add(self)

    @classmethod
    def get_one(cls, num_competence, id_ressource):
        return db.session.query(cls).filter_by(num_competence=num_competence, id_ressource=id_ressource).first()