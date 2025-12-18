from ..app import db, session, cache
from sqlalchemy.orm import relationship
from sqlalchemy.sql.schema import ForeignKey
from EvalO.model.apprentissage import Apprentissage
from sqlalchemy import Column, Integer, String, DateTime, Float, Boolean, Double
from sqlalchemy.orm import Session

class Livrable(db.Model):

    __tablename__ = 'LIVRABLE'

    id_livrable = db.Column(db.Integer, primary_key=True)
    description_livrable = db.Column(db.String(100))
    bareme_livrable = db.Column(db.Float)
    livrable_individuel = db.Column(db.Boolean, nullable=True)
    num_evaluation = db.Column(db.Integer, ForeignKey('EVALUATION.num_evaluation'), primary_key=True)
    
    relation_evaluation = relationship("Evaluation", back_populates="relation_livrables")
    relation_obtenir_livrable = relationship("ObtenirLivrable", back_populates="relation_livrable")
    relation_obtenir_livrable_groupe = relationship("ObtenirLivrableGroupe", back_populates="relation_livrable")



    def __init__(self, id_livrable : int ,description_livrable: str, bareme_livrable: float, num_evaluation: int,
                 livrable_individuel : bool) -> None:
        self.id_livrable = id_livrable
        self.description_livrable = description_livrable
        self.bareme_livrable = bareme_livrable
        self.num_evaluation = num_evaluation
        self.livrable_individuel = livrable_individuel

    def __repr__(self) -> str:
        return '<Livrable (%d)%s>' % (self.id_livrable,self.description_livrable)
    

    def set_num_evaluation(self, num_evaluation):
        self.num_evaluation = num_evaluation

    def get_id_livrable(self):
        return self.id_livrable

    def delete(self):
        db.session.delete(self)

    def get_description_livrable(self):
        return self.description_livrable

    def get_bareme_livrable(self):
        return self.bareme_livrable

    def set_id_livrable(self, id_livrable):
        self.id_livrable = id_livrable

    def get_livrable_individuel(self):
        return self.livrable_individuel

    def add(self):
        db.session.add(self)

    def get_num_evaluation(self):
        return self.num_evaluation

    def est_individuel(self):
        return self.livrable_individuel
    @classmethod
    def get_one(cls, num_evaluation, id_livrable):
        return db.session.query(cls).filter_by(num_evaluation=num_evaluation, id_livrable=id_livrable).first()
        
    @classmethod
    def get_available_id(cls) -> int:
        """
        Renvoie un id disponible de la table campagnefouille
        Returns : (int)

        """
        ids_bd = {id_ for (id_,) in db.session.query(cls.id_livrable).order_by(cls.id_livrable).all()}
        if (cache.get('new_sae')):
            eval = cache.get('new_sae')
            for livrable in eval.relation_livrables:
                ids_bd.add(livrable.id_livrable)
        min_id_disponible = 1
        for id_bd in ids_bd:
            if min_id_disponible in ids_bd:
                min_id_disponible += 1
            else:
                break
        return min_id_disponible
