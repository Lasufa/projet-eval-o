from ..app import db
from sqlalchemy.orm import relationship
from sqlalchemy.sql.schema import ForeignKey
from sqlalchemy import Column, Integer, String, DateTime, Float, Boolean, Double


class Livrable(db.Model):

    __tablename__ = 'livrable'

    nom_livrable = db.Column(db.String(30), primary_key=True)
    description_livrable = db.Column(db.String(100))
    bareme_livrable = db.Column(db.Float)

    num_evaluation = db.Column(db.Integer, ForeignKey('evaluation.num_evaluation'), primary_key=True)
    
    relation_evaluation = relationship("Evaluation", back_populates="relation_livrables")
    relation_obtenir_livrable = relationship("ObtenirLivrable", back_populates="relation_livrable")
    relation_obtenir_livrable_groupe = relationship("ObtenirLivrableGroupe", back_populates="relation_livrable")



    def __init__(self, nom_livrable: str, description_livrable: str, bareme_livrable: float, num_evaluation: int):
        self.nom_livrable = nom_livrable
        self.description_livrable = description_livrable
        self.bareme_livrable = bareme_livrable
        self.num_evaluation = num_evaluation

    def __repr__(self) -> str:
        return '<Livrable %s>' % (self.nom_livrable)
