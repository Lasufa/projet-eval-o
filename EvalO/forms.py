from flask_wtf import FlaskForm
from wtforms import StringField, FloatField, TextAreaField, SelectField, HiddenField, PasswordField
from wtforms.validators import DataRequired
from EvalO.model import Ressource, Apprentissage, Competence, Etudiant, Groupe, Enseignant
from hashlib import sha256

class FormLienGit(FlaskForm):
    def __init__(self, num_evaluation, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.num_evaluation = num_evaluation
    lien_git=StringField("Lien Github", validators=[DataRequired()])



class AutoEvalForm(FlaskForm):
    note = FloatField('Predire la note', validators=[DataRequired()])


class FeedbackForm(FlaskForm):
    feedback = TextAreaField('Votre feedback', validators=[DataRequired()],
                             render_kw={"class": "form-control", "rows": 6, "placeholder": "Écrivez votre feedback..."})
    

class CreerEvaluationForm(FlaskForm):

    def __init__(self, promo_cible, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.combo_box_ressource.choices = Ressource.liste_ressource(promo_cible)

    nom_evaluation = StringField('Nom de l\'évaluation', validators=[DataRequired()])
    combo_box_ressource = SelectField('Ressource associée' ,validators=[DataRequired()])
    coef_evaluation = FloatField('Coefficient de l\'évaluation', validators=[DataRequired()])


class NoterEtudiantForm(FlaskForm):
    def __init__(self, promo_cible, etudiants_a_retirer , *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.combo_box_etudiant.choices = Etudiant.liste_etudiant(promo_cible, etudiants_a_retirer)

    combo_box_etudiant = SelectField('Etudiant associée' ,validators=[DataRequired()], coerce=int)
    note = FloatField('Note', validators=[DataRequired()])
    

class CreerSaeForm(FlaskForm):

    def __init__(self, promo_cible, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.combo_box_ressource.choices = Ressource.liste_ressource_sae(promo_cible)

    nom_sae = StringField('Nom de la SAE', validators=[DataRequired()])
    combo_box_ressource = SelectField('Ressource associée' ,validators=[DataRequired()])
    coef_sae = FloatField('Coefficient de la SAE', validators=[DataRequired()])

    # checkbox_demander_git = BooleanField('Demander un dépôt Git')

    # nombre_max_eleves_par_groupe = IntegerField('Nombre maximum d\'élèves par groupe :')

    description = TextAreaField('Description/Consignes de la SAE', validators=[DataRequired()])

class CreerACSForm(FlaskForm):

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.combo_box_competences.choices = Competence.liste_competences()

    nom_acs = StringField('Nom de l\'ACS (Exemple : "AC1.01")', validators=[DataRequired()])
    combo_box_competences = SelectField('Compétence associée' ,validators=[DataRequired()])
    description_acs = TextAreaField('Description de l\'ACS', validators=[DataRequired()])

class AjouterCritereForm(FlaskForm):

    def __init__(self, engroupe=False, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.acs_associe.choices = Apprentissage.liste_acs()
        if engroupe:
            self.checkbox_en_groupe.choices = [('O','Individuel'), ('N','En groupe')]
        else:
            self.checkbox_en_groupe.choices = [('O','Individuel')]


    nom_critere = StringField('Nom du critère', validators=[DataRequired()])
    nbr_points_critere = FloatField('Nombre de points du critère', validators=[DataRequired()])
    acs_associe = SelectField('ACS associé' ,validators=[DataRequired()])
    checkbox_en_groupe = SelectField('Critère individuel ou en groupe', validators=[DataRequired()])

class AjouterLivrableForm(FlaskForm):

    def __init__(self, engroupe=False, *args, **kwargs):
        super().__init__(*args, **kwargs)
        if engroupe:
            self.checkbox_en_groupe.choices = [('O','Individuel'), ('N','En groupe')]
        else:
            self.checkbox_en_groupe.choices = [('O','Individuel')]
    

    nom_livrable = StringField('Nom du livrable', validators=[DataRequired()])
    nbr_points_livrable = FloatField('Nombre de points du livrable', validators=[DataRequired()])
    checkbox_en_groupe = SelectField('Critère individuel ou en groupe', validators=[DataRequired()])

class AjouterBonusForm(FlaskForm):

    def __init__(self, engroupe=False, *args, **kwargs):
        super().__init__(*args, **kwargs)
        if engroupe:
            self.checkbox_en_groupe.choices = [('O','Individuel'), ('N','En groupe')]
        else:
            self.checkbox_en_groupe.choices = [('O','Individuel')]


    nom_bonus = StringField('Nom du bonus', validators=[DataRequired()])
    nbr_points_bonus = FloatField('Nombre de points du bonus', validators=[DataRequired()])
    checkbox_en_groupe = SelectField('Critère individuel ou en groupe', validators=[DataRequired()])


class RejoindreUnGroupeForm(FlaskForm):
    def __init__(self, num_evaluation, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.nom_groupe.choices = Groupe.liste_groupe(num_evaluation)
    nom_groupe = SelectField('Nom de groupe', validators=[DataRequired()], coerce=int)


class FormerGroupeForm(FlaskForm):  
    nom_groupe = StringField('Nom du groupe', validators=[DataRequired()])

class LoginEnseignantForm(FlaskForm):
    nom_enseignant = StringField('Nom', validators=[DataRequired()])
    mot_de_passe = PasswordField('Mot de passe', validators=[DataRequired()])
    next = HiddenField()
    
    def get_authenticated_enseignant(self):
        if not self.nom_enseignant.data or not self.mot_de_passe.data:
            return None
        un_enseignant = Enseignant.query.filter_by(nom_enseignant=self.nom_enseignant.data).first()
        if un_enseignant is None:
            print('enseignant introuvable')
            return None
        m = sha256()
        m.update(self.mot_de_passe.data.encode())
        passwd = m.hexdigest()
        print('password hashé:', passwd)
        if passwd == un_enseignant.mot_de_passe:
            print('authentification réussie')
            print('enseignant:', un_enseignant.nom_enseignant)
            return un_enseignant
        return None

class LoginEtudiantForm(FlaskForm):
    nom_etudiant = StringField('Nom', validators=[DataRequired()])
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