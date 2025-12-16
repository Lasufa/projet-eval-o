from ..app import db, session
from sqlalchemy import and_
from sqlalchemy.orm import relationship
from sqlalchemy.sql.schema import ForeignKey
from sqlalchemy import Column, Integer, String, DateTime, Float, Boolean, Double

class Ressource(db.Model):

    __tablename__ = 'ressource'

    id_ressource = db.Column(db.Integer, primary_key=True, autoincrement=True)
    nom_ressource = db.Column(db.String(100))
    promo_cible = db.Column(db.Integer)
    est_sae = db.Column(db.Boolean)
    est_en_groupe = db.Column(db.Boolean)
    semestre_ressource = db.Column(db.Integer)

    relation_posseder = relationship("Posseder", back_populates="relation_ressource")
    relation_evaluation = relationship("Evaluation", back_populates="relation_ressource")

    def __init__(self, nom_ressource : str, promo_cible : int , est_sae: bool, est_en_groupe, semsestre_ressource: bool):
        self.nom_ressource = nom_ressource
        self.promo_cible = promo_cible
        self.est_sae = est_sae
        self.est_en_groupe = est_en_groupe
        self.semestre_ressource = semsestre_ressource

    def __repr__(self) -> str:
        return "Ressource (%d) %s" % (self.id_ressource, self.nom_ressource)

    def get_id_ressource(self):
        return self.id_ressource

    def get_relation_posseder(self):
        return self.relation_posseder

    def get_coef_ressource(self, num_competence: int) -> float:
        for possede_ressources in self.relation_posseder:
            if possede_ressources.get_num_competence()==num_competence:
                return possede_ressources.get_coef_ressource()
        return None

    def get_competences(self):
        competences = []
        for possede_competence in self.relation_posseder:
            competences.append(possede_competence.get_relation_competence())
        return competences

    @classmethod
    def liste_ressource(cls, promo_cible: int) -> list:
        les_ressources = session.query(cls).filter(and_(cls.promo_cible == promo_cible, cls.est_sae == False)).all()
        liste_des_ressources = []
        for res in les_ressources:
            liste_des_ressources.append((res.id_ressource, res.nom_ressource))
        return liste_des_ressources

    @classmethod
    def liste_ressource_sae(cls, promo_cible: int) -> list:
        les_ressources = session.query(cls).filter(
            and_(cls.promo_cible == promo_cible, cls.est_sae == True)).all()
        liste_des_ressources = []
        for res in les_ressources:
            liste_des_ressources.append((res.id_ressource,
                                         res.nom_ressource + " (en groupe)" if res.est_en_groupe else res.nom_ressource + " (individuel)"))
        return liste_des_ressources
