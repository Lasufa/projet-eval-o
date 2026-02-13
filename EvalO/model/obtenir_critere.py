from ..app import db
from sqlalchemy.orm import relationship
from sqlalchemy.sql.schema import ForeignKey
from sqlalchemy import ForeignKeyConstraint

class ObtenirCritere(db.Model):

    __tablename__ = "OBTENIR_CRITERE"

    id_etudiant = db.Column(db.Integer, ForeignKey("ETUDIANT.id_etudiant"), primary_key=True)
    num_evaluation = db.Column(db.Integer, primary_key=True)
    id_critere = db.Column(db.Integer , primary_key=True)
    note_critere_etudiant = db.Column(db.Float)
    feedback_critere = db.Column(db.String(500))


    __table_args__ = (
        ForeignKeyConstraint(
            ["id_critere", "num_evaluation"],
            ["CRITERE.id_critere", "CRITERE.num_evaluation"],
            ondelete="CASCADE"
        ),
    )

    relation_etudiant = relationship("Etudiant", back_populates="relation_obtenir_critere")
    relation_critere = relationship("Critere", back_populates="relation_obtenir_critere", foreign_keys=[id_critere])



    def __init__(self, id_etudiant : int, id_critere : int, note_critere_etudiant : float, num_evaluation: int, feedback_critere: str = ""):
        self.id_etudiant = id_etudiant
        self.id_critere = id_critere
        self.note_critere_etudiant = note_critere_etudiant
        self.num_evaluation = num_evaluation
        self.feedback_critere = feedback_critere

    def __repr__(self) -> str:
        return "<Note Etudiant %d>" % self.id_etudiant + str(self.note_critere_etudiant) 

    def set_feedback_critere(self, feedback_critere):
        self.feedback_critere = feedback_critere

    def get_feedback_critere(self):
        return self.feedback_critere

    def get_id_etudiant(self):
        return self.id_etudiant

    def get_note_critere_etudiant(self):
        return self.note_critere_etudiant

    def add(self):
        db.session.add(self)

    def get_id_critere(self):
        return self.id_critere
    
    def get_num_evaluation(self):
        return self.num_evaluation

    @classmethod
    def get_one(cls, id_etudiant, num_evaluation, id_critere):
        return db.session.query(cls).filter_by(id_etudiant=id_etudiant, num_evaluation=num_evaluation, id_critere=id_critere).first()
    
    def set_note_critere(self, note_critere_etudiant : float):
        self.note_critere_etudiant = note_critere_etudiant