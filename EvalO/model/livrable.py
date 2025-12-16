from ..app import db, session, cache
from sqlalchemy.orm import relationship
from sqlalchemy.sql.schema import ForeignKey
from EvalO.model.apprentissage import Apprentissage
from sqlalchemy import Column, Integer, String, DateTime, Float, Boolean, Double
from sqlalchemy.orm import Session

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



    def __init__(self, id_livrable : int ,description_livrable: str, bareme_livrable: float, num_evaluation: int,
                 livrable_individuel : bool) -> None:
        self.id_livrable = id_livrable
        self.description_livrable = description_livrable
        self.bareme_livrable = bareme_livrable
        self.num_evaluation = num_evaluation
        self.livrable_individuel = livrable_individuel

    def __repr__(self) -> str:
        return '<Livrable (%d)%s>' % (self.id_livrable,self.description_livrable)


        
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