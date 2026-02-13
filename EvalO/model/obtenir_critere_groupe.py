from ..app import db
from sqlalchemy.orm import relationship, InstrumentedAttribute
from sqlalchemy.sql.schema import ForeignKey
from EvalO.model.groupe import Groupe
from sqlalchemy import ForeignKeyConstraint

class ObtenirCritereGroupe(db.Model):

    __tablename__ = "OBTENIR_CRITERE_GROUPE"

    id_groupe = db.Column(db.Integer, ForeignKey("GROUPE.id_groupe"), primary_key=True)
    num_evaluation = db.Column(db.Integer, primary_key=True)
    id_critere = db.Column(db.Integer, primary_key=True)
    note_critere_groupe = db.Column(db.Float)


    __table_args__ = (
        ForeignKeyConstraint(
            ["id_critere", "num_evaluation"],
            ["CRITERE.id_critere", "CRITERE.num_evaluation"],
            ondelete="CASCADE"
        ),
    )

    relation_groupe = relationship("Groupe", back_populates="relation_obtenir_critere_groupe")
    relation_critere = relationship("Critere", back_populates="relation_obtenir_critere_groupe", foreign_keys=[id_critere])

    def __init__(self, id_groupe : int, id_critere : int, note_critere_groupe : float, num_evaluation: int):
        self.note_critere_groupe = note_critere_groupe
        self.id_groupe = id_groupe
        self.id_critere = id_critere
        self.note_critere_groupe = note_critere_groupe
        self.num_evaluation = num_evaluation

    def __repr__(self) -> str:
        return "<Note Groupe (%d): %.2f>" % (self.id_groupe, self.note_critere_groupe)

    def get_id_groupe(self):
        return self.id_groupe

    def get_note_critere_groupe(self):
        return self.note_critere_groupe

    def get_groupe(self) -> InstrumentedAttribute[Groupe]:
        return self.relation_groupe

    def add(self):
        db.session.add(self)

    @classmethod
    def get_one(cls, id_groupe, num_evaluation, id_critere):
        return db.session.query(cls).filter_by(id_groupe=id_groupe, num_evaluation=num_evaluation, id_critere=id_critere).first()

    def get_id_critere(self):
        return self.id_critere

    def get_num_evaluation(self):
        return self.num_evaluation
    
    def set_note_critere(self, note_critere_groupe : float):
        self.note_critere_groupe = note_critere_groupe