from EvalO.model.obtenir_bonus import ObtenirBonus
from EvalO.model.obtenir_bonus_groupe import ObtenirBonusGroupe
from ..app import db, cache
from sqlalchemy.orm import relationship
from sqlalchemy.sql.schema import ForeignKey

class Bonus(db.Model):

    __tablename__ = 'BONUS'

    id_bonus = db.Column(db.Integer, primary_key=True)
    description_bonus = db.Column(db.String(100))
    bareme_bonus = db.Column(db.Float)
    num_evaluation = db.Column(db.Integer, ForeignKey('EVALUATION.num_evaluation'), primary_key=True)
    mode_evaluation = db.Column(db.Enum('individuel', 'groupe', 'mixte'))

    relation_evaluation = relationship("Evaluation", back_populates="relation_bonus")
    relation_obtenir_bonus = relationship("ObtenirBonus", back_populates="relation_bonus")
    relation_obtenir_bonus_groupe = relationship("ObtenirBonusGroupe", back_populates="relation_bonus")

    def __init__(self, id_bonus : int ,description_bonus: str, bareme_bonus: float, num_evaluation: int, mode_evaluation: str):
        self.id_bonus = id_bonus
        self.description_bonus = description_bonus
        self.bareme_bonus = bareme_bonus
        self.num_evaluation = num_evaluation
        self.mode_evaluation = mode_evaluation

    def __repr__(self) -> str:
        return '<Bonus %s>' % self.description_bonus
    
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

    def add(self):
        db.session.add(self)


    def get_mode_evaluation(self):
        return self.mode_evaluation

    @classmethod
    def get_available_id(cls) -> int:
        """
        Renvoie un id disponible de la table campagnefouille
        Returns : (int)

        """
        ids_bd = {id_ for (id_,) in db.session.query(cls.id_bonus).all()}
        if cache.get('new_sae'):
            evaluation = cache.get('new_sae')
            for bonus in evaluation.get_relation_bonus():
                ids_bd.add(bonus.id_bonus)
        print(f"ids : {ids_bd}")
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

        all_bonus = evaluation.get_relation_bonus()
        
        for bonus in all_bonus:
            obtenir_bonus = ObtenirBonus.get_one(etudiant.get_id_etudiant(), bonus.get_id_bonus())
            if obtenir_bonus is not None:
                total_etudiant += obtenir_bonus.get_note_bonus_etudiant()
            if bonus.get_mode_evaluation() in ['individuel', 'mixte']:
                total += bonus.get_bareme_bonus()

        return total_etudiant, total
    
    @classmethod
    def get_points_groupe(cls, evaluation, groupe):
        total_etudiant = 0.0
        total = 0.0

        all_bonus = evaluation.get_relation_bonus()
        
        for bonus in all_bonus:
            obtenir_bonus_groupe = ObtenirBonusGroupe.get_one(groupe.get_id_groupe(), bonus.get_id_bonus())
            if obtenir_bonus_groupe is not None:
                total_etudiant += obtenir_bonus_groupe.get_note_critere_groupe()
            if bonus.get_mode_evaluation() in ['groupe', 'mixte']:
                total += bonus.get_bareme_bonus()

        return total_etudiant, total

    def __eq__(self, value):
        super().__eq__(value)
        return isinstance(value, Bonus) and self.id_bonus == value.id_bonus and self.num_evaluation == value.num_evaluation

    def __hash__(self):
        return hash((self.id_bonus, self.num_evaluation))