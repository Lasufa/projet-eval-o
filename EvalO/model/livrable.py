from EvalO.model.obtenir_livrable import ObtenirLivrable
from EvalO.model.obtenir_livrable_groupe import ObtenirLivrableGroupe
from ..app import db, cache
from sqlalchemy.orm import relationship
from sqlalchemy.sql.schema import ForeignKey

class Livrable(db.Model):

    __tablename__ = 'LIVRABLE'

    id_livrable = db.Column(db.Integer, primary_key=True)
    description_livrable = db.Column(db.String(100))
    bareme_livrable = db.Column(db.Float)
    mode_evaluation = db.Column(db.Enum('individuel', 'groupe', 'mixte'))
    num_evaluation = db.Column(db.Integer, ForeignKey('EVALUATION.num_evaluation'), primary_key=True)
    
    relation_evaluation = relationship("Evaluation", back_populates="relation_livrables")
    relation_obtenir_livrable = relationship("ObtenirLivrable", back_populates="relation_livrable")
    relation_obtenir_livrable_groupe = relationship("ObtenirLivrableGroupe", back_populates="relation_livrable")



    def __init__(self, id_livrable : int ,description_livrable: str, bareme_livrable: float, num_evaluation: int,
                 mode_evaluation : str) -> None:
        self.id_livrable = id_livrable
        self.description_livrable = description_livrable
        self.bareme_livrable = bareme_livrable
        self.num_evaluation = num_evaluation
        self.mode_evaluation = mode_evaluation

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


    def get_mode_evaluation(self):
        return self.mode_evaluation

    def add(self):
        db.session.add(self)

    def get_num_evaluation(self):
        return self.num_evaluation

    def est_individuel(self):
        return self.livrable_individuel
    @classmethod
    def get_one(cls, num_evaluation):
        return db.session.query(cls).filter_by(num_evaluation=num_evaluation).first()
        
    @classmethod
    def get_available_id(cls) -> int:
        """
        Renvoie un id disponible de la table campagnefouille
        Returns : (int)

        """
        ids_bd = {id_ for (id_,) in db.session.query(cls.id_livrable).order_by(cls.id_livrable).all()}
        if cache.get('new_sae'):
            evaluation = cache.get('new_sae')
            for livrable in evaluation.get_relation_livrables():
                ids_bd.add(livrable.id_livrable)
        min_id_disponible = 1
        for _ in ids_bd:
            if min_id_disponible in ids_bd:
                min_id_disponible += 1
            else:
                break
        return min_id_disponible
    
    @classmethod
    def get_points_individuel(cls, evaluation, etudiant):
        total_etudiant = 0.0
        total = 0.0

        all_livrable = evaluation.get_relation_livrables()
        
        for livrable in all_livrable:
            obtenir_livrable = ObtenirLivrable.get_one(etudiant.get_id_etudiant(), livrable.get_id_livrable())
            if obtenir_livrable is not None:
                total_etudiant += obtenir_livrable.get_note_livrable_etudiant()
            if livrable.get_mode_evaluation() in ['individuel', 'mixte']:
                total += livrable.get_bareme_livrable()

        return total_etudiant, total
    
    @classmethod
    def get_points_groupe(cls, evaluation, groupe):
        total_etudiant = 0.0
        total = 0.0

        all_livrable = evaluation.get_relation_livrables()
        
        for livrable in all_livrable:
            obtenir_livrable_groupe = ObtenirLivrableGroupe.get_one(groupe.get_id_groupe(), livrable.get_id_livrable())
            if obtenir_livrable_groupe is not None:
                total_etudiant += obtenir_livrable_groupe.get_note_livrable_groupe()
            if livrable.get_mode_evaluation() in ['groupe', 'mixte']:
                total += livrable.get_bareme_livrable()

        return total_etudiant, total
    
    def __eq__(self, value):
        super().__eq__(value)
        return isinstance(value, Livrable) and self.id_livrable == value.id_livrable and self.num_evaluation == value.num_evaluation

    def __hash__(self):
        return hash((self.id_livrable, self.num_evaluation))
