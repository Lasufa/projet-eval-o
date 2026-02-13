from __future__ import annotations
from EvalO.model.bonus import Bonus
from EvalO.model.livrable import Livrable
from ..app import db, session
from sqlalchemy.orm import relationship
from sqlalchemy.sql.schema import ForeignKey
from EvalO.model.grille_info import GrilleInfo
from EvalO.model.appartenir import Appartenir

class Groupe(db.Model):

    __tablename__ = 'GROUPE'

    id_groupe = db.Column(db.Integer, primary_key=True, autoincrement=True)
    nom_groupe = db.Column(db.String(30))
    note_groupe = db.Column(db.Float, default=None)
    note_git = db.Column(db.Float, default=None)
    nb_etu_max_groupe = db.Column(db.Integer, default=2)
    lien_git = db.Column(db.String(100), default=None)
    num_evaluation = db.Column(db.Integer, ForeignKey('EVALUATION.num_evaluation'))

    relation_appartenir = relationship("Appartenir", back_populates="relation_groupe")
    relation_evaluation = relationship("Evaluation", back_populates="relation_groupe")
    relation_obtenir_bonus_groupe = relationship("ObtenirBonusGroupe", back_populates="relation_groupe")
    relation_obtenir_critere_groupe = relationship("ObtenirCritereGroupe", back_populates="relation_groupe")
    relation_obtenir_livrable_groupe = relationship("ObtenirLivrableGroupe", back_populates="relation_groupe")

    def __init__(self, nom_groupe : str, nb_etu_max_groupe :int, num_evaluation :int, lien_git: str=None, note_groupe: float = None, note_git: float = None):
        self.nom_groupe = nom_groupe
        self.note_groupe = note_groupe
        self.note_git = note_git
        self.nb_etu_max_groupe = nb_etu_max_groupe
        self.num_evaluation = num_evaluation
        self.lien_git = lien_git

    def bd_to_grille_groupe(self) -> GrilleInfo:
        pass

    def get_note_git_groupe(self):
        return self.note_git

    def get_id_groupe(self) -> int:
        return self.id_groupe
    
    def get_nom_groupe(self) -> str:
        return self.nom_groupe

    def get_id_etudiants(self) -> list[int]:
        etudiants=Appartenir.query.filter_by(id_groupe=self.id_groupe).all()
        id_etudiants=[]
        for etudiant_groupe in etudiants:
            id_etudiants.append(etudiant_groupe.get_id_etudiant())
        return id_etudiants

    def __repr__(self) -> str:
        return '<Groupe %s %s %s %s>' % (self.nom_groupe, self.note_groupe, self.nb_etu_max_groupe, self.num_evaluation)

    @classmethod
    def liste_groupe(cls, num_evaluation: int) -> list:
        les_groupes = session.query(cls).filter(cls.num_evaluation == num_evaluation).all()
        liste_des_groupes = []
        for grp in les_groupes:
            liste_des_groupes.append((grp.get_id_groupe(), grp.get_nom_groupe()))
        return liste_des_groupes
    
    @classmethod
    def liste_groupe_ameliore(cls, num_evaluation: int, groupe_a_retirer) -> list:
        les_groupes = session.query(cls).filter(cls.num_evaluation == num_evaluation).all()
        liste_des_groupes = []
        for grp in les_groupes:
            if grp.get_id_groupe() not in groupe_a_retirer:
                liste_des_groupes.append((grp.get_id_groupe(), grp.get_nom_groupe()))
        print(liste_des_groupes)
        return liste_des_groupes

    def set_lien_git(self, lien_git: str) -> None:
        self.lien_git = lien_git

    @classmethod
    def get_one(cls, id_groupe):
        return db.session.query(cls).get(id_groupe)
    
    @classmethod
    def all(cls):
        return db.session.query(cls).all()
    
    def membres_du_groupe(self) -> list[Etudiant]:
        from EvalO.model.etudiant import Etudiant
        membres = []
        relations = Appartenir.query.filter_by(id_groupe=self.id_groupe).all()
        for relation in relations:
            membres.append(Etudiant.get_one(relation.get_id_etudiant()))
        return membres

    def get_num_evaluation(self):
        return self.num_evaluation

    def get_nb_etu_max_groupe(self):
        return self.nb_etu_max_groupe

    def add(self):
        db.session.add(self)

    def delete(self):
        relation_obtenir_bonus_groupe = self.get_relation_obtenir_bonus_groupe()
        relation_obtenir_critere_groupe = self.get_relation_obtenir_critere_groupe()
        relation_obtenir_livrable_groupe = self.get_relation_obtenir_livrable_groupe()

        for relation in relation_obtenir_bonus_groupe:
            db.session.delete(relation)
            
        
        for relation in relation_obtenir_critere_groupe:
            db.session.delete(relation)

        for relation in relation_obtenir_livrable_groupe:
            db.session.delete(relation)

        db.session.delete(self)
        db.session.commit()

    def get_relation_evaluation(self):
        return self.relation_evaluation

    def get_lien_git(self):
        return self.lien_git

    def get_note_groupe(self):
        return self.note_groupe

    def set_id_groupe(self, id_groupe):
        self.id_groupe = id_groupe

    def set_note_groupe(self, note_groupe):
        self.note_groupe = note_groupe


    def get_note_git(self):
        return self.note_git

    def set_note_git(self, note_git):
        self.note_git = note_git

    def get_relation_appartenir(self):
        return self.relation_appartenir
    
    def get_relation_obtenir_bonus_groupe(self):
        return self.relation_obtenir_bonus_groupe
    
    def get_relation_obtenir_critere_groupe(self):
        return self.relation_obtenir_critere_groupe
    
    def get_relation_obtenir_livrable_groupe(self):
        return self.relation_obtenir_livrable_groupe
    
    def get_pts_groupe(self, evaluation):
        total_groupe = 0.0
        total = 0.0

        from EvalO.model import Critere

        total_pts_groupe_critere, total_pts_groupe = Critere.get_points_groupe(evaluation, self)
        total_groupe += total_pts_groupe_critere
        total += total_pts_groupe

        from EvalO.model import Livrable

        total_pts_groupe_livrable, total_pts_livrable = Livrable.get_points_groupe(evaluation, self)
        total_groupe += total_pts_groupe_livrable
        total += total_pts_livrable

        from EvalO.model import Bonus

        total_pts_groupe_bonus, _ = Bonus.get_points_groupe(evaluation, self)
        total_groupe += total_pts_groupe_bonus

        if self.note_git is not None:
            total_groupe += self.note_git

        return total_groupe, total