from ..app import db, session
from sqlalchemy.orm import relationship
from sqlalchemy.sql.schema import ForeignKey
from EvalO.model.apprentissage import Apprentissage
from sqlalchemy import Column, Integer, String, DateTime, Float, Boolean, Double
from sqlalchemy.orm import Session


def autoincrement_livrable():
    session = Session(db.engine)
    for i in range(1000):
        livrable = session.query(Livrable).filter_by(id_livrable=i).first()
        if not livrable:
            return i


class Livrable(db.Model):

    __tablename__ = 'livrable'

    id_livrable = db.Column(db.Integer, primary_key=True)
    description_livrable = db.Column(db.String(100))
    bareme_livrable = db.Column(db.Float)
    livrable_individuel = db.Column(db.Boolean, nullable=True)
    

    num_evaluation = db.Column(db.Integer, ForeignKey('evaluation.num_evaluation'), primary_key=True)
    
    relation_evaluation = relationship("Evaluation", back_populates="relation_livrables")
    relation_obtenir_livrable = relationship("ObtenirLivrable", back_populates="relation_livrable")
    relation_obtenir_livrable_groupe = relationship("ObtenirLivrableGroupe", back_populates="relation_livrable")



    def __init__(self, description_livrable: str, bareme_livrable: float, num_evaluation: int, livrable_individuel: bool=None) -> None:
        self.id_livrable = autoincrement_livrable()
        self.description_livrable = description_livrable
        self.bareme_livrable = bareme_livrable
        self.num_evaluation = num_evaluation
        self.livrable_individuel = livrable_individuel

    def __repr__(self) -> str:
        return '<Livrable %s>' % (self.description_livrable)
