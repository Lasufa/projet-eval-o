from ..app import db
from sqlalchemy.orm import relationship
from sqlalchemy.sql.schema import ForeignKey
from sqlalchemy import Column, Integer, String, DateTime, Float, Boolean, Double


class Critere(db.Model):

    tablename__ = 'critere'

    id_critere = db.Column(db.Integer, primary_key=True)
    nom_critere = db.Column(db.String(30))
    bareme_critere = db.Column(db.Double)
    critere_individuel = db.Column(db.String(1))
    num_apprentissage = db.Column(db.String(10), ForeignKey('apprentissage.numApprentissage'))
    num_evaluation = db.Column(db.Integer, ForeignKey('evaluation.numEvaluation'), primary_key=True)

    def __init__(self, nom_critere, bareme_critere, critere_individuel, num_apprentissage, num_evaluation):
        self.nom_critere = nom_critere
        self.bareme_critere = bareme_critere
        self.critere_individuel = critere_individuel
        self.num_apprentissage = num_apprentissage
        self.num_evaluation = num_evaluation

    def __repr__(self):
        return "<Critere (%d) %s>" % (self.id_critere, self.nom_critere)
