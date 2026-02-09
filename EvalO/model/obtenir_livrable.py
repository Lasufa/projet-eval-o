from ..app import db
from sqlalchemy.orm import relationship
from sqlalchemy.sql.schema import ForeignKey

class ObtenirLivrable(db.Model):

    __tablename__ = "OBTENIR_LIVRABLE"

    id_etudiant = db.Column(db.Integer, ForeignKey("ETUDIANT.id_etudiant"), primary_key=True)
    note_livrable_etudiant = db.Column(db.Float)
    id_livrable = db.Column(db.Integer, db.ForeignKey("LIVRABLE.id_livrable"), primary_key=True)
    
    relation_etudiant = relationship("Etudiant", back_populates="relation_obtenir_livrable")
    relation_livrable = relationship("Livrable", back_populates="relation_obtenir_livrable")

    def __init__(self, id_etudiant: int, id_livrable: int, note_livrable_etudiant: float):
        self.id_etudiant = id_etudiant
        self.id_livrable = id_livrable
        self.note_livrable_etudiant = note_livrable_etudiant

    def get_note_livrable_etudiant(self) -> float:
        return self.note_livrable_etudiant


    def __repr__(self) -> str:
        return '<NoteLivrableEtudiant %d>' % self.note_livrable_etudiant

    @classmethod
    def get_one(cls, id_etudiant, id_livrable):
        return db.session.query(cls).filter_by(id_etudiant=id_etudiant, id_livrable=id_livrable).first()
    
    def set_note_livrable(self, note_livrable_etudiant : float):
        self.note_livrable_etudiant = note_livrable_etudiant
