from flask_wtf import FlaskForm
from wtforms import StringField, FloatField, TextAreaField, SelectField, HiddenField, PasswordField, RadioField
from wtforms.validators import DataRequired, InputRequired, NumberRange
from EvalO.model import Ressource, Apprentissage, Competence, Etudiant, Groupe, Enseignant, ObtenirTotal, Recevoir
from hashlib import sha256

class FormLienGit(FlaskForm):
    def __init__(self, num_evaluation, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.num_evaluation = num_evaluation
    lien_git=StringField("Lien Github", validators=[DataRequired()])



class AutoEvalForm(FlaskForm):
    note = FloatField('Predire la note', validators=[InputRequired(), NumberRange(min=0, max=20)])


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



class NoterGroupeForm(FlaskForm):
    def __init__(self, num_evaluation, groupe_a_retirer , *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.combo_box_groupe.choices = Groupe.liste_groupe_ameliore(num_evaluation, groupe_a_retirer)

    combo_box_groupe = SelectField('Groupe associé associée' ,validators=[DataRequired()], coerce=int)
    note = FloatField('Note', validators=[InputRequired(), NumberRange(min=0, max=20)])

# ! refactor this form to avoid code duplication (merci a copilot pour ce commentaire)
class NoterEtudiantForm(FlaskForm):
    def __init__(self, promo_cible, etudiants_a_retirer , *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.combo_box_etudiant.choices = Etudiant.liste_etudiant(promo_cible, etudiants_a_retirer)

    combo_box_etudiant = SelectField('Etudiant associée' ,validators=[DataRequired()], coerce=int)
    note = FloatField('Note', validators=[InputRequired(), NumberRange(min=0, max=20)])
    

class ChoisirEtudiantForm(FlaskForm):
    def __init__(self, promo_cible, etudiants_a_retirer , *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.combo_box_etudiant.choices = Etudiant.liste_etudiant(promo_cible, etudiants_a_retirer)

    combo_box_etudiant = SelectField('Etudiant associée' ,validators=[DataRequired()], coerce=int)

class ChoisirGroupeForm(FlaskForm):
    def __init__(self, num_evaluation, groupe_a_retirer , *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.combo_box_groupe.choices = Groupe.liste_groupe_ameliore(num_evaluation, groupe_a_retirer)

    combo_box_groupe = SelectField('Groupe associé associée' ,validators=[DataRequired()], coerce=int)



class CreerSaeForm(FlaskForm):

    def __init__(self, promo_cible, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.combo_box_ressource.choices = Ressource.liste_ressource_sae(promo_cible)

    nom_sae = StringField('Nom de la SAE', validators=[DataRequired()])
    combo_box_ressource = SelectField('Ressource associée' ,validators=[DataRequired()])
    coef_sae = FloatField('Coefficient de la SAE', validators=[DataRequired()])
    checkbox_demander_git = RadioField('Demander un dépôt Git ?', choices=[('O','Oui'), ('N','Non')], validators=[DataRequired()])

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
            self.mode_eval.choices = [('individuel','individuel'), ('groupe','groupe'), ('mixte','mixte')]
        else:
            self.mode_eval.choices = [('individuel')]


    nom_critere = StringField('Nom du critère', validators=[DataRequired()])
    nbr_points_critere = FloatField('Nombre de points du critère', validators=[DataRequired()])
    acs_associe = SelectField('ACS associé' ,validators=[DataRequired()])
    mode_eval = SelectField('Critère individuel ou en groupe', validators=[DataRequired()])

class AjouterLivrableForm(FlaskForm):

    def __init__(self, engroupe=False, *args, **kwargs):
        super().__init__(*args, **kwargs)
        if engroupe:
            self.mode_eval.choices = [('individuel','individuel'), ('groupe','groupe'), ('mixte','mixte')]
        else:
            self.mode_eval.choices = [('individuel')]

    nom_livrable = StringField('Nom du livrable', validators=[DataRequired()])
    nbr_points_livrable = FloatField('Nombre de points du livrable', validators=[DataRequired()])
    mode_eval = SelectField('Critère individuel ou en groupe', validators=[DataRequired()])

class AjouterBonusForm(FlaskForm):

    def __init__(self, engroupe=False, *args, **kwargs):
        super().__init__(*args, **kwargs)
        if engroupe:
            self.mode_eval.choices = [('individuel','individuel'), ('groupe','groupe'), ('mixte','mixte')]
        else:
            self.mode_eval.choices = [('individuel')]


    nom_bonus = StringField('Nom du bonus', validators=[DataRequired()])
    nbr_points_bonus = FloatField('Nombre de points du bonus', validators=[DataRequired()])
    mode_eval = SelectField('Critère individuel ou en groupe', validators=[DataRequired()])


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
    
class BaremeForm(FlaskForm):
    """
    Formulaire READ-ONLY :
    - structure le barème
    - calcule les totaux
    - expose les notes et infos pédagogiques
    """

    def __init__(self, evaluation):
        super().__init__()
        self.evaluation = evaluation
        self.github = evaluation.get_git_demande()

        self.criteres = evaluation.get_relation_critere()
        self.livrables = evaluation.get_relation_livrables()
        self.bonus = evaluation.get_relation_bonus()

        self.criteres_par_competence = self._organiser_criteres()

        self.total_groupe = self._total(('groupe', 'mixte'))
        self.total_individuel = self._total(('individuel', 'mixte'))

    def _organiser_criteres(self):
        organisation = {}

        for critere in self.criteres:
            acs = critere.get_apprentissage_associe()
            if not acs:
                continue

            competence = acs.get_relation_competence()
            if not competence:
                continue

            nom_comp = competence.get_nom_competence()
            num_acs = acs.get_num_apprentissage()

            organisation.setdefault(nom_comp, {})
            organisation[nom_comp].setdefault(num_acs, {
                "description": acs.get_description_apprentissage(),
                "criteres": []
            })

            organisation[nom_comp][num_acs]["criteres"].append(critere)

        return organisation

    def _total(self, individuel: tuple):
        total = 0

        for c in self.criteres:
            if c.get_mode_evaluation() == individuel[0] or c.get_mode_evaluation() == individuel[1]:
                total += c.get_bareme_critere()

        for l in self.livrables:
            if l.get_mode_evaluation() == individuel[0] or l.get_mode_evaluation() == individuel[1]:
                total += l.get_bareme_livrable()
                
        return total

    def livrables_groupes(self):
        return [l for l in self.livrables if l.get_mode_evaluation() == 'groupe']
    
    def livrables_mixte(self):
        return [l for l in self.livrables if l.get_mode_evaluation() == 'mixte']

    def livrables_individuels(self):
        return [l for l in self.livrables if l.get_mode_evaluation() == 'individuel']
    
    def bonus_mixte(self):
        return [b for b in self.bonus if b.get_mode_evaluation() == 'mixte']

    def bonus_groupes(self):
        return [b for b in self.bonus if  b.get_mode_evaluation() == 'groupe']

    def bonus_individuels(self):
        return [b for b in self.bonus if b.get_mode_evaluation() == 'individuel']

    def note_finale_etudiant(self, id_etudiant):
        rec = Recevoir.get_one(id_etudiant, self.evaluation.get_num_evaluation())
        return rec.get_note_finale() if rec else None

    def note_auto_eval(self, id_etudiant):
        obt = ObtenirTotal.get_one(id_etudiant, self.evaluation.get_num_evaluation())
        return obt.get_note_auto_eval() if obt else None

    @classmethod
    def note_groupe(cls, groupe):
        return groupe.get_note_groupe() if groupe else None

    def get_nom_ressource(self):
        res = self.evaluation.get_ressource()
        return res.get_nom_ressource() if res else "N/A"

    def get_enseignant(self):
        res = self.evaluation.get_ressource()
        return res.get_relation_enseignant() if res else None

    def choix_note_groupe(self):
        res = self.evaluation.get_ressource()
        return res.ressource_est_en_groupe() if res else False

    def consigne_evaluation(self):
        return self.evaluation.get_description()

    def git_est_demande(self):
        return self.evaluation.get_git_demande()
