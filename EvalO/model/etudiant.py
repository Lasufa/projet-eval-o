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
        self.id_etudiant = id_etudiant
        self.nom_etudiant = nom_etudiant
        self.prenom_etudiant = prenom_etudiant
        self.annee_but = annee_but

        if id_etudiant is not None:
            self.id_etudiant = id_etudiant    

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

    def get_notes_evaluations_ressource(self, id_ressource: int, exclude_evaluation: Evaluation = None) -> dict[
        Evaluation, float]:
        evaluations = {}
        for reception_note in self.relation_recevoir:
            evaluation = db.session.get(Evaluation, reception_note.get_num_evaluation())
            if evaluation is not None and evaluation.get_id_ressource() == id_ressource:
                if exclude_evaluation is not None and evaluation.num_evaluation == exclude_evaluation.num_evaluation:
                    continue
                evaluations[evaluation] = reception_note.get_note_finale()
        return evaluations

    def moyenne_ressource(self, ressource: Ressource, exclude_evaluation: Evaluation = None) -> float:
        evaluations_ressource = self.get_notes_evaluations_ressource(ressource.get_id_ressource(), exclude_evaluation)
        notes, somme_coefs = 0.0, 0.0
        if not evaluations_ressource:
            return None
        for evaluation, note in evaluations_ressource.items():
            notes += note * evaluation.get_coef()
            somme_coefs += evaluation.get_coef()
        return notes / somme_coefs

    def moyenne_competence(self, competence: Competence, exclude_evaluation: Evaluation = None) -> float:
        ressources_competence = competence.get_ressources()
        notes, somme_coefs = 0.0, 0.0
        for ressource in ressources_competence:
            moyenne_res = self.moyenne_ressource(ressource, exclude_evaluation)
            if moyenne_res is not None:
                coef = ressource.get_coef_ressource(competence.num_competence)
                notes += moyenne_res * coef
                somme_coefs += coef
        return notes / somme_coefs if somme_coefs > 0 else None

    def evaluations_competences_actuelle(self, nouvelle_evaluation: Evaluation) -> dict[Competence, dict[Evaluation, float]]:
        evaluations_competences: dict[Competence, dict[Evaluation, float]] = {}
        for evaluation in Evaluation.query.all():
            # Ignorer la nouvelle évaluation
            if evaluation.num_evaluation == nouvelle_evaluation.num_evaluation:
                continue
            for competence in evaluation.competences_evaluation():
                if competence not in evaluations_competences:
                    evaluations_competences[competence] = {}
                evaluations_competences[competence][evaluation] = evaluation.note_etudiant(self.id_etudiant)
        return evaluations_competences

    def evaluations_competences_avec_nouvelle(self) -> dict[Competence, dict[Evaluation, float]]:
        evaluations_competences: dict[Competence, dict[Evaluation, float]] = {}
        for evaluation in Evaluation.query.all():
            for competence in evaluation.competences_evaluation():
                if competence not in evaluations_competences:
                    evaluations_competences[competence] = {}
                evaluations_competences[competence][evaluation] = evaluation.note_etudiant(self.id_etudiant)
        return evaluations_competences

    def moyennes_competences(self, evaluations: dict[Competence, dict[Evaluation, float]]) -> dict[Competence, float]:
        moyennes_competences: dict[Competence, float] = {}
        for competence, evals in evaluations.items():
            notes, coefs = 0.0, 0.0
            for evaluation, note in evals.items():
                if note is not None:
                    notes += note * evaluation.get_coef()
                    coefs += evaluation.get_coef()
            if coefs > 0:
                moyennes_competences[competence] = notes / coefs
        return moyennes_competences

    def evolution_moyenne_competence(self, nouvelle_evaluation: Evaluation) -> dict[Competence, float]:
        evolution = {}
        for comp in Competence.query.all():  # On prend toutes les compétences
            moyenne_avant = self.moyenne_competence(comp, exclude_evaluation=nouvelle_evaluation)
            moyenne_apres = self.moyenne_competence(comp)
            if moyenne_avant is not None and moyenne_apres is not None:
                evolution[comp] = moyenne_apres - moyenne_avant
        return evolution

    def moyenne_generale(self):
        competences_but=Competence.query.all()
        notes=0
        nb_notes=len(competences_but)
        for competence in competences_but:
            notes+=self.moyenne_competence(competence)
        return notes/nb_notes