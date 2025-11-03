from ..app import db
from sqlalchemy.orm import relationship
from sqlalchemy.sql.schema import ForeignKey
from sqlalchemy import Column, Integer, String, DateTime, Float, Boolean, Double

class Ressource(db.Model):

    __tablename__ = 'ressource'

    id_ressource = db.Column(db.Integer, primary_key=True)
    nom_ressource = db.Column(db.String(30))
    est_sae = db.Column(db.Boolean)
    est_en_groupe = db.Column(db.Boolean)

    relation_associer = relationship("Associer", back_populates="relation_ressource")
    relation_posseder = relationship("Posseder", back_populates="relation_ressource")

    def __repr__(self):
        return "Ressource (%d) %s" % (self.id_ressource, self.nom_ressource)
