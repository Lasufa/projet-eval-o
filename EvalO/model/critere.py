from EvalO.model.obtenir_critere import ObtenirCritere
from EvalO.model.obtenir_critere_groupe import ObtenirCritereGroupe
from ..app import db, cache
from sqlalchemy.orm import relationship
from sqlalchemy.sql.schema import ForeignKey


class Critere(db.Model):

    __tablename__ = 'CRITERE'

    id_critere = db.Column(db.Integer, primary_key=True)
    nom_critere = db.Column(db.String(100))
    bareme_critere = db.Column(db.Double)
    mode_evaluation = db.Column(db.Enum('individuel', 'groupe', 'mixte'))
    num_apprentissage = db.Column(db.String(10), ForeignKey('APPRENTISSAGE.num_apprentissage'))
    num_evaluation = db.Column(db.Integer, ForeignKey('EVALUATION.num_evaluation'), primary_key=True)

    relation_apprentissage = relationship("Apprentissage", back_populates="relation_critere")
    relation_evaluation = relationship("Evaluation", back_populates="relation_critere")
    relation_obtenir_critere = relationship("ObtenirCritere", back_populates="relation_critere", foreign_keys="[ObtenirCritere.id_critere]")
    relation_obtenir_critere_groupe = relationship("ObtenirCritereGroupe", back_populates="relation_critere", foreign_keys="[ObtenirCritereGroupe.id_critere]")

    def __init__(self, id_critere: int, nom_critere: str, bareme_critere: float, mode_evaluation: str, num_apprentissage: str, num_evaluation: int) -> None :
        self.id_critere = id_critere
        self.nom_critere = nom_critere
        self.bareme_critere = bareme_critere
        self.mode_evaluation = mode_evaluation
        self.num_apprentissage = num_apprentissage
        self.num_evaluation = num_evaluation

    def __repr__(self) -> str:
        return "<Critere (%d) %s>" % (self.id_critere, self.nom_critere)

    def set_num_evaluation(self, num_evaluation):
        self.num_evaluation = num_evaluation

    def get_critere_individuel(self):
        return self.critere_individuel

    def get_relation_obtenir_critere_etudiant(self):
        return self.relation_obtenir_critere

    def get_relation_obtenir_critere_groupe(self):
        return self.relation_obtenir_critere_groupe
    
    def clear_relation_obtenir_critere_etudiant(self):
        self.relation_obtenir_critere = []

    def clear_relation_obtenir_critere_groupe(self):
        self.relation_obtenir_critere_groupe = []
    
    def get_apprentissage_associe(self):
        from EvalO.model import Apprentissage
        return Apprentissage.get_one(self.num_apprentissage)

    def get_num_apprentissage(self):
        return self.num_apprentissage

    def get_id_critere(self):
        return self.id_critere

    def get_nom_critere(self):
        return self.nom_critere

    def delete(self):
        db.session.delete(self)

    def get_bareme_critere(self):
        return self.bareme_critere

    def get_mode_evaluation(self):
        return self.mode_evaluation

    def get_num_evaluation(self):
        return self.num_evaluation

    def add(self):
        db.session.add(self)

    def set_relation_obtenir_critere(self, relation_obtenir_critere):
        self.relation_obtenir_critere = relation_obtenir_critere

    def set_relation_obtenir_critere_groupe(self, relation_obtenir_critere_groupe):
        self.relation_obtenir_critere_groupe = relation_obtenir_critere_groupe

    @classmethod
    def add_all(cls, criteres):
        db.session.add_all(criteres)

    @classmethod
    def get_one(cls, num_evaluation, id_critere):
        return db.session.query(cls).filter_by(num_evaluation=num_evaluation, id_critere=id_critere).first()
    
    @classmethod
    def get_available_id(cls) -> int:
        """
        Renvoie un id disponible de la table 
        Returns : (int)

        """
        ids_bd = {id_ for (id_,) in db.session.query(cls.id_critere).order_by(cls.id_critere).all()}
        print(ids_bd)
        if cache.get('new_sae'):
            evaluation = cache.get('new_sae')
            for critere in evaluation.get_relation_critere():
                ids_bd.add(critere.id_critere)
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

        all_critere = evaluation.get_relation_critere()
        
        for critere in all_critere:
            obtenir_critere = ObtenirCritere.get_one(etudiant.get_id_etudiant(), evaluation.get_num_evaluation(), critere.get_id_critere())
            if obtenir_critere is not None:
                total_etudiant += obtenir_critere.get_note_critere_etudiant()
            if critere.get_mode_evaluation() in ['individuel', 'mixte']:
                total += critere.get_bareme_critere()

        return total_etudiant, total
    
    @classmethod
    def get_points_groupe(cls, evaluation, groupe):
        total_etudiant = 0.0
        total = 0.0

        all_critere = evaluation.get_relation_critere()
        
        for critere in all_critere:
            obtenir_critere = ObtenirCritereGroupe.get_one(groupe.get_id_groupe(), evaluation.get_num_evaluation(), critere.get_id_critere())
            print(critere.get_mode_evaluation())
            if obtenir_critere is not None:
                total_etudiant += obtenir_critere.get_note_critere_groupe()
            if critere.get_mode_evaluation() in ['groupe', 'mixte']:
                total += critere.get_bareme_critere()
                print(total, total_etudiant)
            else:
                print(total, total_etudiant)

        return total_etudiant, total
    

    def __eq__(self, value):
        super().__eq__(value)
        return isinstance(value, Critere) and self.id_critere == value.id_critere and self.num_evaluation == value.num_evaluation

    def __hash__(self):
        return hash((self.id_critere, self.num_evaluation))