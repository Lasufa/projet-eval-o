from ..app import db, cache
from sqlalchemy.orm import relationship
from sqlalchemy.sql.schema import ForeignKey
from sqlalchemy import Column, Integer, String, DateTime, Float, Boolean, Double
from sqlalchemy.orm import Session

class Bonus(db.Model):

    __tablename__ = 'BONUS'

    id_bonus = db.Column(db.Integer, primary_key=True)
    description_bonus = db.Column(db.String(100))
    bareme_bonus = db.Column(db.Float)
    num_evaluation = db.Column(db.Integer, ForeignKey('EVALUATION.num_evaluation'), primary_key=True)
    bonus_individuel = db.Column(db.Boolean)

    relation_evaluation = relationship("Evaluation", back_populates="relation_bonus")
    relation_obtenir_bonus = relationship("ObtenirBonus", back_populates="relation_bonus")
    relation_obtenir_bonus_groupe = relationship("ObtenirBonusGroupe", back_populates="relation_bonus")

    def __init__(self, id_bonus : int ,description_bonus: str, bareme_bonus: float, num_evaluation: int, bonus_individuel: bool):
        self.id_bonus = id_bonus
        self.description_bonus = description_bonus
        self.bareme_bonus = bareme_bonus
        self.num_evaluation = num_evaluation
        self.bonus_individuel = bonus_individuel

    def __repr__(self) -> str:
        return '<Bonus %s>' % (self.description_bonus)
    
    def set_num_evaluation(self, num_evaluation):
        self.num_evaluation = num_evaluation

    def get_id_bonus(self):
        return self.id_bonus

    def delete(self):
        db.session.delete(self)

    def get_description_bonus(self):
        return self.description_bonus

    def get_bareme_bonus(self):
        return self.bareme_bonus

    def get_num_evaluation(self):
        return self.num_evaluation

    @classmethod
    def get_one(cls, num_evaluation):
        return db.session.query(cls).filter_by(num_evaluation=num_evaluation).first()

    def get_id_bonus(self):
        return self.id_bonus

    def delete(self):
        db.session.delete(self)

    def get_bonus_individuel(self):
        return self.bonus_individuel

    def get_description_bonus(self):
        return self.description_bonus

    def get_bareme_bonus(self):
        return self.bareme_bonus

    def get_num_evaluation(self):
        return self.num_evaluation
    
    def est_individuel(self):
        return self.bonus_individuel

    @classmethod
    def get_one(cls, num_evaluation):
        return db.session.query(cls).filter_by(num_evaluation=num_evaluation).first()


    @classmethod
    def get_available_id(cls) -> int:
        """
        Renvoie un id disponible de la table campagnefouille
        Returns : (int)

        """
        ids_bd = {id_ for (id_,) in db.session.query(cls.id_bonus).all()}
        if (cache.get('new_sae')):
            eval = cache.get('new_sae')
            for bonus in eval.relation_bonus:
                ids_bd.add(bonus.id_bonus)
        print(f"ids : {ids_bd}")
        min_id_disponible = 1
        for id_bd in ids_bd:
            if min_id_disponible in ids_bd:
                min_id_disponible += 1
            else:
                break
        return min_id_disponible
