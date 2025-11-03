from ..app import db
from sqlalchemy.orm import relationship
from sqlalchemy.sql.schema import ForeignKey
from sqlalchemy import Column, Integer, String, DateTime, Float, Boolean, Double


# class ObtenirBonus(db.Model):
#     id_etudiant = db.Column(db.Integer, primary_key=True)
#     note_bonus_etudiant = db.Column(db.Float)
#     id_evaluation = db.Column(db.Integer, primary_key=True)

#     def get_note_bonus_etudiant(self) -> float:
#         return self.note_bonus_etudiant


#     def __repr__(self):
#         return '<NoteBonusEtudiant %d>' % (self.note_bonus_etudiant)

# class ObtenirBonusGroupe(db.Model):
#     id_groupe = db.Column(db.Integer, primary_key=True)
#     note_bonus_groupe = db.Column(db.Float)
#     id_evaluation = db.Column(db.Integer, primary_key=True)

#     def get_note_bonus_groupe(self) -> float:
#         return self.note_bonus_groupe

#     def __repr__(self):
#         return '<NoteBonusGroupe %d>' % (self.note_bonus_groupe)


# class ObtenirLivrable(db.Model):
#     id_etudiant = db.Column(db.Integer, primary_key=True)
#     note_livrable_etudiant = db.Column(db.Float)
#     id_evaluation = db.Column(db.Integer, primary_key=True)


#     def get_note_livrable_etudiant(self) -> float:
#         return self.note_livrable_etudiant


#     def __repr__(self):
#         return '<NoteLivrableEtudiant %d>' % (self.note_livrable_etudiant)

# class ObtenirLivrableGroupe(db.Model):
#     id_groupe = db.Column(db.Integer, primary_key=True)
#     note_livrable_groupe = db.Column(db.Float)
#     id_evaluation = db.Column(db.Integer, primary_key=True)

#     def get_note_livrable_groupe(self) -> int:
#         return self.note_livrable_groupe


#     def __repr__(self):
#         return '<NoteLivrableGroupe %d>' % (self.note_livrable_groupe)


# class ObtenirCritere(db.Model):
#     id_etudiant = db.Column(db.Integer)
#     id_critere = db.Column(db.Integer)
#     note_critere_etudiant = db.Column(db.Integer)

#     def __repr__(self):
#         return "<Note Etudiant %d>" % self.id_etudiant

# class ObtenirCritereGroupe(db.Model):
#     id_groupe = db.Column(db.Integer)
#     id_critere = db.Column(db.Integer)
#     note_critere_groupe = db.Column(db.Integer)

#     def __repr__(self):
#         return "<Note Groupe %d>" % self.id_groupe
