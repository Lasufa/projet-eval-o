from ..app import db
from sqlalchemy.orm import relationship
from sqlalchemy.sql.schema import ForeignKey
from sqlalchemy import Column, Integer, String, DateTime, Float, Boolean, Double

class ObtenirLivrableGroupe(db.Model):
    id_groupe = db.Column(db.Integer, primary_key=True)
    note_livrable_groupe = db.Column(db.Float)
    id_evaluation = db.Column(db.Integer, primary_key=True)

    relation_groupe = relationship("Groupe", back_populates="relation_obtenir_livrable_groupe")
    relation_livrable = relationship("Livrable", back_populates="relation_obtenir_livrable_groupe")

    def get_note_livrable_groupe(self) -> int:
        return self.note_livrable_groupe


    def __repr__(self):
        return '<NoteLivrableGroupe %d>' % (self.note_livrable_groupe)