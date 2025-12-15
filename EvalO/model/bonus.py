from ..app import db
from sqlalchemy.orm import relationship
from sqlalchemy.sql.schema import ForeignKey
from sqlalchemy import Column, Integer, String, DateTime, Float, Boolean, Double
from sqlalchemy.orm import Session

def autoincrement_bonus():
    session = Session(db.engine)
    for i in range(1000):
        bonus = session.query(Bonus).filter_by(id_bonus=i).first()
        if not bonus:
            return i

class Bonus(db.Model):

    __tablename__ = 'bonus'

    id_bonus = db.Column(db.Integer, primary_key=True)
    description_bonus = db.Column(db.String(100))
    bareme_bonus = db.Column(db.Float)
    num_evaluation = db.Column(db.Integer, ForeignKey('evaluation.num_evaluation'), primary_key=True)
    bonus_individuel = db.Column(db.Boolean)

    relation_evaluation = relationship("Evaluation", back_populates="relation_bonus")
    relation_obtenir_bonus = relationship("ObtenirBonus", back_populates="relation_bonus")
    relation_obtenir_bonus_groupe = relationship("ObtenirBonusGroupe", back_populates="relation_bonus")

    def __init__(self, description_bonus: str, bareme_bonus: float, num_evaluation: int, bonus_individuel: bool=None) -> None:
        self.id_bonus = autoincrement_bonus()
        self.description_bonus = description_bonus
        self.bareme_bonus = bareme_bonus
        self.num_evaluation = num_evaluation
        self.bonus_individuel = bonus_individuel

    def __repr__(self) -> str:
        return '<Bonus %s>' % (self.description_bonus)
    


