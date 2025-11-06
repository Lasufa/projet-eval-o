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

    def get_notes_evaluations_ressource(self, id_ressource: int) -> dict[Evaluation, float]:
        evaluations={}
        for reception_note in self.relation_recevoir:
            evaluation=Evaluation.query.get(reception_note.get_num_evaluation())
            if evaluation.get_ressource()==id_ressource and evaluation.est_note():
                evaluations[evaluation]=reception_note.get_note_finale()
        return evaluations


    def moyenne_ressource(self, ressource: Ressource) -> float:
        evaluations_ressource=self.get_notes_evaluations_ressource(ressource.get_id_ressource())
        somme_coefs=0
        notes=0
        for evaluation in evaluations_ressource:
            notes+=(evaluations_ressource[evaluation]*evaluation.get_coef())
            somme_coefs+=evaluation.get_coef()
        return notes/somme_coefs

    def moyenne_competence(self, competence: Competence) -> float:
        ressources_competence=competence.get_ressources()
        moyennes_ressources={} # dict[Ressource, tuple[note_ressource, coef_ressource]]
        for ressource in ressources_competence:
            moyennes_ressources[ressource]=(self.moyenne_ressource(ressource), ressource.get_coef_ressource(competence.get_num_competence()))

        somme_coefs=0
        notes=0
        for moyenne in moyennes_ressources.values():
            notes+=moyenne[0]*moyenne[1]
            somme_coefs+=moyenne[1]
        return notes/somme_coefs

    def evaluations_competences(self):
        evaluations_competences: dict[Competence, dict[Evaluation, float]] = {}
        for evaluation in evaluations:
            if evaluation != nouvelle_evaluation:
                for competence in evaluation.competences_evaluation():
                    evaluations_competences[competence][evaluation] = evaluation.note_etudiant(self.id_etudiant)

    def evolution_moyenne_competence(self, nouvelle_evaluation: Evaluation) -> float:
        evaluations=Evaluation.query.all()
        evaluations_competences: dict[Competence, dict[Evaluation, float]]={}
        for evaluation in evaluations:
            if evaluation!=nouvelle_evaluation:
                for competence in evaluation.competences_evaluation():
                    evaluations_competences[competence][evaluation]=evaluation.note_etudiant(self.id_etudiant)

        moyennes_competences_actuelle: dict[Competence, float]={}
        for competence in evaluations_competences:
            moyennes_competences_actuelle[competence]=self.moyenne_competence(competence)

        evolution_moyennes: dict[Competence, float]={}
        for competence in moyennes_competences_actuelle:
            evolution_moyennes[competence]=


    def moyenne_generale(self):
        competences_but=Competence.query.all()
        notes=0
        nb_notes=len(competences_but)
        for competence in competences_but:
            notes+=self.moyenne_competence(competence)
        return notes/nb_notes