from flask_wtf import FlaskForm
from wtforms import StringField, HiddenField, PasswordField
from wtforms.validators import DataRequired
from EvalO.model import Etudiant, Enseignant
from hashlib import sha256

class LoginEnseignantForm(FlaskForm):
    nom_enseignant = StringField('Identifiant', validators=[DataRequired()])
    mot_de_passe = PasswordField('Mot de passe', validators=[DataRequired()])
    next = HiddenField()

    def get_authenticated_enseignant(self):
        if not self.nom_enseignant.data or not self.mot_de_passe.data:
            return None
        un_enseignant = Enseignant.query.filter_by(nom_enseignant=self.nom_enseignant.data).first()
        if un_enseignant is None:
            return None
        m = sha256()
        m.update(self.mot_de_passe.data.encode())
        passwd = m.hexdigest()
        print(passwd)
        print(un_enseignant.mot_de_passe)
        if passwd == un_enseignant.mot_de_passe:
            return un_enseignant
        return None

    def set_nom_enseignant(self, nom_enseignant):
        self.nom_enseignant.data=nom_enseignant

    def set_mot_de_passe(self, mot_de_passe):
        self.mot_de_passe.data=mot_de_passe
    
    def get_nom_enseignant(self):
        return self.nom_enseignant.data
    
    def get_mot_de_passe(self):
        return self.mot_de_passe.data
    
    def get_next(self):
        return self.next.data


class LoginEtudiantForm(FlaskForm):
    nom_etudiant = StringField('Identifiant', validators=[DataRequired()])
    mot_de_passe = PasswordField('Mot de passe', validators=[DataRequired()])
    next = HiddenField()

    def get_authenticated_etudiant(self):
        if not self.nom_etudiant.data or not self.mot_de_passe.data:
            return None
        un_etudiant = Etudiant.query.filter_by(nom_etudiant=self.nom_etudiant.data).first()
        if un_etudiant is None:
            return None
        m = sha256()
        m.update(self.mot_de_passe.data.encode())
        passwd = m.hexdigest()
        if passwd == un_etudiant.mot_de_passe:
            return un_etudiant
        return None

    def set_nom_etudiant(self, nom_etudiant):
        self.nom_etudiant.data = nom_etudiant

    def set_mot_de_passe(self, mot_de_passe):
        self.mot_de_passe.data = mot_de_passe
    
    def get_nom_etudiant(self):
        return self.nom_etudiant.data
    
    def get_mot_de_passe(self):
        return self.mot_de_passe.data
    
    def get_next(self):
        return self.next.data