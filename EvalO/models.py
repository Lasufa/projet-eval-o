from .app import db

class Etudiant(db.Model):
    idEtudiant = db.Column(db.Integer, primary_key=True)
    nomEtudiant = db.Column(db.String(30))
    prenomEtudiant = db.Column(db.String(30))
    anneeBUT=db.Column(db.Integer)

    def __repr__(self):
        return '<Etudiant %s %s de la promotion %d>' % (self.nomEtudiant, self.prenomEtudiant, self.anneeBUT)

    def get_id_etudiant(self):
        return self.idEtudiant

    def get_nom_etudiant(self):
        return self.nomEtudiant

    def get_prenom_etudiant(self):
        return self.prenomEtudiant

    def get_annee_but(self):
        return self.anneeBUT
    

class Evaluation(db.Model):
    pass

class Enseignant(db.Model):
    idEnseignant = db.Column(db.Integer, primary_key=True)
    nomEnseignant = db.Column(db.String(30))
    prenomEnsaignant = db.Column(db.String(30))

    evaluations : list[Evaluation] = []

    def get_id_enseignant(self) -> int:
        return self.idEnseignant
    
    def get_nom_enseignant(self) -> str:
        return self.nomEnseignant
    
    def get_prenom_enseignant(self) -> str:
        return self.prenomEnsaignant
    
    def get_evaluations(self) -> list[Evaluation]:
        return self.evaluations
    
    def ajouter_evaluation(self, evaluation : Evaluation) -> None:
        self.evaluations.append(evaluation)

    def __repr__(self):
        return '<Enseignant %s %s>' % (self.nomEnseignant, self.prenomEnsaignant)

class ACS(db.Model):
    pass

class Competence(db.Model):
    pass

class Bonus(db.Model):
    idBonus = db.Column(db.Integer, primary_key=True)
    descriptionBonus = db.Column(db.String(100))
    baremeBonus = db.Column(db.Float)

    NoteBonusEtudiants = []
    NoteBonusGroupe = None

    def ajouter_note_bonus_etudiant(self, note_bonus_etudiant : 'NoteBonusEtudiant') -> None:
        self.NoteBonusEtudiants.append(note_bonus_etudiant)


    def __repr__(self):
        return '<Bonus %s>' % (self.descriptionBonus)


class Livrable(db.Model):
    nomLivrable = db.Column(db.String(30), primary_key=True)
    descriptionLivrable = db.Column(db.String(100))
    baremeLivrable = db.Column(db.Float)

    NoteLivrableEtudiants = []
    NoteLivrableGroupe = None

    def ajouter_note_livrable_etudiant(self, note_livrable_etudiant : 'NoteLivrableEtudiant') -> None:
        self.NoteLivrableEtudiants.append(note_livrable_etudiant)

    def __repr__(self):
        return '<Livrable %s>' % (self.nomLivrable)

class NoteBonusEtudiant(db.Model):
    idEtudiant = db.Column(db.Integer, primary_key=True)
    NoteBonusEtudiant = db.Column(db.Float)
    idEvaluation = db.Column(db.Integer, primary_key=True)

    def get_note_bonus_etudiant(self) -> float:
        return self.NoteBonusEtudiant


    def __repr__(self):
        return '<NoteBonusEtudiant %d>' % (self.NoteBonusEtudiant)

class NoteBonusGroupe(db.Model):
    idGroupe = db.Column(db.Integer, primary_key=True)
    NoteBonusGroupe = db.Column(db.Float)
    idEvaluation = db.Column(db.Integer, primary_key=True)

    def get_note_bonus_groupe(self) -> float:
        return self.NoteBonusGroupe

    def __repr__(self):
        return '<NoteBonusGroupe %d>' % (self.NoteBonusGroupe)


class NoteLivrableEtudiant(db.Model):
    idEtudiant = db.Column(db.Integer, primary_key=True)
    NoteLivrableEtudiant = db.Column(db.Float)
    idEvaluation = db.Column(db.Integer, primary_key=True)


    def get_note_livrable_etudiant(self) -> float:
        return self.NoteLivrableEtudiant


    def __repr__(self):
        return '<NoteLivrableEtudiant %d>' % (self.NoteLivrableEtudiant)

class NoteLivrableGroupe(db.Model):
    idGroupe = db.Column(db.Integer, primary_key=True)
    NoteLivrableGroupe = db.Column(db.Float)
    idEvaluation = db.Column(db.Integer, primary_key=True)

    def get_note_livrable_groupe(self) -> int:
        return self.NoteLivrableGroupe


    def __repr__(self):
        return '<NoteLivrableGroupe %d>' % (self.NoteLivrableGroupe)


class GrilleInfo:
    evaluation = None
    bonus = []
    competences = []
    livrables = []


    def __init__(self):
        pass

    def get_competences(self, ACS : ACS)-> Competence:
        pass

    def ajouter_ACS(self, ACS: ACS) -> bool:
        pass

    def retirer_ACS(self, ACS : ACS) -> bool:
        pass

    def __repr__(self):
        pass


class Groupe(db.Model):
    idGroupe = db.Column(db.Integer, primary_key=True)
    nomGroupe = db.Column(db.String(30))

    membres : list[Etudiant] = []

    def bd_to_grille_groupe(self) -> GrilleInfo:
        pass

    def get_id_groupe(self) -> int:
        return self.idGroupe
    
    def get_nom_groupe(self) -> str:
        return self.nomGroupe


class LienGit(db.Model):
    lienGit = db.Column(db.String(100), primary_key=True)

    groupe : Groupe = None
    evaluation : list[Evaluation] = None

    def get_lien_git(self) -> str:
        return self.lienGit
    
    def get_groupe(self) -> Groupe:
        return self.groupe
    
    def get_evaluation(self) -> Evaluation:
        return self.evaluation
    
    def __repr__(self):
        return '<LienGit %s>' % (self.lienGit)

