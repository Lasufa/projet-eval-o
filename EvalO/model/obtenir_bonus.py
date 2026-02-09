from ..app import db
from sqlalchemy.orm import relationship
from sqlalchemy.sql.schema import ForeignKey

class ObtenirBonus(db.Model):

    __tablename__ = "OBTENIR_BONUS"

    id_etudiant = db.Column(db.Integer, ForeignKey("ETUDIANT.id_etudiant"), primary_key=True)
    note_bonus_etudiant = db.Column(db.Float)
    id_bonus = db.Column(db.Integer, ForeignKey("BONUS.id_bonus"), primary_key=True)

    relation_etudiant = relationship("Etudiant", back_populates="relation_obtenir_bonus")
    relation_bonus = relationship("Bonus", back_populates="relation_obtenir_bonus")

    def __init__(self, id_etudiant: int, id_bonus: int, note_bonus_etudiant: float):
        self.id_etudiant = id_etudiant
        self.id_bonus = id_bonus
        self.note_bonus_etudiant = note_bonus_etudiant

    def get_note_bonus_etudiant(self, ) -> float:
        return self.note_bonus_etudiant


    def __repr__(self) -> str:
        return '<NoteBonusEtudiant %d>' % self.note_bonus_etudiant

    def get_id_etudiant(self):
        return self.id_etudiant

    def get_id_bonus(self):
        return self.id_bonus

    @classmethod
    def get_one(cls, id_etudiant, id_bonus):
        return db.session.query(cls).filter_by(id_etudiant=id_etudiant, id_bonus=id_bonus).first()
    
    def set_note_bonus(self, note_bonus_etudiant : float):
        self.note_bonus_etudiant = note_bonus_etudiant