from ..app import db
from sqlalchemy.orm import relationship
from sqlalchemy.sql.schema import ForeignKey

class ObtenirBonusGroupe(db.Model):

    __tablename__ = 'OBTENIR_BONUS_GROUPE'

    id_groupe = db.Column(db.Integer, ForeignKey("GROUPE.id_groupe"), primary_key=True)
    id_bonus = db.Column(db.Integer, ForeignKey("BONUS.id_bonus"), primary_key=True)
    note_bonus_groupe = db.Column(db.Float)

    relation_groupe = relationship("Groupe", back_populates="relation_obtenir_bonus_groupe")
    relation_bonus = relationship("Bonus", back_populates="relation_obtenir_bonus_groupe")

    def __init__(self, id_groupe : int, id_bonus : int, note_bonus_groupe : float):
        self.id_groupe = id_groupe
        self.id_bonus = id_bonus
        self.note_bonus_groupe = note_bonus_groupe

    def get_id_groupe(self) -> int:
        return self.id_groupe

    def get_note_bonus_groupe(self) -> float:
        return self.note_bonus_groupe

    def __repr__(self) -> str:
        return '<NoteBonusGroupe %d>' % self.note_bonus_groupe

    def get_id_bonus(self):
        return self.id_bonus

    @classmethod
    def get_one(cls, id_groupe, id_bonus):
        return db.session.query(cls).filter_by(id_groupe=id_groupe, id_bonus=id_bonus).first()
    
    def set_note_bonus(self, note_bonus_groupe : float):
        self.note_bonus_groupe = note_bonus_groupe