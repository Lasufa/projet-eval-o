from EvalO.model.groupe import Groupe
from ..app import db
from sqlalchemy.orm import relationship
from sqlalchemy.sql.schema import ForeignKey
from sqlalchemy import Column, Integer, String, DateTime, Float, Boolean, Double
from EvalO.model.evaluation import Evaluation
from EvalO.model.etudiant import Etudiant
from EvalO.model.groupe import Groupe
from EvalO.model.grille_info import GrilleInfo
from EvalO.model.grille_note import GrilleNote
from hashlib import sha256
from flask_login import UserMixin

class Enseignant(db.Model, UserMixin):

    __tablename__ = 'ENSEIGNANT'

    id_enseignant = db.Column(db.Integer, primary_key=True, autoincrement=True)
    nom_enseignant = db.Column(db.String(30))
    prenom_enseignant = db.Column(db.String(30))
    mot_de_passe = db.Column(db.String(100))

    relation_remplir = relationship("Remplir", back_populates="relation_enseignant")

    def __init__(self, nom_enseignant: str, prenom_enseignant: str, mot_de_passe : str):
        self.nom_enseignant = nom_enseignant
        self.prenom_enseignant = prenom_enseignant
        self.mot_de_passe = mot_de_passe

    def get_id_enseignant(self) -> int:
        return self.id_enseignant
    
    def get_nom_enseignant(self) -> str:
        return self.nom_enseignant
    
    def get_prenom_enseignant(self) -> str:
        return self.prenom_enseignant

    def grille_to_bd(self, grille : GrilleNote) -> None:
        pass

    def bd_to_grille_groupe(self, evaluation: Evaluation, groupe: Groupe) -> None:
        pass

    def bd_to_grille_etu(self, evaluation: Evaluation, etudiant: Etudiant) -> None:
        pass

    def ajouter_evaluation_simple_bd(self, evaluation: Evaluation) -> None:
        pass

    def grille_note_to_bd(self) -> GrilleNote:
        pass

    def grille_info_to_bd(self) -> GrilleInfo:
        pass

    def __repr__(self) -> str:
        return '<Enseignant %s %s>' % (self.nom_enseignant, self.prenom_enseignant)

    def add(self):
        db.session.add(self)

    @classmethod
    def get_one(cls, id_enseignant):
        return db.session.query(cls).filter_by(id_enseignant=id_enseignant).first()

    def get_mot_de_passe(self) -> str:
        """
        Renvoie le mot de passe encodé de la personne
        Returns : (str)

        """
        return self.mot_de_passe
    
    def set_mot_de_passe(self, mot_de_passe: str) -> None:
        """
        Modifie le mot de passe de la personne
        Args :
            mot_de_passe : (str) le nouveau mot de passe de la personne

        Returns : None

        """
        mot_de_passe_encode = sha256()
        mot_de_passe_encode.update(mot_de_passe.encode())
        self.mot_de_passe = mot_de_passe_encode.hexdigest()

    def get_id(self):
        return f"enseignant:{self.id_enseignant}"
