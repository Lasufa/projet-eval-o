from ..app import db
from sqlalchemy.orm import relationship
from sqlalchemy.sql.schema import ForeignKey

class ObtenirLivrableGroupe(db.Model):

    __tablename__ = "OBTENIR_LIVRABLE_GROUPE"

    id_groupe = db.Column(db.Integer, ForeignKey("GROUPE.id_groupe"), primary_key=True)
    id_livrable = db.Column(db.Integer, db.ForeignKey("LIVRABLE.id_livrable"), primary_key=True)
    note_livrable_groupe = db.Column(db.Float)

    relation_groupe = relationship("Groupe", back_populates="relation_obtenir_livrable_groupe")
    relation_livrable = relationship("Livrable", back_populates="relation_obtenir_livrable_groupe")

    def __init__(self, id_groupe : int, id_livrable : int, note_livrable_groupe : float):
        self.id_groupe = id_groupe
        self.id_livrable = id_livrable
        self.note_livrable_groupe = note_livrable_groupe

    def get_note_livrable_groupe(self) -> float:
        return self.note_livrable_groupe


    def __repr__(self) -> str:
        return '<NoteLivrableGroupe %d>' % self.note_livrable_groupe

    @classmethod
    def get_one(cls, id_groupe, id_livrable):
        return db.session.query(cls).filter_by(id_groupe=id_groupe, id_livrable=id_livrable).first()
    
    def set_note_livrable(self, note_livrable_groupe : float):
        self.note_livrable_groupe = note_livrable_groupe