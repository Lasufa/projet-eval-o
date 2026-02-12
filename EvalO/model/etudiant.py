from __future__ import annotations

from EvalO.model.bonus import Bonus
from EvalO.model.critere import Critere
from EvalO.model.livrable import Livrable

#from .. import Evaluation
from ..app import db, session
from sqlalchemy.orm import relationship
from sqlalchemy import or_
from EvalO.model.ressource import Ressource
from EvalO.model.competence import Competence
from EvalO.model.obtenir_total import ObtenirTotal
from hashlib import sha256
from flask_login import UserMixin


class Etudiant(db.Model, UserMixin):

    __tablename__ = 'ETUDIANT'

    id_etudiant = db.Column(db.Integer, primary_key=True, autoincrement=True)
    nom_etudiant = db.Column(db.String(30))
    prenom_etudiant = db.Column(db.String(30))
    annee_but = db.Column(db.Integer)
    mot_de_passe = db.Column(db.String(100))

    relation_appartenir = relationship("Appartenir", back_populates="relation_etudiant")
    relation_obtenir_total = relationship("ObtenirTotal", back_populates="relation_etudiant")
    relation_recevoir = relationship("Recevoir", back_populates="relation_etudiant")
    relation_remplir = relationship("Remplir", back_populates="relation_etudiant")
    relation_obtenir_bonus = relationship("ObtenirBonus", back_populates="relation_etudiant")
    relation_obtenir_critere = relationship("ObtenirCritere", back_populates="relation_etudiant")
    relation_obtenir_livrable = relationship("ObtenirLivrable", back_populates="relation_etudiant")

    def __init__(self, nom_etudiant : str, prenom_etudiant : str, annee_but : int, mot_de_passe : str, id_etudiant=None):
        if id_etudiant is not None:
            self.id_etudiant = id_etudiant
        self.nom_etudiant = nom_etudiant
        self.prenom_etudiant = prenom_etudiant
        self.annee_but = annee_but
        self.mot_de_passe = mot_de_passe

    def __repr__(self) -> str:
        return '<Etudiant %s %s de la promotion %d>' % (self.nom_etudiant, self.prenom_etudiant, self.annee_but)

    @classmethod
    def get_one(cls, id_etudiant) -> Etudiant:
        return db.session.query(cls).get(id_etudiant)

    @classmethod
    def get_one_or_404(cls, id_etudiant : int) -> Etudiant:
        return cls.query.get_or_404(id_etudiant)

    def get_id_etudiant(self) -> int:
        return self.id_etudiant

    def get_nom_etudiant(self) -> str:
        return self.nom_etudiant

    def get_prenom_etudiant(self) -> str:
        return self.prenom_etudiant

    def get_annee_but(self) -> int:
        return self.annee_but

    def get_notes_evaluations_ressource(self, id_ressource, nouvelle_evaluation: Evaluation=None) -> dict[Evaluation, float]:
        notes = {}
        for rec in self.relation_recevoir:
            eval_obj = rec.get_relation_evaluation()
            if eval_obj is None:
                continue
            if eval_obj.get_id_ressource() == id_ressource and (nouvelle_evaluation is None or eval_obj != nouvelle_evaluation):
                notes[eval_obj] = rec.get_note_finale()
        return notes

    def moyenne_ressource(self, ressource: Ressource) -> float|None:
        evaluations_ressource = self.get_notes_evaluations_ressource(ressource.get_id_ressource())
        notes, somme_coefs = 0.0, 0.0
        if not evaluations_ressource:
            return None
        for evaluation, note in evaluations_ressource.items():
            notes += note * evaluation.get_coef()
            somme_coefs += evaluation.get_coef()
        return round(notes / somme_coefs, 2) if somme_coefs > 0 else None

    def moyenne_competence(self, competence: Competence) -> float:
        ressources_competence = competence.get_ressources()
        notes, somme_coefs = 0.0, 0.0
        for ressource in ressources_competence:
            moyenne_res = self.moyenne_ressource(ressource)
            if moyenne_res is not None:
                coef = ressource.get_coef_ressource(competence.get_num_competence())
                notes += moyenne_res * coef
                somme_coefs += coef
        return round(notes / somme_coefs, 2) if somme_coefs > 0 else None

    @classmethod
    def moyennes_competences(cls, evaluations: dict[Competence, dict[Evaluation, float]]) -> dict[Competence, float]:
        moyennes_competences: dict[Competence, float] = {}
        for competence, evals in evaluations.items():
            notes, coefs = 0.0, 0.0
            for evaluation, note in evals.items():
                if note is not None:
                    notes += note * evaluation.get_coef()
                    coefs += evaluation.get_coef()
            if coefs > 0:
                moyennes_competences[competence] = round(notes / coefs, 2)
        return moyennes_competences

    def evolution_moyenne_competence(self, nouvelle_evaluation: Evaluation) -> dict[Competence, float]:
        ressource = nouvelle_evaluation.get_relation_ressource()
        competences=ressource.get_competences()

        evolution = {}
        for competence in competences:
            notes_avant = self.get_notes_evaluations_ressource(ressource.get_id_ressource(), nouvelle_evaluation=nouvelle_evaluation)
            if not notes_avant:
                evolution[competence] = 0.0
                continue
            moyenne_avant = sum(notes_avant.values()) / len(notes_avant)

            notes_apres = dict(notes_avant)
            for rec in self.relation_recevoir:
                evaluation = rec.get_relation_evaluation()
                if evaluation == nouvelle_evaluation:
                    notes_apres[evaluation] = rec.get_note_finale()
            moyenne_apres = sum(notes_apres.values()) / len(notes_apres)

            evolution[competence] = round(moyenne_apres - moyenne_avant, 2)

        return evolution

    def moyenne_generale(self) -> float|None:
        competences_but=Competence.all()
        total=0
        nb_valides=0
        for competence in competences_but:
            moyenne_c=self.moyenne_competence(competence)
            if moyenne_c is not None:
                total+=moyenne_c
                nb_valides+=1
        if nb_valides==0:
            return None
        return round(total/nb_valides, 2)
    
    def rang_competence(self, competence):
        promo_etudiants=Etudiant.query.filter_by(annee_but=self.annee_but).all()
        moyennes=[]
        for e in promo_etudiants:
            moyenne=e.moyenne_competence(competence)
            if moyenne is not None:
                moyennes.append((e.get_id_etudiant(), moyenne))
        moyennes.sort(key=lambda x: x[1], reverse=True)
        for i, (id_e, moyenne) in enumerate(moyennes, start=1):
            if id_e == self.id_etudiant:
                return i
        return None

    @classmethod
    def liste_etudiant(cls, promo_cible: int, etudiants_a_retirer) -> list:
        lesEtudiants = session.query(cls).filter(or_(cls.annee_but == promo_cible)).all()
        liste = []
        for etu in lesEtudiants:
            if etu not in etudiants_a_retirer:
                liste.append((etu.get_id_etudiant(), etu.get_nom_etudiant() + " " + etu.get_prenom_etudiant()))
        return liste

    @classmethod
    def get_etudiant(cls, id_etudiant):
        etudiant = session.query(cls).filter_by(id_etudiant=id_etudiant).first()
        return etudiant.get_nom_etudiant() + " " + etudiant.get_prenom_etudiant()

    def get_relation_appartenir(self):
        return self.relation_appartenir

    def add(self):
        db.session.add(self)

    def set_relation_recevoir(self, relation_recevoir):
        self.relation_recevoir = relation_recevoir

    @classmethod
    def add_all(cls, etudiants):
        db.session.add_all(etudiants)

    def get_mot_de_passe(self) -> str:
        """
        Renvoie le mot de passe encodé de la personne
        Returns : (str)

        """
        return self.mot_de_passe
    
    def set_mot_de_passe(self, mot_de_passe: str) -> None:
        """
        Modifie le mot de passe de la personne
        Args :
            mot_de_passe : (str) le nouveau mot de passe de la personne

        Returns : None

        """
        mot_de_passe_encode = sha256()
        mot_de_passe_encode.update(mot_de_passe.encode())
        self.mot_de_passe = mot_de_passe_encode.hexdigest()

    def get_id(self):
        return f"etudiant:{self.id_etudiant}"
    

    def get_pts_individuel(self, evaluation: Evaluation):
        total_etudiant = 0.0
        total = 0.0

        total_pts_etudiant_critere, total_pts_critere = Critere.get_points_individuel(evaluation, self)
        total_etudiant += total_pts_etudiant_critere
        total += total_pts_critere

        total_pts_etudiant_livrable, total_pts_livrable = Livrable.get_points_individuel(evaluation, self)
        total_etudiant += total_pts_etudiant_livrable
        total += total_pts_livrable

        total_pts_etudiant_bonus, _ = Bonus.get_points_individuel(evaluation, self)
        total_etudiant += total_pts_etudiant_bonus

        obtenir_total = ObtenirTotal.get_one(evaluation.get_num_evaluation(), self.id_etudiant)

        if obtenir_total and obtenir_total.get_note_git_etudiant() is not None:
            total_etudiant += obtenir_total.get_note_git_etudiant()

        print(f"total etudiant : {total_etudiant}, total : {total}")
        return total_etudiant, total
    



    
