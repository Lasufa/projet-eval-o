from ..app import db, session
from sqlalchemy.orm import relationship
from sqlalchemy.sql.schema import ForeignKey
from sqlalchemy import Column, Integer, String, DateTime, Float, Boolean, Double
from EvalO.model.evaluation import Evaluation
from EvalO.model.ressource import Ressource
from EvalO.model.competence import Competence


class Etudiant(db.Model):

    __tablename__ = 'etudiant'

    id_etudiant = db.Column(db.Integer, primary_key=True, autoincrement=True)
    nom_etudiant = db.Column(db.String(30))
    prenom_etudiant = db.Column(db.String(30))
    annee_but = db.Column(db.Integer)

    relation_appartenir = relationship("Appartenir", back_populates="relation_etudiant")
    relation_obtenir_total = relationship("ObtenirTotal", back_populates="relation_etudiant")
    relation_recevoir = relationship("Recevoir", back_populates="relation_etudiant")
    relation_remplir = relationship("Remplir", back_populates="relation_etudiant")
    relation_obtenir_bonus = relationship("ObtenirBonus", back_populates="relation_etudiant")
    relation_obtenir_critere = relationship("ObtenirCritere", back_populates="relation_etudiant")
    relation_obtenir_livrable = relationship("ObtenirLivrable", back_populates="relation_etudiant")

    def __init__(self, nom_etudiant : str, prenom_etudiant : str, annee_but : int, id_etudiant=None):
        if id_etudiant is not None:
            self.id_etudiant = id_etudiant
        self.nom_etudiant = nom_etudiant
        self.prenom_etudiant = prenom_etudiant
        self.annee_but = annee_but

    def __repr__(self) -> str:
        return '<Etudiant %s %s de la promotion %d>' % (self.nom_etudiant, self.prenom_etudiant, self.annee_but)

    def get_id_etudiant(self) -> int:
        return self.id_etudiant

    def get_nom_etudiant(self) -> str:
        return self.nom_etudiant

    def get_prenom_etudiant(self) -> str:
        return self.prenom_etudiant

    def get_annee_but(self) -> int:
        return self.annee_but

    def get_notes_evaluations_ressource(self, id_ressource: int) -> dict[Evaluation, float]:
        evaluations={}
        for reception_note in self.relation_recevoir:
            evaluation=Evaluation.query.get(reception_note.get_num_evaluation())
            if evaluation is None:
                continue
            if (evaluation.get_ressource() 
                and evaluation.get_ressource().get_id_ressource()==id_ressource
                and evaluation.est_note()):
                evaluations[evaluation] = reception_note.get_note_finale()
        return evaluations

    def moyenne_ressource(self, ressource: Ressource) -> float:
        evaluations_ressource=self.get_notes_evaluations_ressource(ressource.get_id_ressource())
        somme_coefs=0
        notes=0
        for evaluation in evaluations_ressource:
            notes+=evaluations_ressource[evaluation]*evaluation.get_coef()
            somme_coefs+=evaluation.get_coef()
        if somme_coefs==0:
            return None
        return notes/somme_coefs

    def moyenne_competence(self, competence: Competence) -> float:
        ressources_competence=competence.get_ressources()
        moyennes_ressources={}
        for ressource in ressources_competence:
            moyenne_r=self.moyenne_ressource(ressource)
            coef_r=ressource.get_coef_ressource(competence.get_num_competence())
            if moyenne_r is not None:
                moyennes_ressources[ressource]=(moyenne_r, coef_r)
        somme_coefs=sum(coef for _,coef in moyennes_ressources.values())
        if somme_coefs==0:
            return None
        notes=sum(moy*coef for moy, coef in moyennes_ressources.values())
        return notes/somme_coefs

    def moyenne_generale(self):
        competences_but=Competence.query.all()
        total=0
        nb_valides=0
        for competence in competences_but:
            moyenne_c=self.moyenne_competence(competence)
            if moyenne_c is not None:
                total+=moyenne_c
                nb_valides+=1
        if nb_valides==0:
            return None
        return total/nb_valides
    
    def rang_competence(self, competence):
        promo_etudiants=Etudiant.query.filter_by(annee_but=self.annee_but).all()
        moyennes=[]
        for e in promo_etudiants:
            moyenne=e.moyenne_competence(competence)
            if moyenne is not None:
                moyennes.append((e.id_etudiant, moyenne))
        moyennes.sort(key=lambda x: x[1], reverse=True)
        for i, (id_e, moyenne) in enumerate(moyennes, start=1):
            if id_e == self.id_etudiant:
                return i
        return None